---
title: "E-ACC-GL: rules 366 to 488"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-366"></a>

### E-ACC-GL-366 · Zero-balance revaluation journal

`posting` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long, api:ExchangeRateRevaluation.make_jv_entries, client:Exchange Rate Revaluation Journal Entries button` · applies to Exchange Rate Revaluation · confidence high

Require Journal Entry write access. Prepare a multicurrency Exchange Gain Or Loss journal first, only for a nonzero booked total and populated zero-balance rows. Use the revaluation company and date, default center and revaluation reference. Carry over account, currency and party, set rate zero and reverse the nonzero account balance if its replacement is zero, otherwise similarly reverse a remaining base balance. Round the magnitude at its balance field precision and clear the other currency. Pair each line with the company unrealized account at rate one, using its current balance and the same currency columns for the gain. Total the lines, save and announce the journal. Use the cached company cost center. The offset balance lookup passes only the account, so the revaluation date does not limit it unless supplied through request defaults. The saved journal is announced with a form link.

**Conditions**

- Journals are requested by the scheduled worker after it submits the revaluation, or by a user: the form offers the Journal Entries button on a submitted revaluation whose journals are not yet posted. The server method itself checks Journal Entry write access and has no document status test. A nonzero booked sum and at least one qualifying row are necessary. Only the worker submits the journal, when enabled and the journal exists.

**Settings**

- Company `unrealized_exchange_gain_loss_account` supplies the offset. Company `submit_err_jv` controls automatic submission.

**Refused when**

- A caller lacking journal write access cannot request the journals.
- A missing company unrealized gain or loss account blocks creation and prompts for configuration.
- A journal row with both company sides populated is refused as two-sided.

**Edge cases**

- A zero net booked sum skips the journal even with offsetting individual gains. The multicurrency exchange gain or loss subtype bypasses automatic conversion of account amounts into company amounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Negative original balance or negative gain on the offset. | Positive original balance or positive gain on the offset. | Absolute original balance and absolute row gain in the selected columns. | Only submission posts. Journal cancellation follows the general ledger reversal rules. |

**Evidence** [utils.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2119) `create_err_and_its_journals`; [exchange_rate_revaluation.py L358–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L358-L366) `ExchangeRateRevaluation.get_for_unrealized_gain_loss_account`; [exchange_rate_revaluation.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L369-L384) `ExchangeRateRevaluation.make_jv_entries`; [exchange_rate_revaluation.py L386–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L386-L497) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`; [utils.py L200–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L234) `get_balance_on`; [exchange_rate_revaluation.js L22–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L22-L42) `<module>`; [exchange_rate_revaluation.js L99–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L99-L114) `<module>`

**Tests cited** `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-gl-367"></a>

### E-ACC-GL-367 · Ordinary revaluation journal and rounding offset

`posting` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long, api:ExchangeRateRevaluation.make_jv_entries, client:Exchange Rate Revaluation Journal Entries button` · applies to Exchange Rate Revaluation · confidence high

After the zero-balance attempt prepare a multicurrency Exchange Rate Revaluation journal with the same company and date. Skip foreign balances rounding to zero at row balance precision. Pair the rounded magnitude at the new rate with the reverse at the current rate, rounding each rate at its own precision and preserving party and currency. Use default center and revaluation reference throughout. Replace unbooked gain with the calculated company difference, append a rate-one unrealized account offset with its current balance, convert and total again, save and announce. Return each saved name or null, submitting the ordinary journal first when enabled. Use the cached company cost center. The offset balance lookup passes only the account, so the revaluation date does not limit it unless supplied through request defaults. The saved journal is announced with a form link.

**Conditions**

- Journal write access, a nonzero unbooked sum and at least one ordinary row are required. Automatic submission requires the company flag and an identifier.
- Besides the scheduled worker, a user can request the journals from the submitted revaluation form ([E-ACC-GL-366](/kb/rules/e-acc-gl-4/#e-acc-gl-366)). That route leaves the journals as saved drafts.

**Steps**

1. Round journal account sides at their respective field precisions, multiply by the numeric rate and round each company side at its own precision.
2. For each side add the rounded line to its running total and round again at that total’s precision after every addition. Round debit total less credit total at difference precision.
3. Use the absolute difference in the offset account currency columns and repeat conversion and totals.

**Settings**

- Company `unrealized_exchange_gain_loss_account` supplies the offset. Company `submit_err_jv` controls automatic submission.

**Refused when**

- Without journal write permission the operation is denied.
- A missing unrealized account stops creation and requires company configuration.
- A row carrying both company debit and credit is refused.

**Edge cases**

- A zero net unbooked sum skips the journal. The replacement gain is assigned in memory after revaluation submission and this routine saves only the journal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Positive foreign at new rate, negative at current rate, negative difference on offset. | Negative foreign at new rate, positive at current rate, positive difference on offset. | Rounded foreign balance at both rates and an offset for the resulting company difference. | Only submission posts. Journal cancellation follows the general ledger reversal rules. |

**Evidence** [utils.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2119) `create_err_and_its_journals`; [exchange_rate_revaluation.py L358–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L358-L366) `ExchangeRateRevaluation.get_for_unrealized_gain_loss_account`; [exchange_rate_revaluation.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L369-L384) `ExchangeRateRevaluation.make_jv_entries`; [exchange_rate_revaluation.py L499–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L499-L595) `ExchangeRateRevaluation.make_jv_for_revaluation`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`; [utils.py L200–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L234) `get_balance_on`; [exchange_rate_revaluation.js L22–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L22-L42) `<module>`; [exchange_rate_revaluation.js L99–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L99-L114) `<module>`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

---

<a id="e-acc-gl-368"></a>

### E-ACC-GL-368 · Historical rate for a zero company balance

`calculation` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long` · applies to Exchange Rate Revaluation · confidence high

For a zero old base find the latest live GL row for the company and account with a positive debit or credit in each currency. Match each populated party field. Select one by descending posting date then creation, without a revaluation cutoff. Repeat this order and limit for the chosen voucher pair and account alone, dropping party, company, sign and live-row predicates. Use the second row’s rate or zero. Missing company or account returns null before querying. The second lookup has no nonzero denominator guard and can select a different party’s line or a cancelled line for the same voucher.

**Conditions**

- The row is flagged for zero-balance handling and its company balance is zero. Both company and account are required for lookup.

**Edge cases**

- Both lookups index the first result without an empty-result guard.
- The zero fallback covers a falsy returned rate. An empty result can fail during indexing before the fallback is reached.

**Formula**

Rate = (company debit − credit) / (account debit − credit).

**Evidence** [utils.py L2104–2111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2111) `create_err_and_its_journals`; [exchange_rate_revaluation.py L310–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L310-L330) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L642–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L642-L684) `calculate_exchange_rate_using_last_gle`

**Tests cited** `TestExchangeRateRevaluation.test_06_last_gle_rate_follows_creation_on_same_day`

---

<a id="e-acc-gl-369"></a>

### E-ACC-GL-369 · Order advance balance writeback

`calculation` · trigger `called-by:AdvancePaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, remove_ref_doc_link_from_pe via update_voucher_outstanding` · applies to Sales Order, Purchase Order · confidence high

For an order target sum linked advance ledger amounts matching company and opposing voucher type and number. Take the absolute value after summing and use the first aggregate result without grouping by currency. If that row supplies a currency, set party account currency in memory and storage. Directly save the rounded advance or zero and refresh advance payment status.

**Conditions**

- The updater has both identifiers and the target is an order. Currency changes only for a populated result currency.

**Edge cases**

- No event or order-status filter is applied. A missing result currency leaves the existing currency alone even when the advance falls to zero.

**Formula**

Advance paid = absolute signed sum rounded at the order’s advance paid precision, with null or missing result treated as zero.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`; [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_journal`

---

<a id="e-acc-gl-370"></a>

### E-ACC-GL-370 · Order advance payment status

`state` · trigger `called-by:AccountsController.set_total_advance_paid via update_voucher_outstanding, PaymentRequest.update_reference_advance_payment_status` · applies to Sales Order, Purchase Order · confidence high

Sum grand total less outstanding for submitted Payment Requests matching the order type and number. Convert a nonzero advance when party and document currencies differ. Take the larger of the converted advance and the numeric request sum, treating null as zero. At zero, a null request sum gives Not Requested for sales or Not Initiated for purchases, otherwise Requested or Initiated respectively. A nonzero amount rounded at grand total precision reaching rounded total or, when falsy, grand total gives Fully Paid, otherwise Partially Paid. Only a change writes the advance status without touching modification time, persists document status and notifies listeners. The dated rate lookup follows the currency selection rules in [E-ACC-GL-305](/kb/rules/e-acc-gl-3/#e-acc-gl-305) through [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308). The order conversion divisor has no zero fallback.

**Conditions**

- The advance balance was refreshed or a Payment Request directly requests status for a registered order. Only a nonzero advance in another currency triggers conversion. Only a changed status causes notification.

**Steps**

1. Multiply the advance by the party-to-company rate on the transaction date, then divide by the document conversion rate when conversion applies.
2. Compare with request payments before rounding the larger amount for the coverage test.

**Refused when**

- A falsy required exchange rate stops the refresh and identifies the currency pair and date.

**Formula**

Converted advance = advance × dated exchange rate ÷ order conversion rate when currencies differ and the advance is nonzero. Otherwise use the advance unchanged. Coverage = max(converted advance, numeric request payments).

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`; [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`; [accounts_controller.py L2833–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2882) `AccountsController.set_advance_payment_status`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`

**Tests cited** `TestPurchaseOrder.test_purchase_order_advance_payment_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-371"></a>

### E-ACC-GL-371 · Reconciled journal exchange adjustment

`integration` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

For submitted journals inspect each supplied allocation with a difference account and either difference or exchange gain rounding to nonzero at currency precision. Use the unrounded difference if truthy, otherwise the exchange gain. A positive value debits the party, otherwise credit it. Reverse this choice for a Payable account unless the target is a journal or payment. Unless already booked, create and announce the opposite-sided journal under [E-ACC-GL-284](/kb/rules/e-acc-gl-3/#e-acc-gl-284), using the difference date or source posting date, target and index, source journal and updated row name, cost center, project and dimensions. When no dimension mapping is supplied, use the active dimension values on the journal. A supplied empty mapping remains empty.

**Conditions**

- The source is a submitted Journal Entry with supplied arguments. Missing account, two rounded zeros or a duplicate suppress creation.

**Evidence** [utils.py L535–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L535-L543) `reconcile_against_document`; [accounts_controller.py L2163–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2227) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-372"></a>

### E-ACC-GL-372 · Duplicate exchange journal detection

`validation` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

Search submitted Journal Entry Account rows for the difference account and exact source journal reference type, number and updated detail. Deduplicate parent names and find Exchange Gain Or Loss journals among them without a parent submission or system-generated filter. Compare only the first returned journal without explicit order. Suppress creation only when both total debit and total credit exactly equal the signed adjustment. No match permits creation.

**Conditions**

- The journal adjustment passed the amount and account tests. Parent selection requires matching children.

**Edge cases**

- The comparison does not take the absolute value of a negative difference.

**Evidence** [utils.py L535–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L535-L543) `reconcile_against_document`; [accounts_controller.py L2117–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2117-L2153) `AccountsController.gain_loss_journal_already_booked`; [accounts_controller.py L2193–2202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2193-L2202) `AccountsController.make_exchange_gain_loss_journal`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-373"></a>

### E-ACC-GL-373 · Select queued reconciliation jobs

`automation` · trigger `scheduler:cron` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

If automatic reconciliation is disabled, notify the user where to enable it and exit. An inactive scheduler also produces a notice and no jobs. Otherwise fetch all submitted Queued documents newest creation first. Retain only the first for each combination of company, party type, party, receivable or payable account and default advance account, treating each falsy component as blank. Stop when the retained count equals the queue size and trigger each retained name in order.

**Conditions**

- Automation is enabled and the scheduler active. The filter tuple must be new.

**Settings**

- Accounts Settings `auto_reconcile_payments` defaults off. The `reconciliation_queue_size` defaults to 5 and a falsy value also uses 5.
- Site maintenance mode, `pause_scheduler`, `disable_scheduler` or a falsy System Settings `enable_scheduler` makes the scheduler inactive. The system checkbox defaults off.

**Edge cases**

- The queued lookup bypasses list permissions and has no database limit. It loads each document to compute its key. The stop test uses equality, so a negative stored size would not stop selection. A failure starting one retained name is not caught here.

**Porting notes**

- The name-only query requests list rows and passes each row directly into the document loader. The selection phase does not lock the documents.

**Evidence** [utils.py L2857–2900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2900) `sync_auto_reconcile_config`; [process_payment_reconciliation.py L194–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L222) `trigger_reconciliation_for_queued_docs`; [process_payment_reconciliation.py L223–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L223-L224) `trigger_reconciliation_for_queued_docs`; [process_payment_reconciliation.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L226-L240) `trigger_reconciliation_for_queued_docs`; [accounts_settings.json L415–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L415-L420) `<module>`; [accounts_settings.json L524–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L524-L530) `<module>`; [scheduler.py L153–167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L153-L167) `is_scheduler_inactive`; [scheduler.py L170–180](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L170-L180) `is_scheduler_disabled`; [system_settings.json L240–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L240-L246) `<module>`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`

---

<a id="e-acc-gl-374"></a>

### E-ACC-GL-374 · Start or resume reconciliation

`automation` · trigger `called-by:trigger_reconciliation_for_queued_docs, api:erpnext.accounts.doctype.process_payment_reconciliation.process_payment_reconciliation.trigger_job_for_doc (POST), client:Process Payment Reconciliation refresh` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

The reconciliation starter returns on an absent name. Otherwise it requires document write access and enabled automation, then issues a notice and exits if the scheduler is inactive. A Queued or Paused document becomes Running before the worker lookup. Resuming a paused document also changes one associated log to Running if found. Other states produce no action. Only when the site has no matching queued or running job does it request asynchronous processing on the long queue.

**Conditions**

- The scheduled caller supplies submitted Queued records. The direct POST endpoint checks the name, write permission, switch and scheduler but adds no submission predicate.
- Only the Paused path looks up a log by `process_pr`. Both start paths test for an existing job after changing status.

**Steps**

1. The form offers start or resume for submitted Queued or Paused records and sends the record name. A response without an exception produces a start notice and form reload, even if the server only issued an inactivity notice.
2. Form the job name from the `start_processing_` prefix and document name. Search all configured queues and current workers for the site, including nested job arguments, skipping entries with unreadable arguments.
3. If absent, enqueue `reconcile_based_on_filters` with the document name. Only the Queued path defers enqueue until commit.

**Settings**

- Site maintenance mode, `pause_scheduler`, `disable_scheduler` or a falsy System Settings `enable_scheduler` makes the scheduler inactive. The system checkbox defaults off.
- Accounts Settings `auto_reconcile_payments` must still be enabled.

**Refused when**

- Without write permission the caller cannot start the selected reconciliation.
- If automatic payments have been disabled the caller is directed to enable them in Accounts Settings.

**Edge cases**

- A duplicate job leaves the new Running state in place. The worker check and enqueue are separate operations.

**Evidence** [utils.py L2863–2865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2863-L2865) `sync_auto_reconcile_config`; [process_payment_reconciliation.py L142–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L142-L191) `trigger_job_for_doc`; [process_payment_reconciliation.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L235-L237) `trigger_reconciliation_for_queued_docs`; [scheduler.py L153–167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L153-L167) `is_scheduler_inactive`; [scheduler.py L170–180](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L170-L180) `is_scheduler_disabled`; [system_settings.json L240–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L240-L246) `<module>`; [process_payment_reconciliation.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L127-L128) `is_job_running`; [process_payment_reconciliation.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L141-L142) `trigger_job_for_doc`; [background_jobs.py L594–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L594-L619) `get_jobs`; [background_jobs.py L622–633](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L622-L633) `get_queue_list`; [background_jobs.py L644–652](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L644-L652) `get_running_jobs_in_queue`; [background_jobs.py L655–660](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L655-L660) `get_queue_args`; [process_payment_reconciliation.js L52–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.js#L52-L69) `<module>`

**Tests cited** `TestProcessPaymentReconciliation.test_job_status_without_system_manager`

---

<a id="e-acc-gl-375"></a>

### E-ACC-GL-375 · Current overdue amount for dunning review

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

For a linked dunning with overdue rows load all referenced sales invoices by name and all Sales Invoice schedules for parents having a linked installment, without submission filters. Use transaction currency, dividing invoice outstanding by its numeric rate if party currency differs. Cap each saved overdue balance by the converted invoice balance for unlinked rows or by the recalculated installment residual for linked rows, taking zero for a missing installment. Nonpositive invoice or row balances yield zero. For equal currencies cap again at invoice outstanding. Only positive results count as unpaid.

**Conditions**

- Review follows a changed nonreturn sales balance and a direction-eligible submitted dunning. Empty overdue rows yield no unpaid amount.

**Edge cases**

- The currency division has no unit fallback for a zero rate.
- The helper returns each original overdue row with its positive current balance. It does not write the calculated allocation to the schedule. A missing invoice has no substitute here.

**Formula**

Unallocated payment = max(sum of term balances − transaction invoice outstanding, 0). Each term absorbs min(term balance, remaining unallocated payment) in ascending due date then index order, treating a missing date as today.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L535–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L562) `update_linked_dunnings`; [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`; [dunning.py L677–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L677-L697) `get_invoices_with_payment_schedules`; [dunning.py L700–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L700-L721) `get_current_outstanding`; [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`; [dunning.py L514–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L514-L532) `get_payment_schedule_outstanding`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestDunning.test_dunning_uses_recalculated_foreign_currency_schedule_outstanding`

---

<a id="e-acc-gl-376"></a>

### E-ACC-GL-376 · Outstanding dunning charges

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

During resolution ignore successor relief. Return zero for a falsy base charge. Sum only negative deductions linked to this dunning on its income account from submitted Customer receipts for its company and customer. Group by dunning, negate the numeric sum and use zero for a missing group. Subtract collections from the base charge and round at the base charge precision.

**Conditions**

- The manual waiver did not end review or a candidate successor is being tested. Only a positive remainder counts as unpaid.

**Edge cases**

- This path requests charges before successor relief. A negative remainder is retained by the calculator but does not count as unpaid. With successor relief enabled, a positive remainder becomes zero if a settled successor exists.

**Formula**

Unpaid charge = round(base charge − collected company amount, base charge precision).

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L558–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L558-L562) `update_linked_dunnings`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [dunning.py L369–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L369-L380) `Dunning.get_unpaid_base_dunning_amount`; [dunning.py L616–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L616-L618) `get_paid_dunning_amount`; [dunning.py L621–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L621-L647) `get_paid_dunning_amounts`

**Tests cited** `TestDunning.test_unpaid_dunning_amount_is_tracked_in_company_currency`, `TestDunning.test_payment_uses_receivable_currency`

---

<a id="e-acc-gl-377"></a>

### E-ACC-GL-377 · Settled dunning successor

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

For a submitted dunning with a nonempty complete set of schedule links, search distinct submitted dunnings sharing a schedule, customer, company and currency. Require a posting date no earlier and either a strictly later posting date or a later creation timestamp. With no explicit ordering choose the first covering all original schedules with at least the prior charge after rounding both at the original charge precision. It must have no unpaid overdue rows and no positive unpaid base charge before successor relief. Otherwise leave the successor empty.

**Conditions**

- The original notice has unpaid charges, no overdue balance and no protected waiver. One missing schedule link prevents a match.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L558–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L558-L562) `update_linked_dunnings`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [dunning.py L382–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L382-L417) `Dunning.get_settled_successor`

---

<a id="e-acc-gl-378"></a>

### E-ACC-GL-378 · Leave encashment settlement

`state` · trigger `called-by:AdvancePaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, remove_ref_doc_link_from_pe via update_voucher_outstanding` · applies to Leave Encashment · confidence high

Write the absolute sum of linked advance amounts matching company and opposing document type and name, defaulting to zero. Reject excess before writing. For submitted records choose Unpaid if encashment exceeds paid rounded at paid field precision, otherwise Paid. Draft and cancelled records take Draft and Cancelled respectively. Save status and notify even if unchanged.

**Conditions**

- HRMS registers the Leave Encashment target and both identifiers exist.

**Refused when**

- If the numeric aggregate exceeds encashment, refuse the update and report excessive payment.

**Edge cases**

- The limit test precedes status rounding. No event or currency restriction is applied.

**Formula**

Paid = absolute value of the sum of signed linked amounts, or zero.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [leave_encashment.py L207–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L207-L225) `LeaveEncashment.set_status`; [leave_encashment.py L273–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L273-L291) `LeaveEncashment.set_total_advance_paid`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="e-acc-gl-379"></a>

### E-ACC-GL-379 · Gratuity settlement

`state` · trigger `called-by:AdvancePaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, remove_ref_doc_link_from_pe via update_voucher_outstanding` · applies to Gratuity · confidence high

Take the absolute sum of linked advance amounts for this company and opposing gratuity type and name, defaulting to zero. Write paid only after checking the limit. Submitted records become Paid only for positive paid value and equality of amount and paid after rounding each at paid precision. Otherwise they become Unpaid. Draft and cancelled records use their respective statuses. Persist a status change only when different.

**Conditions**

- HRMS registers Gratuity and the reference is complete.

**Refused when**

- Payment exceeding the gratuity total stops the update and is reported as overpayment.

**Edge cases**

- The limit test precedes status rounding. No event or currency restriction is applied.

**Formula**

Paid = absolute value of the sum of signed linked amounts, or zero.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [gratuity.py L37–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L37-L50) `Gratuity.set_status`; [gratuity.py L119–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L119-L136) `Gratuity.set_total_advance_paid`

**Tests cited** `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-acc-gl-380"></a>

### E-ACC-GL-380 · Employee advance payments and returns

`calculation` · trigger `called-by:AdvancePaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, remove_ref_doc_link_from_pe via update_voucher_outstanding` · applies to Employee Advance · confidence high

Select linked advance ledger rows by company and opposing type and number. For Receivable, positive amounts are payments and negatives are returns. Reverse signs for Payable. Require Submit events for payments and exclude Expense Claim sources for returns. Take absolute sums of paid, base paid and returned amounts separately, defaulting to zero. Round paid and returned at their respective precisions before testing limits. Write paid and returned, refresh status and pending amount, then write the base paid sum without further rounding.

**Conditions**

- HRMS registers Employee Advance and the reference is complete. Only a positive return is tested for excess.

**Refused when**

- Any other account type prevents calculation and prompts for a receivable advance account.
- Paid above the rounded request is refused as excessive.
- A positive return above the rounded unclaimed balance is refused and the remaining claim limit is identified.

**Edge cases**

- Zero rows enter neither sum. The return query has no event restriction. The payment test uses the advance account’s classification even though the ledger filters do not match an account field.

**Formula**

Maximum paid = requested amount rounded at paid precision. Maximum return = rounded paid minus claimed, with the difference rounded at return precision.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [employee_advance.py L151–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L151-L218) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_on_pe_cancellation`

---

<a id="e-acc-gl-381"></a>

### E-ACC-GL-381 · Employee advance status and pending balance

`state` · trigger `called-by:AdvancePaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, remove_ref_doc_link_from_pe via update_voucher_outstanding` · applies to Employee Advance · confidence high

For submitted advances compare at paid precision in order. A positive claim equaling paid gives Claimed, a positive return equaling paid gives Returned and both positive with rounded sum equaling paid gives Partly Claimed and Returned. Otherwise positive paid equal to requested gives Paid, other positive paid gives Partially Paid and the rest Unpaid. Draft and cancelled records retain their lifecycle labels. Write status, request a balance refresh for the employee user and notify. Store the sum of requested less paid over this employee’s submitted Unpaid or Partially Paid advances through this posting date across companies, defaulting to zero.

**Conditions**

- Paid and returned amounts passed the advance checks. Positivity uses numeric values before status rounding.

**Edge cases**

- The balance refresh uses the cached employee user or the session user if missing, after commit. Pending amount is written after the status notification request and before base paid.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [employee_advance.py L75–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L75-L77) `EmployeeAdvance.publish_update`; [employee_advance.py L108–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L108-L146) `EmployeeAdvance.set_status`; [employee_advance.py L212–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L212-L218) `EmployeeAdvance.set_total_advance_paid`; [employee_advance.py L240–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L240-L256) `EmployeeAdvance.set_pending_amount`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-382"></a>

### E-ACC-GL-382 · Posting dates and accounting dimensions

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

GL Entry uses Date fields for the posting date (`posting_date`), transaction date (`transaction_date`) and due date (`due_date`). The fiscal year (`fiscal_year`), company (`company`), finance book (`finance_book`), cost center (`cost_center`) and project (`project`) link to Fiscal Year, Company, Finance Book, Cost Center and Project respectively. The list shows posting and transaction dates and cost center. The definition indexes posting date, cost center and company for search and marks those fields and fiscal year for filtering.

**Evidence** [gl_entry.json L58–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L58-L74) `<module>`; [gl_entry.json L103–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L103-L112) `<module>`; [gl_entry.json L201–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L201-L205) `<module>`; [gl_entry.json L233–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L233-L261) `<module>`; [gl_entry.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L42-L43) `<module>`; [gl_entry.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L52-L54) `<module>`; [gl_entry.py L60–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L60-L65) `<module>`

---

<a id="e-acc-gl-383"></a>

### E-ACC-GL-383 · Posting account and party identity

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

The posting account (`account`) links to Account and appears in the GL Entry list, filters and standard filters. Party type (`party_type`) links to DocType and selects the target for the party Dynamic Link (`party`), which is a standard filter. The definition indexes all three fields for search. The opposing account description (`against`) is a filterable Text field with no link target.

**Evidence** [gl_entry.json L76–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L76-L101) `<module>`; [gl_entry.json L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L148-L154) `<module>`; [gl_entry.py L37–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L37-L39) `<module>`; [gl_entry.py L58–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L58-L59) `<module>`

---

<a id="e-acc-gl-384"></a>

### E-ACC-GL-384 · General ledger voucher references

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

The source type (`voucher_type`) and opposing type (`against_voucher_type`) each link to DocType. The source number (`voucher_no`) is a Dynamic Link through the source type, and the opposing voucher (`against_voucher`) is a Dynamic Link through the opposing type. The voucher subtype (`voucher_subtype`) uses Small Text, and the voucher detail number (`voucher_detail_no`) uses read-only Data. Both dynamic links and the detail number carry search indexes. The source type and both dynamic links are filterable, with the source number also a standard filter.

**Evidence** [gl_entry.json L156–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L156-L199) `<module>`; [gl_entry.json L293–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L293-L296) `<module>`; [gl_entry.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L40-L41) `<module>`; [gl_entry.py L67–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L67-L70) `<module>`

---

<a id="e-acc-gl-385"></a>

### E-ACC-GL-385 · Opening, advance and cancellation indicators

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

The opening indicator (`is_opening`) and advance indicator (`is_advance`) are Select fields offering No followed by Yes. Neither declares a default, so the framework’s static default for each is the first option, No. The cancellation flag (`is_cancelled`) is a Check field that starts unchecked at 0. Remarks (`remarks`) use Text and are excluded from copying. The definition marks remarks and the opening indicator for filtering.

**Evidence** [gl_entry.json L207–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L207-L231) `<module>`; [gl_entry.json L263–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L263-L267) `<module>`; [gl_entry.py L55–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L55-L57) `<module>`; [gl_entry.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L62-L62) `<module>`; [create_new.py L50–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L50-L77) `set_user_and_static_default_values`; [create_new.py L80–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L80-L96) `get_user_default_value`; [create_new.py L99–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L99-L118) `get_static_default_value`

---

<a id="e-acc-gl-386"></a>

### E-ACC-GL-386 · GL Entry form sections and column order

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

The GL Entry form orders its Section Break fields as `dates_section`, `account_details_section`, `transaction_details_section`, `amounts_section`, `dimensions_section` and `more_info_section`. Each section has a Column Break separating the groups below.

**Steps**

1. Show posting and transaction dates before `column_break_avko`, then fiscal year and due date.
2. Show account and account currency before `column_break_ifvf`, then opposing text, party type and party.
3. Show source voucher type, number, subtype and transaction currency before `column_break_dpsx`, then opposing type and voucher, voucher detail number, transaction rate and reporting rate.
4. Show debits before `column_break_bm1w` and credits after it. Order each column by account, company, transaction and reporting currency.
5. Place cost center before `column_break_lmnm` and project after it.
6. Place finance book, company, opening and advance before `column_break_8abq`, then cancellation and remarks.

**Evidence** [gl_entry.json L8–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L8-L55) `<module>`; [gl_entry.json L298–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L298-L350) `<module>`; [gl_entry.py L37–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L37-L70) `<module>`

---

<a id="e-acc-gl-387"></a>

### E-ACC-GL-387 · Payment dates, company and dimensions

`data-model` · trigger `called-by:DocType` · applies to Payment Ledger Entry · confidence high

The posting date (`posting_date`) and due date (`due_date`) are Date fields. Company (`company`), cost center (`cost_center`), finance book (`finance_book`) and project (`project`) are Link fields targeting Company, Cost Center, Finance Book and Project respectively. The definition indexes posting date and company for search. Project has a field definition even though it has no position in the declared field order. Remarks (`remarks`) use Text without a copy restriction.

**Evidence** [payment_ledger_entry.json L9–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L9-L36) `<module>`; [payment_ledger_entry.json L125–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L125-L158) `<module>`; [payment_ledger_entry.py L40–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L40-L49) `<module>`

---

<a id="e-acc-gl-388"></a>

### E-ACC-GL-388 · Payment account classification and party

`data-model` · trigger `called-by:DocType` · applies to Payment Ledger Entry · confidence high

The account type (`account_type`) is a Select field offering Receivable followed by Payable. Without an explicit default, the framework uses the first option, Receivable, as the static default. The account (`account`) links to Account and the party type (`party_type`) links to DocType. The party (`party`) is a Dynamic Link targeting the selected party type. The account, party type and party carry search indexes.

**Evidence** [payment_ledger_entry.json L38–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L38-L63) `<module>`; [payment_ledger_entry.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L33-L35) `<module>`; [payment_ledger_entry.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L46-L47) `<module>`; [create_new.py L50–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L50-L77) `set_user_and_static_default_values`; [create_new.py L80–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L80-L96) `get_user_default_value`; [create_new.py L99–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L99-L118) `get_static_default_value`

---

<a id="e-acc-gl-389"></a>

### E-ACC-GL-389 · Payment source and opposing vouchers

`data-model` · trigger `called-by:DocType` · applies to Payment Ledger Entry · confidence high

The source voucher type (`voucher_type`) and opposing voucher type (`against_voucher_type`) link to DocType. The source number (`voucher_no`) is a Dynamic Link through `voucher_type`, and the opposing number (`against_voucher_no`) is a Dynamic Link through `against_voucher_type`. The definition indexes all four fields, makes them standard filters and shows both numbers in the list. The voucher detail number (`voucher_detail_no`) is an indexed Data field with no read-only flag.

**Evidence** [payment_ledger_entry.json L65–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L65-L97) `<module>`; [payment_ledger_entry.json L160–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L160-L164) `<module>`; [payment_ledger_entry.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L36-L37) `<module>`; [payment_ledger_entry.py L50–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L50-L52) `<module>`

---

<a id="e-acc-gl-390"></a>

### E-ACC-GL-390 · Payment amount units and delinking

`data-model` · trigger `called-by:DocType` · applies to Payment Ledger Entry · confidence high

The payment amount (`amount`) is a Currency field denominated in the default currency (`default_currency`) of the linked company (`company`). The account currency (`account_currency`) links to Currency and sets the unit of the separate Currency field `amount_in_account_currency`. Neither amount specifies precision or a default. The delinking indicator (`delinked`) is a Check field defaulting to 0. The list displays the company amount and delinking indicator.

**Evidence** [payment_ledger_entry.json L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L99-L130) `<module>`; [payment_ledger_entry.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L34-L43) `<module>`

---

<a id="e-acc-gl-391"></a>

### E-ACC-GL-391 · Transaction families for party defaults and mapping

`integration` · trigger `called-by:set_address_details, get_fallback_tax_template, AccountsController.is_same_transaction_side` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · confidence high

The purchase family (`PURCHASE_TRANSACTION_TYPES`) contains Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. The sales family (`SALES_TRANSACTION_TYPES`) contains Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice. Both families together form `TRANSACTION_TYPES`, which limits regional address enrichment and the company lookup for fallback taxes. Sales documents with a company address fetch its linked fields. Purchases use the shipping and billing rules in [E-ACC-GL-124](/kb/rules/e-acc-gl-2/#e-acc-gl-124) and [E-ACC-GL-125](/kb/rules/e-acc-gl-2/#e-acc-gl-125). For discount mapping, the controller treats source and target as being on the same side only when both belong to the same family.

**Conditions**

- Regional enrichment requires membership in either family. The company tax fallback also needs a company and no populated profile template.
- Discount preparation before mapping requires existing target items and a shared family. The discount amount routine also exits unless both types belong to one family.

**Edge cases**

- A pair of unlisted types fails the same-side test even when the types are identical. A populated profile template can still supply fallback taxes for an unlisted type.

**Evidence** [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [party.py L124–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L124-L132) `get_fallback_tax_template`; [party.py L300–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L300-L334) `set_address_details`; [party.py L345–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L347) `set_address_details`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [accounts_controller.py L3676–3685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3676-L3685) `AccountsController.before_mapping`; [accounts_controller.py L3753–3760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3760) `AccountsController.set_discount_amount_after_mapping`

---

<a id="e-acc-gl-392"></a>

### E-ACC-GL-392 · Ledger hash name format

`naming` · trigger `autoname` · applies to GL Entry, Payment Ledger Entry · confidence high

When the ledger naming path requests a hash, the framework combines a request marker, a time component and random text, then retains the first 10 characters. The marker is the final character of the current trace identifier, or empty if unavailable. For the time component, truncate the current time in seconds multiplied by 10 to an integer, take the remainder modulo 32 to the fourth power and encode the resulting five big-endian bytes using base32hex. Keep the last three encoded characters in lowercase. For the random component, encode 7 random bytes in base32hex and use the first 7 characters in lowercase.

**Conditions**

- The controller requests a hash explicitly or the document remains unnamed after applicable naming rules, controller and metadata options.

**Evidence** [gl_entry.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L1-L7) `<module>`; [gl_entry.py L73–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L73-L76) `GLEntry.autoname`; [payment_ledger_entry.json L1–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L1-L97) `<module>`; [payment_ledger_entry.json L98–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L98-L207) `<module>`; [payment_ledger_entry.py L24–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L24-L28) `<module>`; [naming.py L186–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L186-L199) `set_new_name`; [naming.py L290–291](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L290-L291) `make_autoname`; [naming.py L297–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L297-L308) `_get_timestamp_prefix`; [naming.py L322–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L322-L324) `_generate_random_string`; [monitor.py L42–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/monitor.py#L42-L45) `get_trace_id`

---

<a id="e-acc-gl-393"></a>

### E-ACC-GL-393 · Exclude GL Entry from linked document discovery

`integration` · trigger `called-by:get_linked_doctypes` · applies to GL Entry · confidence high

GL Entry sets the module flag `exclude_from_linked_with`. When the framework discovers document types pointing to another record, it removes GL Entry from both the ordinary link results and the dynamic link results. It caches the ordinary results and filters dynamic links at lookup time.

**Conditions**

- The candidate must be a noncustom type whose module loads successfully and sets the exclusion flag.

**Edge cases**

- The exclusion pass skips custom types and leaves a candidate in place on an import or key error while loading the module.

**Evidence** [gl_entry.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L25-L25) `<module>`; [linked_with.py L918–936](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L918-L936) `get_linked_doctypes`; [linked_with.py L939–950](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L939-L950) `_get_linked_doctypes`; [linked_with.py L972–993](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L972-L993) `remove_excluded_doctypes`

---

<a id="e-acc-gl-394"></a>

### E-ACC-GL-394 · Additional ledger dimension links

`data-model` · trigger `called-by:make_dimension_in_accounting_doctypes` · applies to GL Entry, Payment Ledger Entry · confidence high

The accounting dimension registry includes both GL Entry and Payment Ledger Entry. When dimension creation targets these documents, each receives a custom Link with the dimension’s field name, label and document type as its target, unless that field name already exists. If the enabled dimension count plus one is even, placement follows `dimension_col_break`. Otherwise it follows `accounting_dimensions_section`. The new field allows changes after submission only for types on the repost list, which includes child types of the configured documents. The routine clears the metadata cache for each processed type even when the field already exists.

**Conditions**

- An absent or empty target list uses the registry. A supplied nonempty list must include the ledger type.
- Creation requires a missing field name. The repost list determines the field’s edit permission after submission.

**Settings**

- Repost Allowed Types supplies the distinct document types used to determine `allow_on_submit`.

**Porting notes**

- These configurable fields are additional to the static definitions. Payment row construction transfers dimension values from the GL row by field name.

**Evidence** [hooks.py L645–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L645-L647) `<module>`; [accounting_dimension.py L297–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L297-L298) `get_doctypes_with_dimensions`; [accounting_dimension.py L142–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L142-L176) `make_dimension_in_accounting_doctypes`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L460–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L460-L467) `get_child_docs`; [utils.py L2208–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2208-L2235) `get_payment_ledger_entries`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

---

<a id="e-acc-gl-395"></a>

### E-ACC-GL-395 · Validate the deferred process before selecting invoices

`validation` · trigger `validate` · applies to Process Deferred Accounting · confidence high

Check date order first. Starting at the lower bound, find the first eligible fiscal year containing the date and advance to the day after its end until past the upper bound. Use the start field label for the first lookup and a generic date label thereafter. Finally check a supplied account against its cached company. Earlier unprocessed service dates can still fail during booking.

**Conditions**

- Both endpoints require coverage. Only a populated account requires a company comparison.

**Steps**

1. Read active years from the company cache or load company years before unrestricted years, newest start first within each group.
2. Accept equality at either boundary and check again after each year traversed.

**Refused when**

- An end before the start stops the run and identifies the reversed dates.
- Missing coverage blocks processing with the uncovered date and company.
- An account belonging to another company is rejected with the account and requested company.

**Evidence** [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [process_deferred_accounting.py L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L37-L42) `ProcessDeferredAccounting.validate`; [process_deferred_accounting.py L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L44-L53) `ProcessDeferredAccounting.validate_fiscal_year`; [process_deferred_accounting.py L55–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L55-L65) `ProcessDeferredAccounting.validate_account_company`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`

**Tests cited** `TestProcessDeferredAccounting.test_account_of_another_company_is_rejected`, `TestProcessDeferredAccounting.test_missing_fiscal_year_inside_the_period_is_rejected`, `TestProcessDeferredAccounting.test_date_outside_fiscal_year_is_rejected`

---

<a id="e-acc-gl-396"></a>

### E-ACC-GL-396 · Choose the return account using booked totals

`defaulting` · trigger `called-by:SalesInvoice.get_gl_entries, SalesInvoice.get_item_income_account` · applies to Sales Invoice · confidence high

Lock the original sale if any deferred return rows identify original items. Preserve each such row already posted on its own deferred account by matching live return voucher detail and account pairs. For remaining candidates, load the cached sale and obtain booked pairs for referenced enabled original items. Use deferred revenue only for preserved rows or an original with the same deferred account and both totals zero. Other return lines use income.

**Conditions**

- Only enabled linked return items qualify. Skip the original amount lookup if all candidates already have qualifying live postings.
- An original row must be enabled, have the same deferred account and have no booked amount unless a live matching return posting already exists.

**Edge cases**

- The posting check uses return type, number and cancellation status without a company predicate. Draft journals count under [E-ACC-GL-100](/kb/rules/e-acc-gl-1/#e-acc-gl-100). Ordinary enabled sales use deferred revenue. Disabled lines use income.

**Evidence** [deferred_revenue.py L283–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L295) `get_already_booked_amounts`; [deferred_revenue.py L317–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L317-L356) `get_already_booked_amounts`; [sales_invoice.py L2259–2302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2259-L2302) `SalesInvoice.get_deferred_return_items`; [sales_invoice.py L2009–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2009-L2022) `SalesInvoice.get_gl_entries`; [sales_invoice.py L2200–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2200-L2212) `SalesInvoice.get_item_income_account`

**Tests cited** `TestSalesInvoice.test_credit_note_after_deferred_revenue_recognition`, `TestSalesInvoice.test_credit_note_for_unrecognized_deferred_revenue`, `TestSalesInvoice.test_deferred_return_account_queries`

---

<a id="e-acc-gl-397"></a>

### E-ACC-GL-397 · Carry the Indian registration into recognition

`integration` · trigger `called-by:deferred_revenue.make_gl_entries.post via AccountsController.get_gl_dict` · applies to Sales Invoice, Purchase Invoice, GL Entry · India-specific · confidence high

Resolve the regional override using the temporary invoice company and its cached country. For India, when the India Compliance override wins, copy a populated company registration (`company_gstin`) to each direct recognition line before application and dimension fields. An empty registration leaves the line unchanged.

**Conditions**

- The company region is India and this override is the last registered for that method.

**Evidence** [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries.post`; [accounts_controller.py L1724–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1741) `AccountsController.get_gl_dict`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`; [__init__.py L136–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L155) `allow_regional`; [hooks.py L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L385) `<module>`; [gl_entry.py L26–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/gl_entry.py#L26-L28) `update_gl_dict_with_regional_fields`; [accounts_controller.py L5561–5563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5561-L5563) `update_gl_dict_with_regional_fields`

---

<a id="e-acc-gl-398"></a>

### E-ACC-GL-398 · Require registration on Indian GST ledger accounts

`validation` · trigger `validate:India Compliance GL Entry hook` · applies to GL Entry · India-specific · confidence high

Skip cancelled rows and rows with a populated company registration. Otherwise read cached company country and GST category. For India unless the category is Unregistered, collect populated central, state, integrated, cess and non-ad-valorem cess accounts from all matching company rows in cached GST Settings. Reject an entry using any of them without `company_gstin`. This separate hook has no repost or period closing exemption.

**Conditions**

- India Compliance is active, the row is live, registration is missing, the company is Indian and not Unregistered, and the account appears in its GST configuration.

**Settings**

- GST Settings `gst_accounts` identifies the protected company accounts.

**Refused when**

- A missing company passed to the account lookup is refused with a request to select one.
- A qualifying GST entry without registration is refused with directions to populate the registration through the GST balance report repair.

**Evidence** [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [hooks.py L205–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L205-L207) `<module>`; [gl_entry.py L10–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/gl_entry.py#L10-L23) `validate`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `get_all_gst_accounts`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`

---

<a id="e-acc-gl-399"></a>

### E-ACC-GL-399 · Check process links after reversal

`integration` · trigger `on_cancel:Process Deferred Accounting` · applies to Process Deferred Accounting, Journal Entry · confidence high

Process cancellation requests reversal of direct entries but does not itself cancel journals. The journal carries a static process link. After the cancellation handler, the framework checks static and then dynamic links unless the document bypasses them. The process lists GL Entry alone among the document types to ignore.

**Conditions**

- The process is being cancelled. Backlink checks require a false `ignore_links` flag.

**Porting notes**

- The framework checks linked documents after the handler returns. Keep reversal and link validation in the same transaction.

**Evidence** [deferred_revenue.py L683–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L683-L736) `book_revenue_via_journal_entry`; [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`; [journal_entry.json L542–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L542-L545) `<module>`; [document.py L1795–1803](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1803) `Document.run_post_save_methods`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`

---

<a id="e-acc-gl-400"></a>

### E-ACC-GL-400 · Invoice choices for merging and outstanding updates

`integration` · trigger `called-by:SalesInvoice.make_gl_entries, PurchaseInvoice.make_gl_entries, InvoiceDiscounting.make_gl_entries` · applies to Sales Invoice, Purchase Invoice, Invoice Discounting · confidence high

Submitted invoices pass a nonempty supplied or generated batch with merging disabled and the repost choice preserved. Sales defer outstanding updates for point of sale, a write-off account or loyalty redemption. Purchases defer them for an invoice marked paid or write-off account. Otherwise request updates. Discounting includes rows with a truthy outstanding amount and always suppresses outstanding updates, passing cancellation for status 2.

**Conditions**

- Invoice posting requires status 1 and rows. Discounting runs on submission and cancellation.

**Edge cases**

- Invoice controllers reverse cancelled vouchers separately. When updates were deferred, purchases refresh the supplier balance afterward and sales refresh the customer balance in the nonempty branch. Use the linked original on a return and the invoice itself otherwise.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [sales_invoice.py L1968–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2007) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [invoice_discounting.py L90–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L90-L92) `InvoiceDiscounting.on_submit`; [invoice_discounting.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L94-L97) `InvoiceDiscounting.on_cancel`; [invoice_discounting.py L128–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L128-L142) `InvoiceDiscounting.make_gl_entries`; [invoice_discounting.py L188–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L188-L188) `InvoiceDiscounting.make_gl_entries`

---

<a id="e-acc-gl-401"></a>

### E-ACC-GL-401 · Journal and payment batch options

`integration` · trigger `on_submit, on_cancel, called-by:JournalEntry.make_gl_entries, PaymentEntry.make_gl_entries, PaymentEntry.make_advance_gl_entries, reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

Journals pass nonempty maps with outstanding updates enabled except for Deferred Expense and Deferred Revenue. Payments normalize the main map before passing it to the batch routine with the same merge choice, so forward processing normalizes again. Both controllers forward cancellation and advance adjustment. A separate payment advance map uses the supplied outstanding choice, default Yes, and default merging. Its cancellation uses partial reversal directly.

**Conditions**

- Payment submission requires zero difference. Separate advance rows require separate party accounting and references to Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry. A supplied reference restricts matching by row name.

**Settings**

- Accounts Settings `merge_similar_account_heads` defaults off for main payment and journal maps.

**Refused when**

- A nonzero payment difference prevents submission and the user must bring it to zero.

**Edge cases**

- After saving a separate-account payment in reconciliation, post each affected reference independently.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L47–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L68) `make_gl_entries`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L309–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L333) `JournalEntry.on_cancel`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [accounts_settings.json L403–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L403-L409) `<module>`; [payment_entry.py L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L266-L273) `PaymentEntry.on_submit`; [payment_entry.py L380–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L385) `PaymentEntry.on_cancel`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1701) `PaymentEntry.add_advance_gl_entries`; [utils.py L557–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L557-L561) `reconcile_against_document`

---

<a id="e-acc-gl-402"></a>

### E-ACC-GL-402 · Stock and asset batch selection

`integration` · trigger `called-by:StockController.make_gl_entries, Asset.make_gl_entries, AssetCapitalization.make_gl_entries, AssetRepair.make_gl_entries` · applies to Stock transactions, Asset, Asset Capitalization, Asset Repair · confidence high

Stock and capitalization controllers pass the repost choice only on submitted documents. Stock uses default merging and capitalization disables merging, and both use separate reversal on cancellation. Asset booking runs only for an asset that passes the eligibility check `validate_make_gl_entry`. It then passes a work-in-progress credit and a fixed asset debit for the purchase amount, dated when available for use, and marks the asset booked (`booked_fixed_asset`). Capitalized repairs pass their cancellation choice only for positive repair cost.

**Conditions**

- On Asset submission the asset must not already be booked (`booked_fixed_asset`), must not be a Composite Component and must pass `validate_make_gl_entry`.
- The daily job `make_post_gl_entry` takes submitted, unbooked assets available through today in categories with `enable_cwip_accounting` set, and applies the same `validate_make_gl_entry` check. Its asset filter has no separate Composite Component exclusion.
- Eligibility: a Composite Asset passes at once. Any other asset needs a purchase document, which is the purchase invoice when that invoice updates stock and the purchase receipt otherwise; without one nothing is posted.
- For a purchase invoice, a GL row of that invoice on the fixed asset account stops booking, because the cost is already there. Otherwise a GL row on the work-in-progress account is required.
- For a purchase receipt, a work-in-progress account must resolve and the receipt must have a GL row on it. These GL searches match voucher number and account only.
- The posting itself also requires the asset to be available by today, and either a Composite Asset or a purchase document with a purchase amount.
- A Composite Asset is additionally skipped when it has no submitted capitalization, or when that capitalization already has a nonzero debit on its target fixed asset account, counting cancelled rows too.
- Repair submission and cancellation require capitalization of repair cost and a positive total.
- Submitted stock transactions need stock or packed items with perpetual inventory, a fixed asset item or provisional accounting. Submitted capitalizations need rows.

**Steps**

1. Check eligibility, resolve the fixed asset account from the asset category and the work-in-progress account, apply the date, amount and capitalization conditions, post the two rows and mark the asset booked. The eligibility rules are also stated in [E-ASSETS-048](/kb/rules/e-assets-1/#e-assets-048) and the daily job in [E-ASSETS-055](/kb/rules/e-assets-1/#e-assets-055).

**Settings**

- Company `enable_perpetual_inventory` defaults to zero on a falsy lookup. The separate `enable_provisional_accounting_for_non_stock_items` switch can qualify the document independently.

**Refused when**

- Booking is refused when the asset category has no fixed asset account for the company; the user is asked to set it. The lookup happens for a non-composite asset once it has a purchase document, and again when posting.
- During the eligibility check of a non-composite asset, a failed work-in-progress account lookup is raised when the category has work-in-progress accounting enabled, asking for the account in the asset category or company. Otherwise, and during posting, the failure is ignored.

**Edge cases**

- The daily job handles each asset separately: a failure is rolled back and logged, and the other assets are still posted.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [asset_capitalization.py L465–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L465-L474) `AssetCapitalization.make_gl_entries`; [asset.py L1114–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1114-L1160) `Asset.make_gl_entries`; [asset.py L1078–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1078-L1084) `Asset.get_purchase_document`; [asset.py L1162–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1162-L1178) `Asset.check_asset_capitalization_gl_entries`; [asset.py L1270–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1270-L1283) `has_gl_entries`; [asset_repair.py L405–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L405-L411) `AssetRepair.make_gl_entries`; [asset_repair.py L225–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L225-L236) `AssetRepair.on_submit`; [asset_repair.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L248-L254) `AssetRepair.on_cancel`; [asset.py L266–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L266-L275) `Asset.on_submit`; [asset.py L1041–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1041-L1076) `Asset.validate_make_gl_entry`; [asset.py L1086–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1086-L1099) `Asset.get_fixed_asset_account`; [asset.py L1101–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1101-L1112) `Asset.get_cwip_account`; [asset.py L1486–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1486-L1509) `get_asset_account`; [asset.py L1309–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1309-L1326) `make_post_gl_entry`; [asset.py L1329–1342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1329-L1342) `post_cwip_gl_entry`; [hooks.py L569–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L579) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-gl-403"></a>

### E-ACC-GL-403 · Submit period closing batches without merging

`integration` · trigger `on_submit via PeriodClosingVoucher.post_closing_entries, process_gl_and_closing_entries or summarize_and_post_ledger_entries` · applies to Period Closing Voucher, Process Period Closing Voucher · confidence high

Mark closing work in progress. Legacy processing runs directly unless estimated GL rows exceed 100000, when it queues the work with a timeout of 1800 seconds and alerts the user. The alternative saves and submits a processing document. Its summary locks that document and checks eligibility before combining profit and loss reversals with closing account entries. Both routes disable merging for nonempty batches and skip payment creation.

**Conditions**

- The summary requires a submitted process in Running status and a submitted, unprocessed parent. Other process statuses return without posting.

**Settings**

- Accounts Settings `use_legacy_controller_for_pcv` defaults on.

**Refused when**

- An unsubmitted processing document stops the job with a request to submit it.
- An unsubmitted parent stops the job with a request to submit the closing voucher.
- Completed parent processing, any live parent GL row or any parent closing balance blocks the job as already processed.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L47–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L68) `make_gl_entries`; [period_closing_voucher.py L334–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L334-L340) `PeriodClosingVoucher.on_submit`; [period_closing_voucher.py L372–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L372-L386) `PeriodClosingVoucher.make_gl_entries`; [period_closing_voucher.py L388–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L388-L393) `PeriodClosingVoucher.post_closing_entries`; [period_closing_voucher.py L686–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L686-L691) `process_gl_and_closing_entries`; [process_period_closing_voucher.py L486–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L486-L499) `summarize_and_post_ledger_entries`; [process_period_closing_voucher.py L57–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L57-L65) `ProcessPeriodClosingVoucher.validate_processing`; [process_period_closing_voucher.py L67–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L67-L79) `ProcessPeriodClosingVoucher.validate_parent_pcv`; [accounts_settings.json L633–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L633-L638) `<module>`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`, `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`

---

<a id="e-acc-gl-404"></a>

### E-ACC-GL-404 · Route employee accounting batches

`integration` · trigger `on_submit, on_cancel via ExpenseClaim.make_gl_entries, Gratuity.create_gl_entries and LeaveEncashment.create_gl_entries` · applies to Expense Claim, Gratuity, Leave Encashment · confidence high

Employee claims, gratuities and leave encashments pass their generated rows and cancellation choice to the shared batch routine with default merging and outstanding updates. Leave encashments use this route only for payment by Payment Entry. Gratuity submission uses it outside salary slips but cancellation invokes it unconditionally.

**Conditions**

- An expense claim requires positive sanctioned total and, for cancellation, a payable account. Submission also requires an approval status other than Draft.

**Refused when**

- Draft approval blocks claim submission and asks for an approval or rejection.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [expense_claim.py L195–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L195-L200) `ExpenseClaim.on_submit`; [expense_claim.py L210–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L210-L219) `ExpenseClaim.on_cancel`; [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [leave_encashment.py L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L45-L52) `LeaveEncashment.on_submit`; [leave_encashment.py L71–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L71-L72) `LeaveEncashment.on_cancel`; [leave_encashment.py L293–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L293-L295) `LeaveEncashment.create_gl_entries`; [gratuity.py L52–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L52-L56) `Gratuity.on_submit`; [gratuity.py L58–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L58-L61) `Gratuity.on_cancel`; [gratuity.py L63–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L63-L65) `Gratuity.create_gl_entries`

---

<a id="e-acc-gl-405"></a>

### E-ACC-GL-405 · Gate loan batches before ledger processing

`integration` · trigger `called-by:LoanController.make_gl_entries through the loan, demand, accrual, disbursement, repayment, adjustment, refund and write-off controllers` · applies to Loan, Loan Demand, Loan Interest Accrual, Loan Repayment, Loan Disbursement, Loan Refund, Loan Balance Adjustment, Loan Write Off · confidence high

The loan controller forwards the supplied posting options only when company loan accounting is enabled. For disbursements, demands, interest accruals and repayments it skips imported records and request or document imports. Loan opening entries instead reach this route on imported loan submission. Demand and interest accrual skip individual batches during consolidation on or after its configured start, using demand date and posting date respectively, falling back to today.

**Conditions**

- Company loan accounting must be enabled. Consolidation requires both the switch and a start date. Refund cancellation requires a loan product.
- Loan openings and repayments reverse directly on cancellation. Imported repayment, disbursement, demand and accrual batches do not pass the controller import gate.

**Steps**

1. Disable merging for demands, accruals, balance adjustments, refunds and write-offs. Disbursements normalize cancellation maps before forwarding. Loan opening cancellations and imported accrual cancellations reverse existing entries directly.
2. Repayments bypass batch posting for charges waivers and restructured principal capitalization. Cancellation uses separate reversal. Disable merging for interest and penalty waivers. For salary repayment without employee-based payroll accounting, temporarily waive the party requirement and restore it after a successful call.

**Settings**

- Company `enable_loan_accounting` gates forwarding. Company `loan_gl_consolidation` and `loan_gl_consolidation_start_date` defer individual demand and accrual batches.

**Refused when**

- A loan refund without the product customer refund account stops with a request to configure it.

**Edge cases**

- The charges waiver branch returns before the merge choice. A negative excess and a positive difference between payable and paid charges request another waiver repayment for that difference.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [loan_controller.py L10–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L10-L28) `LoanController.make_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`; [utils.py L419–437](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L419-L437) `gl_consolidation_enabled`; [loan.py L457–464](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L457-L464) `Loan.on_submit`; [loan.py L752–777](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L752-L777) `Loan.make_gl_entries`; [loan_demand.py L139–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L139-L151) `LoanDemand.make_gl_entries`; [loan_interest_accrual.py L186–205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L186-L205) `LoanInterestAccrual.make_gl_entries`; [loan_repayment.py L2236–2272](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2236-L2272) `LoanRepayment.make_gl_entries`; [loan_balance_adjustment.py L173–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L173-L178) `LoanBalanceAdjustment.make_gl_entries`; [loan_refund.py L137–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L137-L151) `LoanRefund.make_gl_entries`; [loan_refund.py L196–196](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L196-L196) `LoanRefund.make_gl_entries`; [loan_refund.py L64–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L64-L68) `LoanRefund.on_cancel`; [loan_disbursement.py L904–908](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L904-L908) `LoanDisbursement.make_gl_entries`; [loan_write_off.py L263–263](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L263-L263) `LoanWriteOff.make_gl_entries`

---

<a id="e-acc-gl-406"></a>

### E-ACC-GL-406 · Post loan partner shares on invoice submission

`posting` · trigger `on_submit:lending.overrides.sales_invoice.make_partner_charge_gl_entries` · applies to Sales Invoice · confidence high

Read the loan partner’s shareable types and collection percentages into a lookup and obtain its payable account. Apply the item code percentage to item base amount and separately to each linked item tax amount. Missing percentages contribute zero. For each positive result append a debit to income or the corresponding tax head and a credit to partner payable. Send the accumulated rows with default posting options when company loan accounting is enabled.

**Conditions**

- The invoice has a partner with partner accounting enabled. Only positive shares generate rows. The company switch gates dispatch.

**Settings**

- Loan Partner `enable_partner_accounting` and Company `enable_loan_accounting` must both be enabled.

**Formula**

Share = amount × collection percentage / 100, without explicit rounding.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item income or tax account | Partner payable | Use the same share on company and account sides, with customer opposing text, item center and item project or invoice project. | The submission hook supplies no cancellation option. Invoice reversal follows E-ACC-GL-400. |

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [hooks.py L162–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L162-L166) `<module>`; [sales_invoice.py L92–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L92-L135) `make_partner_charge_gl_entries`; [sales_invoice.py L148–179](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L148-L179) `make_partner_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="e-acc-gl-407"></a>

### E-ACC-GL-407 · Route Indian tax batches

`integration` · trigger `on_submit via BillofEntry.on_submit, ISDController.make_gl_entries and make_gst_revesal_entry_from_advance_payment, on_update_after_submit for payments` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice, Payment Entry · India-specific · confidence high

Bill of Entry passes its regionalized entries with batch defaults. The distribution and recipient invoice controllers pass nonempty maps with merging disabled. Both invoice types and Bill of Entry reverse separately by voucher on cancellation. Payment submission and reconciliation updates send new GST reversal rows with batch defaults. Existing GL matches skip the batch for that reference and can recreate a missing linked payment entry separately.

**Conditions**

- Payments require taxes and a Sales Invoice or Journal Entry reference yielding GST shares. No rows means no batch processing.
- A new reference must pass the outstanding check. Existing GL rows never generate another general ledger batch for the same match.

**Steps**

1. Sum base tax by configured GST account, skipping references with no matching tax. Use base paid less included additions plus included deductions as the taxable base. Multiply each total by the reference base allocation divided by that base and round at base tax precision. A zero base gives zero proportional tax. For the final reference when fully allocated, subtract every other rounded share from the account total instead.
2. Use the later of payment and reference posting dates. Match existing rows on date, reference row name and generated remarks. A matching linked payment row ends processing. Otherwise recreate only the payment row as an advance adjustment with outstanding updates disabled if GL already exists.
3. For a new reversal, divide aggregate taxes by the payment rate or one, rounding at allocated amount precision in party account currency. Compare this amount plus allocation against outstanding. Fetch missing outstanding from reference details or add back allocation to a supplied balance on reconciliation.
4. Credit the reference account against the referenced document and debit each tax account against the payment.

**Refused when**

- When the balance is missing, lack of read permission on the reference prevents retrieval.
- Excess over outstanding strictly greater than 1 blocks posting with the reference and both amounts in party account currency.

**Edge cases**

- Receipt conversion uses the source rate and other payments use the target rate. A missing balance uses the referenced sales outstanding or, for a submitted journal, the sum of linked payment amounts in account currency by opposing number and party pair.
- Base allocation uses the allocated amount times the source rate for receipts, target rate for payments or one otherwise, rounded at base paid precision.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [bill_of_entry.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L86) `BillofEntry.on_submit`; [bill_of_entry.py L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L94) `BillofEntry.on_cancel`; [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [isd_recipient_invoice.py L53–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L53-L54) `ISDRecipientInvoice.on_submit`; [isd_distribution_invoice.py L51–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L51-L52) `ISDDistributionInvoice.on_submit`; [payment_entry.py L92–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L92-L96) `on_submit`; [payment_entry.py L99–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L99-L101) `on_update_after_submit`; [payment_entry.py L145–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L145-L159) `make_gst_revesal_entry_from_advance_payment`; [payment_entry.py L162–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L162-L170) `update_gl_for_advance_gst_reversal`; [payment_entry.py L173–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L173-L286) `_get_gl_for_advance_gst_reversal`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`; [payment_entry.py L3076–3101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3101) `get_reference_details`; [payment_entry.py L3138–3146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3138-L3146) `get_reference_details`; [payment_entry.py L3043–3057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3057) `get_outstanding_on_journal_entry`; [payment_entry.py L289–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L289-L314) `get_proportionate_taxes_for_reversal`; [payment_entry.py L317–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L317-L319) `get_taxable_base_amount`; [payment_entry.py L322–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L322-L327) `get_proportionate_tax`; [payment_entry.py L330–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L330-L337) `get_proportionate_taxes_for_row`; [payment_entry.py L340–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L340-L355) `balance_taxes`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`

---

<a id="e-acc-gl-408"></a>

### E-ACC-GL-408 · Derive opposing text on deferred journal drafts

`defaulting` · trigger `validate:Journal Entry via set_against_account` · applies to Journal Entry · confidence high

The recognition helper does not pass opposing text into the journal. After reference checks on a draft deferred journal, fetch the customer for each Sales Invoice reference and the supplier for other references. Write it to the child’s opposing account field. Journal GL construction later takes that text from the child and keeps the invoice as opposing voucher and the original detail as voucher detail.

**Conditions**

- Draft status and Deferred Revenue or Deferred Expense select this lookup. Only rows with a nonzero company side enter the deferred journal map.

**Evidence** [deferred_revenue.py L683–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L683-L736) `book_revenue_via_journal_entry`; [journal_entry.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L154-L157) `JournalEntry.validate`; [journal_entry.py L952–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L952-L961) `JournalEntry.set_against_account`; [journal_entry.py L1187–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1187-L1228) `JournalEntry.build_gl_map`

---

<a id="e-acc-gl-409"></a>

### E-ACC-GL-409 · Recalculate deferred journal sides on save

`calculation` · trigger `validate via book_revenue_via_journal_entry.post` · applies to Journal Entry · confidence high

On journal validation overwrite each line’s account type and currency from the cached account when found, falling back to company currency for a blank currency. The deferred builder does not set the multi-currency switch, whose schema default is off. Foreign accounts require that switch even when the invoice itself is foreign. Round each account side at its own field precision, multiply by the row rate, then round at the corresponding company side precision. This replaces the company amounts provided at construction.

**Conditions**

- The deferred journal reaches validation on save or submission. Any alternate account currency requires `multi_currency`.

**Steps**

1. Use a unit rate for company currency. Refresh foreign rates if absent, equal to one or attached to a named invoice with a posting date, unless `ignore_exchange_rate` is set. For a named invoice use its conversion rate or one when falsy.
2. After recalculation check for empty sides, then accumulate debit and credit separately from zero. Round each running sum at its total field precision after each row. Round the difference at its own precision and require zero before submission outside imports.

**Refused when**

- A foreign account with the switch off stops validation and prompts the user to enable multiple currencies.
- Failure to find the account during rate lookup prompts selection of a valid account.
- A remaining falsy rate stops validation and identifies the row requiring a rate.
- Two zero company sides are refused with the affected row.
- Two populated sides on one row are refused as simultaneous debit and credit.
- Outside import a nonzero difference blocks submission and reports the imbalance.

**Formula**

Company side = round(round(account side, account side precision) × rate, company side precision). Difference = round(total debit − total credit, difference precision).

**Evidence** [deferred_revenue.py L683–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L683-L736) `book_revenue_via_journal_entry`; [deferred_revenue.py L738–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L738-L741) `book_revenue_via_journal_entry.post`; [journal_entry.py L141–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L141-L148) `JournalEntry.validate`; [journal_entry.py L1005–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1005-L1025) `JournalEntry.validate_multi_currency`; [journal_entry.py L1040–1072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1040-L1072) `JournalEntry.set_exchange_rate`; [journal_entry.py L1775–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1775-L1817) `get_exchange_rate`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [journal_entry.py L975–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L975-L979) `JournalEntry.validate_debit_credit_amount`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [journal_entry.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L212-L215) `JournalEntry.before_submit`; [journal_entry.py L981–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L981-L988) `JournalEntry.validate_total_debit_and_credit`; [journal_entry.json L260–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L260-L266) `<module>`

---

<a id="e-acc-gl-410"></a>

### E-ACC-GL-410 · Clear out-of-range service stops in the browser

`validation` · trigger `client:service_stop_date` · applies to Sales Invoice Item, Purchase Invoice Item · confidence high

When the stop field is populated, parse start, end and stop as browser dates. Check the lower bound before the upper bound. Clear the stop to an empty string before raising either error. Equality passes and this handler does not inspect the deferral switch or stored stop.

**Conditions**

- Only a populated stop triggers browser comparisons. Invalid parsed dates do not satisfy the corresponding strict comparison.

**Refused when**

- An earlier stop is cleared and the user is told that service must have started.
- A stop after the end is cleared and the user is told that the service end is the latest allowed date.

**Evidence** [deferred_revenue.py L31–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L46) `validate_service_stop_date`; [transaction.js L1950–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1950-L1966) `<module>`; [sales_common.js L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L8-L8) `<module>`; [buying.js L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L8-L8) `<module>`; [sales_invoice.js L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L13-L14) `<module>`; [purchase_invoice.js L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L13-L13) `<module>`

---

<a id="e-acc-gl-411"></a>

### E-ACC-GL-411 · Set the manual processing interval and account choices

`defaulting` · trigger `client:setup, onload, end_date` · applies to Process Deferred Accounting · confidence high

Loading a draft with a posting date replaces the start with one calendar month before that date and the end with that date. Other loads leave the dates intact. The optional account field appears when a type is set. Its picker filters to nongroup accounts of the selected company. A supplied process type further limits Income to Liability and other types to Asset. The script also registers a document type query limited to Sales Invoice and Purchase Invoice.

**Conditions**

- The date defaults require draft status and a posting date. A populated end triggers the date order check. Root classification filtering requires a populated type.

**Refused when**

- An end before the start stops the field change with a warning about reversed dates.

**Edge cases**

- The process schema requires company, type, posting date and both bounds. Posting date defaults to today. The standard field list contains no document type field for that query.

**Evidence** [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [process_deferred_accounting.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L4-L21) `<module>`; [process_deferred_accounting.js L40–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L40-L52) `<module>`; [datetime.js L97–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datetime.js#L97-L99) `<module>`; [process_deferred_accounting.json L10–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.json#L10-L81) `<module>`

---

<a id="e-acc-gl-412"></a>

### E-ACC-GL-412 · Prevent manual processing while automation is active

`validation` · trigger `client:validate` · applies to Process Deferred Accounting · confidence high

The browser waits for Accounts Settings and rejects manual validation when automatic processing is truthy. A falsy value allows validation to finish. The server submission handler itself selects a converter without repeating this client check.

**Conditions**

- The browser receives a truthy `automatically_process_deferred_accounting_entry` setting.

**Settings**

- Accounts Settings `automatically_process_deferred_accounting_entry` defaults on.

**Refused when**

- With automation enabled the user must disable automatic deferred processing before creating a manual run.

**Evidence** [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [accounts_settings.json L231–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L231-L236) `<module>`; [process_deferred_accounting.js L23–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L23-L38) `<module>`

---

<a id="e-acc-gl-414"></a>

### E-ACC-GL-414 · Correct payment conversion rounding before normalization

`calculation` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

After payment, deduction, tax and regional rows, compute the available base and signed rounding remainder under [E-ACC-GL-354](/kb/rules/e-acc-gl-3/#e-acc-gl-354) and [E-ACC-GL-356](/kb/rules/e-acc-gl-3/#e-acc-gl-356). A negative remainder is suppressed if allocation exceeds the rounded payment balance. For a nonzero result invoke [E-ACC-GL-076](/kb/rules/e-acc-gl-1/#e-acc-gl-076) through [E-ACC-GL-079](/kb/rules/e-acc-gl-1/#e-acc-gl-079) directly, without the usual imbalance threshold. Then fill only absent transaction currency and rate keys on every row.

**Conditions**

- The payment map builder runs even for cancellation. Only a nonzero rounded remainder requests a correction.

**Steps**

1. Start with company currency at rate one. Prefer a different paid-from currency at the source rate, otherwise a different paid-to currency at the target rate.
2. For the remainder calculation use the source rate for Receive and target rate otherwise. Negate the remainder only for Pay before rounding.

**Edge cases**

- There is no local protection against division by zero. An existing key with a null value is retained.

**Formula**

Company difference = signed remainder rounded at `difference_amount` precision. Transaction difference = company difference / transaction exchange rate. Use difference precision for correction.

**Evidence** [payment_entry.py L1517–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1517-L1525) `PaymentEntry.build_gl_map`; [payment_entry.py L1527–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1527-L1530) `PaymentEntry.set_transaction_currency_and_rate_in_gl_map`; [payment_entry.py L1494–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1494-L1504) `PaymentEntry.set_transaction_currency_and_rate`; [payment_entry.py L1506–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1517) `PaymentEntry.build_gl_map`; [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [payment_entry.py L1303–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1303-L1313) `PaymentEntry.get_base_unallocated_amount`; [payment_entry.py L1315–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1315-L1328) `PaymentEntry.get_unallocated_amount_rounding`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`; [general_ledger.py L591–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L591-L597) `make_round_off_gle`

**Tests cited** `TestPaymentEntry.test_reconcile_rounded_foreign_advance`

---

<a id="e-acc-gl-415"></a>

### E-ACC-GL-415 · Select originals by voucher for cancellation and repost

`integration` · trigger `called-by:SalesInvoice.make_gl_entries, PurchaseInvoice.make_gl_entries, StockController.make_gl_entries, Asset.on_cancel, AssetCapitalization.make_gl_entries, PeriodClosingVoucher.reverse_closing_entries, _repost_allowed_hook_doctypes and Dunning migration` · applies to Sales Invoice, Purchase Invoice, Asset, Asset Capitalization, Period Closing Voucher, Dunning, stock vouchers, Repost Accounting Ledger · confidence high

Invoke the locked lookup in [E-ACC-GL-080](/kb/rules/e-acc-gl-1/#e-acc-gl-080) with voucher type and name. The closing reversal explicitly supplies the period end as its posting date. The other callers here leave the date to the reversal routine. Closing reversal can run synchronously or after commit under [E-ACC-GL-439](/kb/rules/e-acc-gl-4/#e-acc-gl-439).

**Conditions**

- Use the applicable caller condition below. No matching live rows means no reversal.

**Steps**

1. Cancelled stock controller vouchers, Purchase Invoice and Asset Capitalization use this path. Cancelled Sales Invoice needs rows or both stock updating and perpetual inventory. Asset cancellation excludes Composite Component.
2. Period Closing Voucher reverses before deleting closing entries and marking ledger processing complete.
3. For a hook-allowed repost with a callable posting method, reverse first only when cancelled rows are retained. Use the method’s cancellation argument when declared, otherwise use voucher lookup. Then post again.
4. The Dunning migration reverses submitted documents still unresolved.

**Evidence** [general_ledger.py L728–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L758) `make_reverse_gl_entries`; [sales_invoice.py L1968–1976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L1976) `SalesInvoice.make_gl_entries`; [sales_invoice.py L1992–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1992-L2007) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [stock_controller.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L378) `StockController.make_gl_entries`; [asset.py L289–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L289-L295) `Asset.on_cancel`; [asset_capitalization.py L474–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L474-L475) `AssetCapitalization.make_gl_entries`; [period_closing_voucher.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L399-L406) `PeriodClosingVoucher.reverse_closing_entries`; [repost_accounting_ledger.py L431–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L431-L440) `_repost_allowed_hook_doctypes`; [single_to_multi_dunning.py L58–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/single_to_multi_dunning.py#L58-L64) `execute`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [period_closing_voucher.py L663–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L663-L678) `PeriodClosingVoucher.cancel_gl_entries`

---

<a id="e-acc-gl-416"></a>

### E-ACC-GL-416 · Regional voucher and reference reversals

`integration` · trigger `on_cancel:Bill of Entry and ISD controller, before_submit:Unreconcile Payment` · applies to Bill of Entry, Unreconcile Payment, ISD transactions · India-specific · confidence high

Bill of Entry and ISD cancellation reverse by voucher identity. When unreconciling a Payment Entry, find all submitted reference names under that payment matching each allocation’s reference type and name. For each reference load every GL row for that payment and detail without filtering cancellation status. If any exist, first mark all matching rows cancelled and then send the loaded rows to partial reversal under [E-ACC-GL-082](/kb/rules/e-acc-gl-1/#e-acc-gl-082).

**Conditions**

- Unreconciliation requires a Payment Entry and a matching reference with GL rows. Other vouchers exit the hook.

**Edge cases**

- This preliminary cancellation occurs even in immutable mode. The subsequent partial update does not reset that flag.

**Evidence** [general_ledger.py L744–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L744-L755) `make_reverse_gl_entries`; [general_ledger.py L777–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L777-L802) `make_reverse_gl_entries`; [hooks.py L328–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L328-L330) `<module>`; [unreconcile_payment.py L5–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/unreconcile_payment.py#L5-L23) `before_submit`; [unreconcile_payment.py L25–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/unreconcile_payment.py#L25-L37) `reverse_gst_adjusted_against_payment_entry`; [bill_of_entry.py L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L94) `BillofEntry.on_cancel`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

---

<a id="e-acc-gl-417"></a>

### E-ACC-GL-417 · Lending requests for voucher reversals

`integration` · trigger `called-by:Loan, LoanInterestAccrual and LoanRepayment.make_gl_entries, LoanRefund.cancel_v15_refund, LoanAccrualRepost.repost_interest_accruals and ProcessLoanAccounting.on_cancel` · applies to Loan, Loan Interest Accrual, Loan Refund, Loan Repayment, Loan Accrual Repost, Process Loan Accounting · confidence high

These callers request voucher lookup under [E-ACC-GL-080](/kb/rules/e-acc-gl-1/#e-acc-gl-080). Loan and imported accrual cancellation forward the advance adjustment flag. Loan Repayment passes today explicitly even for a mutable ledger. The remaining calls use the reversal date default.

**Conditions**

- The applicable lending path must reach one of the following branches.

**Steps**

1. Loan and imported accrual cancellations require company loan accounting. Imported accruals skip direct reversal if consolidation is enabled with a start date on or before posting.
2. Charges Waiver and restructured Principal Capitalization exit before the Loan Repayment cancellation branch.
3. Process Loan Accounting cancellation and Loan Refund cancellation without a loan product use direct lookup.
4. For written-off or settled loans with a nonsettlement write-off date, accrual repost reverses submitted accruals with live rows dated by accrual posting on or after that date.

**Evidence** [general_ledger.py L728–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L758) `make_reverse_gl_entries`; [loan.py L752–759](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L752-L759) `Loan.make_gl_entries`; [loan_interest_accrual.py L187–200](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L187-L200) `LoanInterestAccrual.make_gl_entries`; [loan_repayment.py L2240–2256](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2240-L2256) `LoanRepayment.make_gl_entries`; [loan_refund.py L64–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L64-L70) `LoanRefund.on_cancel`; [loan_refund.py L72–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L72-L79) `LoanRefund.cancel_v15_refund`; [loan_accrual_repost.py L36–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L36-L63) `LoanAccrualRepost.repost_interest_accruals`; [process_loan_accounting.py L116–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L116-L120) `ProcessLoanAccounting.on_cancel`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`; [utils.py L419–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L419-L438) `gl_consolidation_enabled`

---

<a id="e-acc-gl-418"></a>

### E-ACC-GL-418 · Explain a row budget overrun

`report` · trigger `called-by:compare_expense_with_budget during allocation and after submission` · applies to GL Entry, Budget · confidence high

For a nonzero expense increment leave requested and ordered figures at zero. Otherwise compute both for display without adding them to GL spend. Show annual or accumulated monthly scope, account, budget dimension, limit and existing or projected overrun in company currency. Include links for actuals, requests and unbilled orders using the budget dimension value, account, company and full fiscal year span.

**Conditions**

- Compute breakdown amounts for an active comparison under [E-ACC-GL-346](/kb/rules/e-acc-gl-3/#e-acc-gl-346). Show links only on a positive rounded excess.

**Steps**

1. For the row expense account and populated dimension, sum outstanding stock quantity times rate divided by conversion factor on submitted, unstopped purchase requests scheduled in the fiscal span. Require stock quantity above ordered quantity.
2. Sum positive unbilled item amounts times order conversion rate, defaulting a null rate to one, on submitted nonclosed purchase orders transacted in the same span with the same filters. Empty aggregates give zero.
3. The ledger link excludes cancelled rows. Request and order links filter submitted records below 100 percent ordered or billed respectively, with the same parent status and date restrictions.

**Evidence** [general_ledger.py L232–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L232-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget.py L601–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L601-L641) `compare_expense_with_budget`; [budget.py L648–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L648-L731) `get_expense_breakup`; [budget.py L748–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L748-L772) `get_requested_amount`; [budget.py L775–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L775-L807) `get_ordered_amount`; [budget.py L810–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L810-L824) `get_other_condition`

---

<a id="e-acc-gl-419"></a>

### E-ACC-GL-419 · Build a browser party request

`integration` · trigger `client:buying and sales controllers, Quotation, Customer Opportunity, Dunning, Maintenance Schedule, Maintenance Visit, Installation Note, Warranty Claim, Stock Entry and invoice handlers` · applies to all transactions · confidence high

When the shared form helper builds arguments, prefer a customer outside Purchase Order or a named Quotation or Opportunity party. Use the customer or party name and selling default, taking Lead, Prospect or CRM Deal from the quotation target when selected. Otherwise use a supplier with bill date and buying default. If still unresolved, try the sales or purchase type sets, then stop without an inferred party. Supply posting date or transaction date and request terms unless default terms are ignored.

**Conditions**

- The shared helper defaults to the public endpoint under [E-ACC-GL-115](/kb/rules/e-acc-gl-1/#e-acc-gl-115). Explicit argument objects bypass inference and its empty-party exit. Opportunity uses this call for Customer.

**Steps**

1. For Quotation, Sales Order, Delivery Note and Sales Invoice fill absent company address from the form.
2. For Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice fill missing company address from billing, then missing shipping and dispatch from their respective form fields.

**Evidence** [party.py L78–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L78-L99) `get_party_details`; [party.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L6-L7) `<module>`; [party.js L14–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L14-L80) `<module>`; [party.js L426–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L426-L431) `<module>`; [buying.js L165–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L165-L170) `<module>`; [sales_common.js L174–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L174-L179) `<module>`; [quotation.js L93–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L93-L101) `<module>`; [opportunity.js L36–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L36-L41) `<module>`; [dunning.js L150–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L150-L152) `<module>`; [maintenance_schedule.js L38–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L38-L40) `<module>`; [maintenance_visit.js L61–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L61-L63) `<module>`; [installation_note.js L40–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.js#L40-L42) `<module>`; [warranty_claim.js L56–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.js#L56-L58) `<module>`; [stock_entry.js L1907–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1907-L1909) `<module>`

---

<a id="e-acc-gl-420"></a>

### E-ACC-GL-420 · Guard and apply browser party changes

`state` · trigger `client:erpnext.utils.get_party_details` · applies to all transactions · confidence high

Check the date before the company. On failure clear and refresh the party field before refusing. Compare only the party identity with the last party whose details were loaded. On equality send the current currency. On change reset price list to the buying default for Supplier or selling default otherwise and request [E-ACC-GL-116](/kb/rules/e-acc-gl-1/#e-acc-gl-116). Send the form company and type with the query.

**Conditions**

- The browser has a request under [E-ACC-GL-419](/kb/rules/e-acc-gl-4/#e-acc-gl-419). Apply results only when a response payload exists.

**Steps**

1. Prefer the party name field if present, otherwise the matching customer, supplier or lead field, falling back to the first available in that order.
2. Store withholding category and group on the form, remember the old template, record the new party and set the update flag while applying returned values.
3. After clearing the flag, if a template disappeared and a totals calculator exists, retain only tax rows created by a shipping rule and recalculate. Invoke any callback, refresh and add the previous route’s Item to a new form with no item rows when coming from an Item.

**Refused when**

- With a taxes field and no request date, require the posting or transaction date and a fresh party selection.
- With no company on the form, require company selection before choosing the party again.

**Evidence** [party.py L78–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L78-L99) `get_party_details`; [party.py L117–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L117-L121) `get_party_details`; [party.js L82–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L82-L153) `<module>`; [party.js L155–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L155-L174) `<module>`; [party.js L433–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L433-L447) `<module>`; [party.js L459–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L459-L477) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-421"></a>

### E-ACC-GL-421 · Invoice party change options

`defaulting` · trigger `client:Sales Invoice and POS Invoice customer, Purchase Invoice supplier` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

Send posting date, current party account and price list through the shared helper. Sales Invoice sends its profile in POS mode. Purchase Invoice also sends bill date. Both request default terms only when the return flag equals zero and default terms are allowed. POS Invoice passes its profile and company address, leaving the terms request at the server default. On Sales Invoice, when the handler was not skipped and a customer is set, it then also calls `get_loyalty_programs`. No program does nothing, more than one opens a dialog asking the user to choose, and exactly one is written to the customer by `set_loyalty_program`.

**Conditions**

- Skip during party updates. Sales and Purchase Invoice also skip after mapping, Purchase Invoice skips an intercompany reference, and POS Invoice requires a customer.

**Steps**

1. On Sales Invoice set the withholding flag if either withholding default exists, clear withholding rows and reapply pricing. Purchase Invoice applies pricing before the same withholding refresh.
2. Purchase Invoice restores and refreshes the prior terms template when link triggers are explicitly false. POS Invoice reapplies pricing.
3. The loyalty lookup returns only the existing program for an already enrolled customer. The assignment is a server write that saves the Customer only when the user has write permission. See [E-ACC-SINV-605](/kb/rules/e-acc-sinv-5/#e-acc-sinv-605) and [E-ACC-SINV-923](/kb/rules/e-acc-sinv-8/#e-acc-sinv-923).

**Refused when**

- The loyalty program lookup is refused when the user lacks read permission on the Customer.

**Evidence** [party.py L78–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L78-L96) `get_party_details`; [sales_invoice.js L457–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L457-L486) `<module>`; [purchase_invoice.js L358–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L358-L394) `<module>`; [pos_invoice.js L145–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L145-L164) `<module>`; [sales_invoice.js L488–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L488-L511) `<module>`; [sales_invoice.py L3702–3712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3702-L3712) `get_loyalty_programs`; [sales_invoice.py L3715–3720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3715-L3720) `set_loyalty_program`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-gl-422"></a>

### E-ACC-GL-422 · Direct party calls for quotations and intercompany taxes

`integration` · trigger `client:Request for Quotation Supplier.supplier and called-by:sales_invoice.update_taxes` · applies to Request for Quotation, Sales Order, Sales Invoice, Purchase Order, Purchase Invoice · confidence high

The quotation supplier row queries the public endpoint with supplier and company only, then copies contact person and email from the returned mapping. Intercompany mapping instead refreshes taxes by party, type, company, destination type and addresses, without passing dates or enabling tax fallback. It writes both returned template and tax rows even if missing.

**Conditions**

- The supplier-row callback requires a response mapping. Purchase targets use supplier address and pass shipping as company address. The other branch supplies customer, company and named shipping addresses.

**Evidence** [party.py L78–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L78-L99) `get_party_details`; [request_for_quotation.js L335–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L335-L351) `<module>`; [sales_invoice.py L3296–3304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3296-L3304) `make_inter_company_transaction.update_details`; [sales_invoice.py L3336–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3336-L3349) `make_inter_company_transaction.update_details`; [sales_invoice.py L3368–3377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3368-L3377) `make_inter_company_transaction.update_details`; [sales_invoice.py L3665–3690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3665-L3690) `update_taxes`

---

<a id="e-acc-gl-423"></a>

### E-ACC-GL-423 · Load a company default template with rows

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.get_default_taxes_and_charges, client:apply_default_taxes, called-by:Opportunity quotation mapping` · applies to sales transactions, purchase transactions · confidence high

Without company return an empty mapping. Accept only the sales or purchase tax template master. If a supplied template already belongs to this company return no update. Otherwise use the company default lookup of [E-ACC-GL-116](/kb/rules/e-acc-gl-1/#e-acc-gl-116) and return its name and tax rows, both null on a miss. Copy rows in order without framework default or child linkage fields. The public wrapper checks select access for a populated result before returning it. Read access satisfies the select check.

**Conditions**

- Client defaulting requires a template field and skips linked returns and existing tax rows without a template. Opportunity conversion uses the internal sales lookup and updates the quotation only for populated tax rows.

**Steps**

1. The browser debounces by 2000 milliseconds. On a successful response it assigns a populated template directly, applies returned rows when truthy, refreshes dynamic labels and recalculates totals.

**Refused when**

- An invalid tax master is refused as a permission error.
- An unavailable or unselectable named result fails the public permission check.

**Evidence** [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`; [accounts_controller.py L3890–3892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3890-L3892) `<module>`; [accounts_controller.py L3895–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3895-L3902) `validate_tax_master`; [accounts_controller.py L3906–3910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3906-L3910) `get_default_taxes_and_charges`; [accounts_controller.py L3913–3930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3913-L3930) `_get_default_taxes_and_charges`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`; [transaction.js L703–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L703-L743) `<module>`; [opportunity.py L623–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L623-L628) `make_quotation.set_missing_values`; [permissions.py L215–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L215-L228) `has_permission`

---

<a id="e-acc-gl-424"></a>

### E-ACC-GL-424 · Apply party defaults during server document preparation

`defaulting` · trigger `called-by:SellingController.set_missing_lead_customer_details and BuyingController.set_missing_values` · applies to selling transactions, buying transactions · confidence high

Resolve a customer directly or from a customer Opportunity or Quotation, or use a populated buying supplier. Both paths send company, type, existing contact and addresses and honor the document’s permission bypass. Apply only non-null defaults to null fields outside the document’s exclusion list. Then refresh changed contact details under [E-ACC-GL-131](/kb/rules/e-acc-gl-2/#e-acc-gl-131).

**Conditions**

- Customer and supplier paths require the respective party. Lead handling uses the separate lead endpoint.

**Steps**

1. Selling passes posting date, customer, shipping and company addresses. Request terms on a company change, including no prior snapshot. Remove sales team when unsupported and discard returned commission rate for an existing sales partner.
2. Buying passes supplier, shipping and dispatch addresses and billing as company address. It omits both dates and requests terms unless default terms are ignored.
3. For a noncustomer Opportunity party or a Lead Quotation, selling requests lead details using transaction date before posting date.

**Evidence** [party.py L139–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L139-L167) `_get_party_details`; [party.py L176–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L176-L190) `_get_party_details`; [selling_controller.py L169–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L169-L216) `SellingController.set_missing_lead_customer_details`; [buying_controller.py L569–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L569-L593) `BuyingController.set_missing_values`; [document.py L2430–2443](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2430-L2443) `Document.update_if_missing`; [document.py L954–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L973) `Document.has_value_changed`

---

<a id="e-acc-gl-425"></a>

### E-ACC-GL-425 · Specialized internal party requests

`integration` · trigger `called-by:Dunning.set_party_details, make_supplier_quotation_from_rfq and Customer Wise Item Price.get_customer_details` · applies to Dunning, Request for Quotation, Customer Wise Item Price · confidence high

Dunning validation passes its customer, company, posting date, customer and company addresses and permission flag while declining terms. It overwrites customer address and display, company address, contact person, display and mobile, then separately renders the company display. Supplier quotation mapping and the customer item price report request details without company or document type.

**Conditions**

- Dunning reaches this after totals validation. Supplier mapping requires a specified supplier. The report requires a customer.

**Steps**

1. Mapping bypasses party permissions and prefers returned currency and buying list, falling back to supplier account currency for the source company and the Buying Settings list.
2. The report retains permission checking, then adds the default company and uses the returned selling list as its price list.

**Refused when**

- Missing customer prevents the report and prompts for a customer.
- Dunning’s separate rendering of a named company address requires Address access.

**Evidence** [party.py L139–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L139-L166) `_get_party_details`; [party.py L207–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L207-L212) `_get_party_details`; [dunning.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L78-L88) `Dunning.validate`; [dunning.py L331–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L331-L354) `Dunning.set_party_details`; [request_for_quotation.py L508–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L508-L519) `make_supplier_quotation_from_rfq`; [customer_wise_item_price.py L15–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L15-L25) `execute`; [customer_wise_item_price.py L55–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L55-L57) `get_data`; [customer_wise_item_price.py L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L102-L108) `get_customer_details`; [address.py L164–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L164-L165) `get_address_display`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`

---

<a id="e-acc-gl-426"></a>

### E-ACC-GL-426 · Company eligibility in payment party lookup

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_party_details` · applies to Payment Entry · confidence high

Verify existence and require party select access for select-only users or read otherwise before checking company restrictions under [E-ACC-GL-117](/kb/rules/e-acc-gl-1/#e-acc-gl-117). Check permission at type level when a Payment Entry field ignoring user permissions links to the party type, otherwise check the party record. Resolve the account only after these checks.

**Conditions**

- A matching ignored direct Link qualifies. An ignored Dynamic Link qualifies if its resolved options contain the type or DocType. Only Customer and Supplier with a company undergo the company restriction check.

**Refused when**

- An unknown party is refused with its type and identifier.
- Insufficient party access denies lookup.
- A restricted party outside the company allowance is refused under [E-ACC-GL-117](/kb/rules/e-acc-gl-1/#e-acc-gl-117).

**Evidence** [party.py L230–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L230-L238) `validate_party_company`; [payment_entry.py L2961–2974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2961-L2974) `get_party_details`; [queries.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L77-L93) `has_ignored_field`; [__init__.py L611–620](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L611-L620) `only_has_select_perm`

---

<a id="e-acc-gl-427"></a>

### E-ACC-GL-427 · Resolve invoice account defaults and mapped accounts

`integration` · trigger `called-by:set_account_and_due_date, invoice set_missing_values and debit or credit validation, make_sales_invoice and get_mapped_purchase_invoice` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

Party details replace the account for a named party under [E-ACC-GL-121](/kb/rules/e-acc-gl-1/#e-acc-gl-121). Invoice defaulting instead calls the public account lookup only for an empty receivable or payable field and then reads the stored account currency. Sales and purchase account validation retry an empty field and invoke the missing-account error if unresolved. Order-to-invoice mapping writes the public result from source party and company even if the target had a value.

**Conditions**

- Sales and POS use Customer and `debit_to`. Purchases use Supplier and `credit_to`.

**Refused when**

- An unresolved Sales Invoice receivable is refused for the customer.
- An unresolved Purchase Invoice payable is refused for the supplier.

**Evidence** [party.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L484-L496) `set_account_and_due_date`; [party.py L503–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L513) `get_party_account`; [sales_invoice.py L928–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L928-L936) `SalesInvoice.set_missing_values`; [sales_invoice.py L1214–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1214-L1219) `SalesInvoice.validate_debit_to_acc`; [purchase_invoice.py L533–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L533-L540) `PurchaseInvoice.set_missing_values`; [purchase_invoice.py L560–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L560-L565) `PurchaseInvoice.validate_credit_to_acc`; [pos_invoice.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L790-L799) `POSInvoice.set_missing_values`; [sales_order.py L1756–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1756-L1777) `make_sales_invoice.set_missing_values`; [purchase_order.py L989–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L989-L998) `get_mapped_purchase_invoice.postprocess`

---

<a id="e-acc-gl-428"></a>

### E-ACC-GL-428 · Refresh invoice accounts after company changes

`defaulting` · trigger `client:transaction company handler and Purchase Invoice company handler` · applies to Sales Invoice, Purchase Invoice · confidence high

The common handler looks up the current party in the new company. On a successful populated response set the sales receivable or purchase payable and run pricing. If the lookup guard fails, proceed directly to pricing. Purchase Invoice also has a company handler that requests the supplier account even without a supplier, allowing the company default. It writes the returned payable whenever the response object exists. The Purchase Invoice company handler also clears the tax withholding rows (`tax_withholding_entries`) on every company change, before it requests the account.

**Conditions**

- Common lookup needs party and company and either no mapping-load flag or a missing account. The separate purchase request needs a company.

**Edge cases**

- Where the purchase flow needs shipping first, run the common account step in the shipping callback. A supplier-delivered item skips that callback path.

**Evidence** [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [party.py L534–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L540) `find_party_account`; [transaction.js L1365–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1365-L1396) `<module>`; [transaction.js L1399–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1399-L1413) `<module>`; [purchase_invoice.js L748–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L748-L766) `<module>`

---

<a id="e-acc-gl-429"></a>

### E-ACC-GL-429 · Use ordinary accounts in journal and bank flows

`integration` · trigger `called-by:get_payment_entry_against_order, get_party_account_and_currency, Payment Order.make_journal_entry, create_payment_entry_bts and payment_entry.get_party_details` · applies to Journal Entry, Payment Order, Bank Transaction, Payment Entry · confidence high

Journal payment against an order uses Customer for Sales Order and Supplier otherwise. The journal account endpoint checks general Account access before returning the public lookup and stored currency. Payment Order journals use the supplier account. Bank reconciliation uses the company of the bank’s ledger account. The payment party endpoint uses the same ordinary lookup after [E-ACC-GL-426](/kb/rules/e-acc-gl-4/#e-acc-gl-426).

**Conditions**

- Journal creation requires a readable order whose billed percentage rounded to two places does not exceed zero. Bank reconciliation requires a writable named transaction and, for a supplied party, a registered type and party access.

**Refused when**

- An unreadable order fails the document permission check.
- A positive rounded billed percentage prevents this journal payment and identifies the order type.
- Missing Account access blocks the journal lookup before resolution.
- An absent or unwritable bank transaction denies creation.
- A supplied bank party with an unregistered type is refused.
- Failure of select-only or ordinary read access to that party denies creation.
- The payment party lookup also requires party permission under [E-ACC-GL-426](/kb/rules/e-acc-gl-4/#e-acc-gl-426).

**Evidence** [party.py L503–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L513) `get_party_account`; [journal_entry.py L1448–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1448-L1467) `get_payment_entry_against_order`; [journal_entry.py L1715–1724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1715-L1724) `get_party_account_and_currency`; [payment_order.py L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L263-L276) `make_journal_entry`; [bank_reconciliation_tool.py L375–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L375-L396) `create_payment_entry_bts`; [__init__.py L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L204-L213) `require_party_permission`; [payment_entry.py L2968–2975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2968-L2975) `get_party_details`

---

<a id="e-acc-gl-430"></a>

### E-ACC-GL-430 · Choose payment and reference accounts

`defaulting` · trigger `called-by:PaymentEntry.set_missing_values, get_reference_details, get_payment_entry via set_party_account and PaymentRequest.create_payment_entry` · applies to Payment Entry, Payment Request · confidence high

For a payment with a party but no party account, fill both the selected payment-side field and the working party account. Reference details resolve the ordinary Customer or Supplier account for Sales Order or Purchase Order. Payment creation resolves the ordinary account for sources other than Sales Invoice and Purchase Invoice, using Customer for sales orders and Dunning and Supplier for purchase orders unless specified. Payment Request creation of a payment uses Customer for references other than sales, POS and purchase invoices, which provide their own accounts.

**Conditions**

- Creating a payment through the public builder requires create access, source access, no settled Dunning successor and an order billed percentage rounded to two places below 100 plus the overbilling allowance when applicable.
- Payment Entry defaulting clears party and references on Internal Transfer. Other payment types require party type and party before contact and account defaulting.

**Settings**

- Accounts Settings `over_billing_allowance` raises the order cutoff by that percentage.

**Refused when**

- Missing Payment Entry creation rights denies the builder.
- The source must be readable to create a payment.
- A settled Dunning blocks payment and identifies the successor.
- An order at or above the billed cutoff is refused for payment.
- Outside Internal Transfer, a missing party type stops defaulting and requests the type.
- Outside Internal Transfer, a missing party stops defaulting and requests the party.

**Edge cases**

- The public builder uses the purchase payable directly. For Sales Invoice use the first unordered submitted discounting match, taking discounted receivables for Disbursed or unpaid receivables for Settled, otherwise falling back to the invoice receivable.

**Evidence** [party.py L503–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L513) `get_party_account`; [payment_entry.py L168–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L168-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L178–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L178-L181) `PaymentEntry.validate`; [payment_entry.py L646–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L646-L657) `PaymentEntry.set_missing_values`; [payment_entry.py L3140–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3140-L3152) `get_reference_details`; [payment_entry.py L3185–3200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3185-L3200) `get_payment_entry`; [payment_entry.py L3559–3564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3559-L3564) `set_party_type`; [payment_entry.py L3567–3574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3567-L3574) `set_party_account`; [payment_request.py L466–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L466-L483) `PaymentRequest.create_payment_entry`; [invoice_discounting.py L357–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L357-L376) `get_party_account_based_on_invoice_discounting`; [accounts_settings.json L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L224-L230) `<module>`; [payment_entry.py L622–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L622-L638) `PaymentEntry.set_missing_values`

---

<a id="e-acc-gl-431"></a>

### E-ACC-GL-431 · Use advance accounts on payments

`defaulting` · trigger `validate:PaymentEntry.set_liability_account and called-by:_get_outstanding_reference_documents` · applies to Payment Entry · confidence high

For eligible drafts request both accounts and use the second result for the payment-side field. Announce the previous and new accounts. In the separate advance outstanding search, request both again and replace the selected advance account with the ordinary one for invoice lookup when they compare equal.

**Conditions**

- Skip liability defaulting after draft or for Internal Transfer. Require Customer or Supplier, separate advance accounting, no opposite account classification and no references except Sales Order or Purchase Order. The outstanding search uses its own separate-account flag.

**Steps**

1. Reset the separate-account flag before testing party and company eligibility. On either miss mark opening No and stop.
2. Enable the flag, but leave the account unchanged and mark opening No for a Payable Customer or Receivable Supplier. For an ineligible reference also turn the flag off.
3. Use paid from on Receive and paid to on Pay.

**Settings**

- Company `book_advance_payments_in_separate_party_account` enables automatic advance selection.

**Refused when**

- Missing second account prevents eligible draft defaulting and requests the company advance received or paid default.
- An inaccessible advance account fails [E-ACC-GL-143](/kb/rules/e-acc-gl-2/#e-acc-gl-143) before selection.

**Evidence** [party.py L515–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L515-L524) `get_party_account`; [payment_entry.py L168–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L168-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L178–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L178-L182) `PaymentEntry.validate`; [payment_entry.py L300–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L300-L364) `PaymentEntry.set_liability_account`; [payment_entry.py L2612–2625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2612-L2625) `_get_outstanding_reference_documents`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`

---

<a id="e-acc-gl-432"></a>

### E-ACC-GL-432 · Populate reconciliation account selectors

`defaulting` · trigger `client:party change in both reconciliation forms` · applies to Payment Reconciliation, Process Payment Reconciliation · confidence high

Clear the receivable or payable selection and request advance inclusion. The interactive form clears child tables, while the process form also clears its default advance field up front. On a successful populated response assign a scalar directly or assign list positions one and two to the ordinary and default advance fields. The form is refreshed when the request returns, whether or not anything was assigned.

**Conditions**

- The account must be empty and party type and party populated for the request. A one-element list has no second value.

**Evidence** [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [payment_reconciliation.js L193–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L193-L221) `<module>`; [process_payment_reconciliation.js L122–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.js#L122-L150) `<module>`

---

<a id="e-acc-gl-433"></a>

### E-ACC-GL-433 · Select ordinary and advance accounts for invoice advances and registers

`integration` · trigger `called-by:AccountsController.get_advance_entries, both register get_payments and get_opening_row, Purchase Register.get_invoices` · applies to Sales Invoice, POS Invoice, Purchase Invoice, Sales Register, Purchase Register · confidence high

For invoice advances validate the existing account’s company, retain that account and add the ordinary result. Pass the optional second account separately for regional payment advances. Sales and POS invoices use Customer, others Supplier. Registers including payments request both accounts for payment and journal selection and for opening totals. The purchase register also filters invoice payables by this result.

**Conditions**

- Payment-inclusive registers require the relevant party. Opening lookup requires report rows and party read permission. A populated invoice account must be a string belonging to the invoice company.

**Refused when**

- An invalid invoice account stops advance lookup with the field, account and company identified.
- Sales Register requests a customer if payments were requested without one.
- Purchase Register requests a supplier if payments were requested without one.
- Missing party read access blocks the opening balance.

**Edge cases**

- Opening totals sum live company-currency debit and credit and their difference before the start date by account set and party name. The aggregate has no additional company, party type or submission predicate.

**Evidence** [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [accounts_controller.py L1965–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L2007) `AccountsController.get_advance_entries`; [accounts_controller.py L2015–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2015-L2034) `AccountsController.validate_party_account_company`; [sales_register.py L34–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L34-L51) `_execute`; [sales_register.py L66–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L71) `_execute`; [sales_register.py L541–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L541-L550) `get_payments`; [purchase_register.py L34–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L34-L51) `_execute`; [purchase_register.py L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L64-L69) `_execute`; [purchase_register.py L494–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L494-L500) `get_invoices`; [purchase_register.py L521–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L521-L531) `get_payments`; [utils.py L499–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L499-L517) `get_opening_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-434"></a>

### E-ACC-GL-434 · Resolve both linked parties

`integration` · trigger `called-by:AccountsController.create_advance_and_reconcile` · applies to linked-party transactions · confidence high

Resolve the linked primary role and party first, then the transaction party in the same company. Use ordinary public results for both. Obtain each account currency, using its company default when the stored currency is blank, before the multicurrency comparison.

**Conditions**

- The caller supplies the primary link and derives the secondary party from the transaction. A missing account gives no currency.

**Evidence** [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [accounts_controller.py L3471–3483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3483) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [account.py L595–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L610) `get_account_currency`

---

<a id="e-acc-gl-435"></a>

### E-ACC-GL-435 · Portal payment account access

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

When building a new request without a reference account currency, use the internal account hierarchy for a portal payment and the permission-checked public account lookup otherwise. Use the resolved account currency or its company currency when blank. Portal payments derive their inputs from the authorized document and cannot reuse staff drafts.

**Conditions**

- Portal mode requires Shopping Cart, a Customer role and no Payment Request creation permission. It requires a submitted Sales Order or Sales Invoice accessible via the portal user’s customer link. Other callers use this lookup only when no draft is reused.

**Refused when**

- An unsupported portal type or nontext reference name denies access.
- A missing reference denies portal access.
- An unsubmitted or inaccessible reference denies portal access.

**Evidence** [party.py L511–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L514) `get_party_account`; [party.py L527–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L527-L528) `find_party_account`; [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`; [payment_request.py L702–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L702-L712) `make_payment_request`; [payment_request.py L812–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L812-L844) `make_payment_request`; [payment_request.py L929–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L929-L943) `get_portal_payment_args`; [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [website_list_for_contact.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L337-L344) `get_customer_filter`; [website_list_for_contact.py L347–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L347-L351) `get_customer_field_name`; [account.py L595–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L610) `get_account_currency`

---

<a id="e-acc-gl-436"></a>

### E-ACC-GL-436 · ISD provisional party account

`defaulting` · trigger `called-by:ISD controller setup_party_fields and _resolve_isd_provisional_account` · applies to ISD transactions · India-specific · confidence high

When accounting against a party, controller setup uses an existing provisional account before the ordinary party lookup. Otherwise it clears populated party fields and leaves the working party account empty. The separate resolver returns the company provisional default for a nonparty transaction.

**Conditions**

- The separate resolver needs a company and, on its party branch, a party type. Without them it returns null.

**Evidence** [party.py L503–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L514) `get_party_account`; [isd_controller.py L66–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L66-L77) `ISDController.setup_party_fields`; [isd.py L305–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L305-L318) `_resolve_isd_provisional_account`

---

<a id="e-acc-gl-437"></a>

### E-ACC-GL-437 · Currency checks using party lookup results

`validation` · trigger `called-by:AccountsController.validate_currency and validate_party_account_currency` · applies to Sales Invoice, Purchase Invoice, sales and buying transactions · confidence high

When the resolved party account has a foreign currency, require the transaction currency to match it. A separate nonopening invoice check reads historical GL currency. Only without a populated history result and with multicurrency invoicing disabled does that check require document currency to match the selected receivable or payable account currency, falling back to that account’s company currency when blank.

**Conditions**

- The first check requires currency, party type and party. The separate check applies only to Sales Invoice or Purchase Invoice without opening Yes.

**Settings**

- Accounts Settings `allow_multi_currency_invoices_against_single_party_account` defaults off and relaxes only the separate check.

**Refused when**

- A foreign party account currency mismatch blocks the transaction and names the required currency.
- A first-invoice mismatch without the setting blocks the invoice and identifies the account and both currencies.

**Evidence** [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [accounts_controller.py L2995–3011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2995-L3011) `AccountsController.validate_currency`; [accounts_controller.py L3017–3042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3017-L3042) `AccountsController.validate_party_account_currency`; [accounts_settings.json L373–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L373-L379) `<module>`; [account.py L595–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L610) `get_account_currency`

---

<a id="e-acc-gl-438"></a>

### E-ACC-GL-438 · Period closing entry points into forward normalization

`automation` · trigger `on_submit:PeriodClosingVoucher, called-by:post_closing_entries and summarize_and_post_ledger_entries` · applies to Period Closing Voucher, Process Period Closing Voucher · confidence high

Mark ledger processing In Progress. The legacy controller posts directly unless the estimated GL Entry count exceeds 100000, when it queues posting with a timeout of 1800 seconds and alerts the user. The other route saves and submits a process document linked to the close. Both posting routines send nonempty batches to shared posting with merging disabled. The closing voucher skips allocation and still normalizes amounts.

**Conditions**

- The process summary locks its process document. Require submission, return unless Running, then require an unprocessed submitted parent.

**Settings**

- Accounts Settings `use_legacy_controller_for_pcv` defaults on.

**Refused when**

- An unsubmitted process record is refused until submission.
- An unsubmitted closing voucher prevents summary posting.
- Completed parent processing, any live GL row for the closing voucher or any linked closing balance prevents repeated processing.

**Edge cases**

- The legacy background wrapper rolls back to its savepoint on failure, logs the error and stores its text and Failed status on the close.

**Evidence** [general_ledger.py L47–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L52) `make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [period_closing_voucher.py L334–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L334-L340) `PeriodClosingVoucher.on_submit`; [period_closing_voucher.py L372–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L372-L386) `PeriodClosingVoucher.make_gl_entries`; [period_closing_voucher.py L388–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L388-L397) `PeriodClosingVoucher.post_closing_entries`; [period_closing_voucher.py L686–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L686-L691) `process_gl_and_closing_entries`; [period_closing_voucher.py L702–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L702-L713) `run_and_record_failure`; [process_period_closing_voucher.py L486–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L486-L499) `summarize_and_post_ledger_entries`; [process_period_closing_voucher.py L57–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L57-L65) `ProcessPeriodClosingVoucher.validate_processing`; [process_period_closing_voucher.py L67–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L67-L79) `ProcessPeriodClosingVoucher.validate_parent_pcv`; [accounts_settings.json L633–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L633-L638) `<module>`

---

<a id="e-acc-gl-439"></a>

### E-ACC-GL-439 · Schedule closing voucher reversal

`automation` · trigger `on_cancel:PeriodClosingVoucher and called-by:process_cancellation` · applies to Period Closing Voucher · confidence high

After the later-close and freeze checks, cancel all linked submitted process documents outside legacy mode. Set ledger processing In Progress and count uncancelled GL rows for the closing voucher type and name. Above 5000 queue cancellation after commit on the long queue and alert the user. Otherwise reverse immediately. Reverse using period end, delete linked Account Closing Balance rows and mark processing Completed.

**Conditions**

- A submitted close in the same company with a strictly later period end blocks cancellation first. Check the period end against the freeze even if no rows exist.

**Settings**

- Accounts Settings `use_legacy_controller_for_pcv` defaults on and skips cancellation of process documents.

**Refused when**

- A later submitted close blocks cancellation and identifies the later voucher and current end date.
- A frozen closing date without authorization blocks cancellation under [E-ACC-GL-085](/kb/rules/e-acc-gl-1/#e-acc-gl-085).

**Edge cases**

- The background job reloads the voucher before running the reversal. On failure in the wrapped method, roll back to its savepoint, log the failure and store the error text and Failed status.

**Evidence** [general_ledger.py L728–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L755) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [period_closing_voucher.py L134–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L134-L142) `PeriodClosingVoucher.block_if_future_closing_voucher_exists`; [period_closing_voucher.py L144–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L144-L149) `PeriodClosingVoucher.get_future_closing_voucher`; [period_closing_voucher.py L59–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L59-L60) `PeriodClosingVoucher.validate_accounts_not_frozen`; [period_closing_voucher.py L342–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L342-L357) `PeriodClosingVoucher.on_cancel`; [period_closing_voucher.py L359–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L359-L362) `PeriodClosingVoucher.cancel_process_pcv_docs`; [period_closing_voucher.py L663–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L663-L677) `PeriodClosingVoucher.cancel_gl_entries`; [period_closing_voucher.py L679–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L679-L683) `PeriodClosingVoucher.get_gle_count_against_current_pcv`; [period_closing_voucher.py L694–699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L694-L699) `process_cancellation`; [period_closing_voucher.py L702–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L702-L713) `run_and_record_failure`; [period_closing_voucher.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L399-L406) `PeriodClosingVoucher.reverse_closing_entries`; [period_closing_voucher.py L716–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L716-L720) `delete_closing_entries`; [accounts_settings.json L633–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L633-L638) `<module>`

---

<a id="e-acc-gl-441"></a>

### E-ACC-GL-441 · Invoice defaults and independent template lookup

`defaulting` · trigger `api:erpnext.accounts.party.get_due_date, api:erpnext.accounts.party.get_payment_terms_template, called-by:set_account_and_due_date, _get_party_details, set_missing_values and Purchase Receipt mapping` · applies to Sales Invoice, POS Invoice, Purchase Invoice, Purchase Receipt · confidence high

Sales and POS invoices fill an empty due date for a named customer using posting date and the invoice template. A Purchase Invoice with no due date passes the supplier, bill date, posting date and template. Invoice party details request the due date without an explicit template even when the separate template output is suppressed. Purchase Receipt mapping first builds the invoice document from the mapped values, then overwrites its payment terms template (`payment_terms_template`) with the lookup result for the supplier, which can be empty, and only then fills missing values.

**Conditions**

- The date endpoint needs a party and either bill or posting date. The separate party details output requires an integer truthy `fetch_payment_terms_template`.
- Only Customer and Supplier participate in automatic template lookup.

**Steps**

1. Prefer an explicit template, otherwise use cached master terms, then terms of its named group, then terms of a supplied company as in [E-ACC-GL-157](/kb/rules/e-acc-gl-2/#e-acc-gl-157).
2. If still empty for Supplier, read the group again and request its terms even without a populated group name.
3. Without a template return the original bill date or else posting date unchanged. With one return the result of [E-ACC-GL-158](/kb/rules/e-acc-gl-2/#e-acc-gl-158) as zero-padded year-month-day text.

**Edge cases**

- A missing party or both dates missing gives a null due date. Other types may use explicit terms. A missing Customer or Supplier record yields no cached object and access to its terms can fail before company fallback.

**Evidence** [party.py L756–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L756-L775) `get_due_date`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`; [sales_invoice.py L935–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L935-L942) `SalesInvoice.set_missing_values`; [pos_invoice.py L798–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L798-L805) `POSInvoice.set_missing_values`; [purchase_invoice.py L539–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L539-L547) `PurchaseInvoice.set_missing_values`; [party.py L484–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L484-L499) `set_account_and_due_date`; [party.py L158–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L158-L162) `_get_party_details`; [party.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L207-L208) `_get_party_details`; [purchase_receipt.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1885-L1889) `make_purchase_invoice.set_missing_values`; [document.py L4203–4210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4210) `get_cached_value`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-442"></a>

### E-ACC-GL-442 · Due date refresh on a posting date change or delivery mapping

`defaulting` · trigger `client:posting_date and called-by:Delivery Note invoice mapping` · applies to Sales Invoice, Purchase Invoice, Delivery Note · confidence high

A populated posting date on a Sales Invoice with customer or Purchase Invoice with supplier requests [E-ACC-GL-156](/kb/rules/e-acc-gl-2/#e-acc-gl-156) with company and bill date, omitting the form template. A truthy response replaces and refreshes the due date, then updates rates and recalculates terms with the saved schedule shift. A falsy response does none of these callback actions. Delivery Note mapping instead copies the linked order template, even if empty, and calls the endpoint with that value and the invoice customer, company and posting date. On any other document, or when the invoice has no party, a populated posting date only updates the rates for the new date; no due date is requested and terms are not recalculated.

**Conditions**

- The mapping branch requires a nonreturn, automatic fetching off, a named first Sales Order shared by every item and either an order template or a Payment Schedule with that parent.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms` defaults off. When enabled the nonreturn mapping sets the payment schedule instead.

**Evidence** [party.py L756–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L756-L775) `get_due_date`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`; [transaction.js L1428–1457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1428-L1457) `<module>`; [delivery_note.py L1647–1673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1647-L1673) `make_sales_invoice`; [accounts_settings.json L217–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L223) `<module>`; [accounts_controller.py L3203–3209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3203-L3209) `AccountsController.get_order_details`; [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-acc-gl-443"></a>

### E-ACC-GL-443 · Recalculate category from the changed address

`defaulting` · trigger `client:customer_address, shipping_address_name, supplier_address and dispatch_address` · applies to all transactions · confidence high

Skip category refresh while applying party details or when the form lacks taxes. Sales forms send customer and shipping addresses. Buying forms send supplier and dispatch addresses, using the supplier address twice on supplier address change if no dispatch field exists. Use Supplier for supplier billing, otherwise the quotation target and party name when present, otherwise Customer. Send the profile only for point of sale. On a successful response set a changed category, or directly request taxes if it stayed equal.

**Conditions**

- The form must have a customer, supplier, lead or party name and either a posting or transaction date.

**Refused when**

- Without a party the form clears and refreshes the triggering field and asks for the party before reselecting the address.
- Without either date it similarly clears the field and asks for the date first.

**Evidence** [party.py L835–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L835-L857) `get_address_tax_category`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`; [buying.js L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L201-L213) `<module>`; [buying.js L357–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L357-L371) `<module>`; [sales_common.js L181–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L181-L199) `<module>`; [party.js L204–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L204-L264) `<module>`; [party.js L449–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L449-L457) `<module>`; [party.js L473–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L473-L477) `<module>`; [transaction.js L2781–2789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2781-L2789) `<module>`

**Tests cited** `PartyTestCase.test_address_without_tax_category_should_fall_back_to_the_party`

---

<a id="e-acc-gl-444"></a>

### E-ACC-GL-444 · Supplier category for Indian subcontracting items

`integration` · trigger `after_mapping:Subcontracting Order from Purchase Order via India Compliance` · applies to Subcontracting Order · India-specific · confidence high

The purchase mapping clears the target tax template and taxes even if GST processing is skipped. For item tax lookup after transaction taxes, take the source order category. If empty, pass the supplier’s stored category and supplier address as billing to [E-ACC-GL-161](/kb/rules/e-acc-gl-2/#e-acc-gl-161) without a shipping address or party identifier. Pass that result and target company to item template lookup for coded items without an existing template.

**Conditions**

- The source is a Purchase Order, GST validation is not bypassed, items exist and the source category is empty for the address call.

**Evidence** [party.py L835–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L835-L857) `get_address_tax_category`; [hooks.py L303–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L303-L307) `<module>`; [subcontracting_transaction.py L27–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L27-L38) `after_mapping_subcontracting_order`; [subcontracting_transaction.py L41–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L41-L66) `update_item_tax_template`

---

<a id="e-acc-gl-445"></a>

### E-ACC-GL-445 · Tax template request from the transaction form

`defaulting` · trigger `client:tax_category or unchanged category after address refresh` · applies to all transactions · confidence high

On a category change outside party refresh, update the item tax map before requesting taxes. An unchanged category from address refresh requests taxes directly. Prefer Lead, then Customer except on Purchase Order, then Supplier, then the quotation target and party name. Send company, posting date or else transaction date, both groups and the category. Send supplier and dispatch addresses for Supplier, otherwise customer and shipping addresses. Only a truthy response replaces `taxes_and_charges`.

**Conditions**

- The tax request skips forms without a taxes field and requires company, a customer, supplier, lead or party name, and a posting or transaction date.

**Refused when**

- Missing company clears and refreshes the triggering field and requests company first.
- Missing party clears and refreshes the triggering field and requests the party first.
- Missing date clears and refreshes the triggering field and requests the date first.

**Evidence** [party.py L872–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L872-L885) `set_taxes`; [party.js L266–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L266-L342) `<module>`; [party.js L473–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L473-L477) `<module>`; [transaction.js L2781–2789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2781-L2789) `<module>`; [party.js L254–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L254-L263) `<module>`

---

<a id="e-acc-gl-446"></a>

### E-ACC-GL-446 · Shipment address authorization and ambiguity

`permission` · trigger `client:Shipment pickup and delivery customer or supplier changes, api:erpnext.stock.doctype.shipment.shipment.get_address_name and called-by:set_address_details` · applies to Shipment, Address · confidence high

Shipment requires select access to the named reference before looking up its shipping address. The lookup bypasses Address list permissions and takes all enabled rows linked by type and name with the shipping flag or Shipping classification. Sort only by flag descending. Return the first name if its flag equals one, otherwise only a sole candidate. No candidate or multiple unflagged candidates give null. Only a truthy result fills the corresponding pickup or delivery address name.

**Conditions**

- Delivery changes clear delivery fields first. Both directions request an address only for a populated selection.
- Party details invoke the same lookup without the Shipment guard when the applicable shipping or dispatch input is absent under [E-ACC-GL-123](/kb/rules/e-acc-gl-1/#e-acc-gl-123).

**Refused when**

- Lack of select permission on the referenced document denies the Shipment lookup.

**Evidence** [party.py L1102–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1102-L1133) `get_party_shipping_address`; [party.py L270–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L270-L287) `set_address_details`; [shipment.py L217–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L217-L220) `get_address_name`; [shipment.js L338–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L338-L382) `<module>`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`

---

<a id="e-acc-gl-447"></a>

### E-ACC-GL-447 · Overview access and advance fallback

`permission` · trigger `called-by:reported_advances in get_customer_receivables and advances in get_supplier_payables` · applies to Customer, Supplier · confidence high

Require party read and respect any company allowlist. Without invoice and GL read plus the appropriate report permission the overview returns null. Customer uses the first matching Accounts Receivable Summary row’s advance when available. Otherwise both the customer fallback and supplier calculation require Payment Ledger Entry read with no row restrictions. Failing that check leaves the advance null. On success the callers use today, company and party, converting an absent total to zero.

**Conditions**

- Customer requires Sales Invoice and Accounts Receivable Summary access. Supplier requires Purchase Invoice and Accounts Payable access.
- The customer fallback requires no matching summary row, even if an existing row has an empty advance.

**Refused when**

- A customer the user cannot read causes a permission refusal.
- An excluded customer company causes a permission refusal naming the company.
- An unreadable supplier is refused.
- An excluded supplier company is refused with the company identified.

**Evidence** [party.py L1136–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1136-L1149) `get_partywise_advanced_payment_amount`; [customer_overview.py L53–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L53-L75) `get_customer_receivables`; [customer_overview.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L79-L85) `check_access`; [customer_overview.py L88–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L88-L89) `accounts_access`; [customer_overview.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L92-L93) `receivables_access`; [customer_overview.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L96-L100) `_unrestricted_read`; [customer_overview.py L252–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L252-L275) `reported_advances`; [supplier_overview.py L59–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L59-L82) `get_supplier_payables`; [supplier_overview.py L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L85-L91) `check_access`; [supplier_overview.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L94-L97) `accounts_access`; [supplier_overview.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L100-L101) `payables_access`; [supplier_overview.py L517–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L517-L524) `advances`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-acc-gl-448"></a>

### E-ACC-GL-448 · Default contact use across transactions

`defaulting` · trigger `called-by:set_contact_details, PaymentEntry.set_missing_values, TransactionBase.set_party_address_and_contact, RequestforQuotation.set_contact_and_email_id and E-ACC-GL-449` · applies to Contact, Payment Entry, Request for Quotation, all transactions · confidence high

Where a contact is needed, query linked contacts for the party type and name without list permissions, requiring primary or billing status. Take at most one name by descending primary then billing flag with no further tie breaker, or null. Party details prefer an explicit contact. A party change in transaction defaults fills an unsent contact. Payment Entry clears the contact for Employee and otherwise defaults a missing one before completing details.

**Conditions**

- Payment Entry requires a party. The transaction default requires a populated changed party. Request for Quotation checks each supplier after clearing stale details.

**Edge cases**

- Changing supplier with a retained unchanged contact clears both contact and email. Otherwise an unchanged email is cleared on supplier change. A remaining email skips lookup. Without email, default a missing contact then read its email.

**Evidence** [party.py L1196–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1196-L1221) `get_default_contact`; [party.py L394–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L394-L396) `set_contact_details`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [payment_entry.py L646–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L646-L652) `PaymentEntry.set_missing_values`; [transaction_base.py L327–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L327-L338) `TransactionBase.set_party_address_and_contact`; [request_for_quotation.py L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L95-L95) `RequestforQuotation.validate`; [request_for_quotation.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L184-L192) `RequestforQuotation.set_contact_and_email_id`; [request_for_quotation.py L194–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L194-L202) `RequestforQuotation.clear_previous_supplier_contact`

---

<a id="e-acc-gl-449"></a>

### E-ACC-GL-449 · Indian purchase reconciliation recipient

`integration` · trigger `client:get_recipients and api:india_compliance.gst_india.utils.get_party_contact_details` · applies to Purchase Reconciliation Tool, Contact · India-specific · confidence high

The Indian purchase reconciliation client skips a missing supplier and otherwise requests its contact email. The service defaults the party type to Supplier and checks type read permission. For a named party use the contact selected in [E-ACC-GL-448](/kb/rules/e-acc-gl-4/#e-acc-gl-448). A selected contact must pass its own read check before returning name, display name, email, mobile, phone, designation and department. Without a contact the endpoint returns nothing and the client falls back to an empty recipient list, as it does for a missing email.

**Conditions**

- The server checks party type access even before testing the party name. Contact details require a truthy selected name.

**Refused when**

- No read access to the party type denies lookup.
- No read access to the chosen Contact denies its details.

**Evidence** [party.py L1206–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1206-L1221) `get_default_contact`; [__init__.py L371–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L371-L376) `get_party_contact_details`; [__init__.py L19–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L19-L19) `<module>`; [purchase_reconciliation_tool.js L1209–1220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1209-L1220) `<module>`; [contact.py L394–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L394-L406) `get_contact_details`

---

<a id="e-acc-gl-450"></a>

### E-ACC-GL-450 · Address display templates and permission exceptions

`permission` · trigger `called-by:set_address_details, TransactionBase.set_party_address_and_contact and SellingController.set_customer_address` · applies to Address, all transactions · confidence high

For a nonempty address, use the cached named Address with a read check by default, or the supplied mapping directly. Use the country’s Address Template, falling back to the default, and render against the address with restricted globals. Empty input returns no display. The selling controller explicitly skips permission checks when rendering populated customer, shipping, company and dispatch fields. Transaction defaults render changed party or address data only for an unsent display and honor the document permission bypass.

**Conditions**

- Party details normally honor the internal bypass. Purchase billing reuses an existing company display first. Otherwise a truthy company with a Dynamic Link from this Address to that Company also bypasses Address read for this display.

**Refused when**

- A named address without read authority fails when checks are enabled.
- Missing both country and default templates stops rendering and asks for a default template.
- A template syntax error stops rendering and identifies the offending template.

**Porting notes**

- The company test returns false without a company and otherwise a matching link name or null. The compatibility wrapper falls back to the older address display function on import failure and dispatches through framework argument matching.

**Evidence** [party.py L32–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L32-L36) `<module>`; [party.py L1239–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1239-L1241) `render_address`; [party.py L1244–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1244-L1249) `is_company_address`; [party.py L265–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L265-L267) `set_address_details`; [party.py L285–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L285-L287) `set_address_details`; [party.py L303–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L303-L326) `set_address_details`; [selling_controller.py L1031–1043](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1031-L1043) `SellingController.set_customer_address`; [transaction_base.py L339–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L339-L346) `TransactionBase.set_party_address_and_contact`; [__init__.py L1164–1171](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1164-L1171) `call`; [address.py L168–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L183) `render_address`; [address.py L269–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L269-L277) `get_address_templates`; [address.py L280–290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L280-L290) `get_default_address_template`; [database.py L1320–1322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1320-L1322) `Database.exists`; [database.py L1353–1353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1353-L1353) `Database.exists`

**Tests cited** `PartyTestCase.test_billing_address_outside_the_company_needs_address_read`

---

<a id="e-acc-gl-451"></a>

### E-ACC-GL-451 · Fiscal year selection at sign-in and in the browser

`defaulting` · trigger `boot_session, client:erpnext.utils.get_fiscal_year for report and account defaults, banking useFiscalYear` · applies to Fiscal Year · confidence high

Non-guest startup looks up today for the user’s default company with misses suppressed and stores the first positional record only on success. The desk helper exits before setup completes, defaults a missing date to today and uses the boot record for inclusive matches. On a miss only a date other than today triggers a synchronous request without company, passing the error switch. Return the name or, when dates are requested, the whole record. No usable result leaves empty text.

**Conditions**

- Desk dates default off and missing-year errors default on. Banking asks for today with the current company, mapping output, zero verbosity and suppressed errors.

**Edge cases**

- Banking uses a company-specific key or null without a company. It maps a positional response to named fields, preserves a mapping and treats a false response as absent. Focus, staleness and reconnect do not trigger revalidation.

**Evidence** [utils.py L65–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L65-L96) `get_fiscal_year`; [utils.py L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L130) `get_fiscal_years`; [boot.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L29-L33) `boot_session`; [boot.py L77–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L77-L81) `boot_session`; [hooks.py L115–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L115-L115) `<module>`; [utils.js L546–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L546-L581) `<module>`; [useFiscalYear.ts L20–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/hooks/useFiscalYear.ts#L20-L55) `<module>`

**Tests cited** `TestFiscalYear.test_replacing_fiscal_year_invalidates_cached_bootinfo`

---

<a id="e-acc-gl-452"></a>

### E-ACC-GL-452 · Company-dependent fiscal filter wiring

`integration` · trigger `client:filters_config via startup.get_filters_config, api:erpnext.accounts.utils.get_fiscal_year_filter_field` · applies to Fiscal Year · confidence high

Register the fiscal year choice for Date, Datetime and DateRange filters with a company dependency. The endpoint requests unrestricted mappings for the optional company and retains the full order of [E-ACC-GL-178](/kb/rules/e-acc-gl-2/#e-acc-gl-178), including future years. Each option uses the year name for both display and selection and supplies the two boundaries as year-month-day text for the Between operation in [E-ACC-GL-177](/kb/rules/e-acc-gl-2/#e-acc-gl-177).

**Conditions**

- No company selects across all enabled years. No matches still produce a Select control with query values enabled and an empty option list.

**Evidence** [utils.py L173–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L173-L188) `get_fiscal_year_filter_field`; [utils.py L115–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L119) `get_fiscal_years`; [filters.py L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/filters.py#L1-L11) `get_filters_config`; [hooks.py L118–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L118-L118) `<module>`

---

<a id="e-acc-gl-453"></a>

### E-ACC-GL-453 · GL permission predicates for aliased queries

`permission` · trigger `called-by:get_gl_entry_match_conditions from get_balance_on, report:Account Balance` · applies to GL Entry · confidence high

With neither read nor select role rights, restrict GL rows to shared names. Otherwise apply an owner constraint when required or the applicable user restrictions, combine these with query permission conditions, then allow shared names as an alternative. No restrictions yield an empty condition list. For a rendered condition, double percent signs for parameter binding, replace both backtick-quoted and double-quoted GL table prefixes with the `gle` alias, and return the parenthesized expression as a single list element.

**Conditions**

- The caller opts into row permissions. The match expression is built before checking whether an aggregate has any selector.

**Refused when**

- Without role access or shared rows, the permission engine refuses GL access.

**Evidence** [utils.py L322–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L322-L325) `get_balance_on`; [utils.py L346–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L346-L355) `get_gl_entry_match_conditions`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`; [query.py L1845–1849](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1845-L1849) `Engine.build_match_conditions`; [query.py L1718–1754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1754) `Engine.get_permission_conditions`; [query.py L1766–1781](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1766-L1781) `Engine.get_permission_query_conditions`; [account_balance.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L79-L81) `get_data`

**Tests cited** `TestAccountBalance.test_gl_entry_match_conditions_use_alias_on_postgres`, `TestAccountBalance.test_account_restrictions_are_applied`

---

<a id="e-acc-gl-454"></a>

### E-ACC-GL-454 · Fiscal boundaries for digest amounts and counts

`calculation` · trigger `called-by:get_count_for_period, get_incomes_expenses_for_period, EmailDigest.get_year_to_date_balance and get_type_balance` · applies to Email Digest · confidence high

The digest first requests the period end year without a company and suppresses a miss. If enabled years exist and the date predates every start, period income and counts return zero and year-to-date accumulation is skipped. Other misses retry with errors enabled. For a covered end, use the same period arithmetic on cumulative balances and counts. Type summaries instead take current counts and both current and prior balances in company currency.

**Conditions**

- For period arithmetic the end must resolve to a fiscal year. For year-to-date amounts the caller supplies its start explicitly.

**Refused when**

- A gap, future miss or empty enabled-year set fails on the second lookup and reports absent fiscal coverage.

**Formula**

Let E be the end result, B the result one day before the start, and C the result one day before the end year began. Return E if the start equals that year’s start, E − B if later, or E + C − B if earlier.

**Evidence** [utils.py L358–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L358-L376) `get_count_on`; [utils.py L226–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L226-L248) `get_balance_on`; [email_digest.py L1068–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1068-L1088) `get_incomes_expenses_for_period`; [email_digest.py L1091–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1091-L1108) `get_count_for_period`; [email_digest.py L1111–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1111-L1119) `get_digest_fiscal_year`; [email_digest.py L493–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L493-L502) `EmailDigest.get_year_to_date_balance`; [email_digest.py L734–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L734-L739) `EmailDigest.get_type_balance`

**Tests cited** `TestEmailDigest.test_dates_before_first_fiscal_year_have_zero_income_and_count`, `TestEmailDigest.test_missing_future_fiscal_year_still_raises`

---

<a id="e-acc-gl-455"></a>

### E-ACC-GL-455 · Apply the HRMS payment reference override

`defaulting` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

With the HRMS Payment Entry override, refresh only allocated rows for the requested pair. Check reference read access and fetch employee details for Expense Claim, Employee Advance, Gratuity or Leave Encashment. All other lookups use the ordinary detail reader without the party account filter. Apply the matching journal rate substitution before field selection. A truthy exchange difference protects all fields even in drafts and during submission. Otherwise update the rate and falsy fields individually, writing directly during submit or cancel without checking whether the payment is new and using memory otherwise.

**Conditions**

- HRMS supplies the controller, refresh is enabled, the reference matches and its allocation is truthy. Reconciliation does not force replacement.

**Refused when**

- A user without read access to the target cannot retrieve its reference details.

**Evidence** [utils.py L797–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L797-L810) `update_reference_in_payment_entry`; [hooks.py L167–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L167-L170) `<module>`; [employee_payment_entry.py L32–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L32-L73) `EmployeePaymentEntry.set_missing_ref_details`; [employee_payment_entry.py L249–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L249-L262) `get_payment_reference_details`

---

<a id="e-acc-gl-456"></a>

### E-ACC-GL-456 · Calculate employee reference amounts for reconciliation

`calculation` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry, Expense Claim, Employee Advance, Gratuity, Leave Encashment · confidence high

Return the due date and numeric total, outstanding and exchange rate. An Expense Claim uses sanctioned amount plus taxes and charges, less reimbursements and advances for outstanding at claim grand total precision. Gratuity and Leave Encashment use their amount and encashment amount respectively, less paid amount for outstanding. Employee Advance uses the advance and its unpaid remainder, multiplying both by the rate when party currency differs from advance currency. Force unit rate when advance, party and company currencies coincide.

**Conditions**

- The HRMS refresh in [E-ACC-GL-455](/kb/rules/e-acc-gl-4/#e-acc-gl-455) selected an employee document with read access.

**Steps**

1. Prefer the document company currency over a company lookup. Start with the stored employee advance rate for that type.
2. If total is falsy, substitute base grand total and unit rate for company-currency accounts or grand total otherwise.
3. Resolve a missing or zero rate from the document conversion rate or the party-to-company rate at posting. Advance total conversion precedes this fallback and remainder conversion follows it.

**Refused when**

- An employee reference that the user cannot read is refused.

**Formula**

Employee advance outstanding = (advance − paid) × applicable conversion factor.

**Evidence** [utils.py L797–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L797-L810) `update_reference_in_payment_entry`; [employee_payment_entry.py L266–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L266-L303) `get_reference_details_for_employee`; [employee_payment_entry.py L306–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L306-L337) `get_total_amount_and_exchange_rate`; [expense_claim.py L667–690](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L667-L690) `get_outstanding_amount_for_claim`

---

<a id="e-acc-gl-457"></a>

### E-ACC-GL-457 · Validate the source and restore current allocation details

`validation` · trigger `validate and before_submit` · applies to Unreconcile Payment · confidence high

Accept only Payment Entry and Journal Entry sources. Unless permissions are bypassed, require write access to the source and user permission on each target. Before submission, index current linked allocations by reference type and name, keeping the last for repeated pairs. Replace each selected row’s account, party type, party, allocated amount and account currency from this index before unlinking.

**Conditions**

- Every selected reference must still be linked. Permission bypass does not bypass the allocation check.

**Refused when**

- An unsupported source is refused with the permitted document types.
- Missing source write or target user permission prevents reconciliation removal unless permissions are ignored.
- A missing pair stops submission and identifies the row, reference and source without a current allocation.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`; [unreconcile_payment.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L45-L50) `UnreconcilePayment.validate`; [unreconcile_payment.py L52–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L52-L59) `UnreconcilePayment.validate_voucher_permissions`; [unreconcile_payment.py L61–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L61-L62) `UnreconcilePayment.before_submit`; [unreconcile_payment.py L64–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L64-L81) `UnreconcilePayment.set_allocations_from_ledger`; [unreconcile_payment.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L102) `UnreconcilePayment.on_submit`

**Tests cited** `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`

---

<a id="e-acc-gl-458"></a>

### E-ACC-GL-458 · Identify an older return exchange journal before unlinking

`validation` · trigger `on_submit of Unreconcile Payment` · applies to Unreconcile Payment, Journal Entry · confidence high

Before processing allocations, inspect submitted system-generated two-line credit or debit note journals. Require journal write permission. Continue only if exactly one row names a sales or purchase return included in the selected allocations. Search its submitted exchange links under [E-ACC-GL-205](/kb/rules/e-acc-gl-2/#e-acc-gl-205). If any candidate directly references the source journal, abandon legacy matching entirely. Otherwise keep only two-line candidates in the same company with exactly one row on the return account.

**Conditions**

- The source is a Journal Entry satisfying the note, status and generation tests. Missing qualifying returns or candidates skip this special cancellation.

**Steps**

1. Match the party row to the return type, name, party type and party.
2. Require the other row to reference the same invoice type and, if the source’s other row has a reference name, that same name.
3. Apply [E-ACC-GL-459](/kb/rules/e-acc-gl-4/#e-acc-gl-459) before cancelling a candidate.

**Refused when**

- A qualifying source journal without write permission blocks legacy return handling.

**Evidence** [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [unreconcile_payment.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L102) `UnreconcilePayment.on_submit`; [unreconcile_payment.py L116–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L116-L154) `UnreconcilePayment.cancel_legacy_return_exchange_journal`; [unreconcile_payment.py L175–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L175-L209) `UnreconcilePayment.get_legacy_return_exchange_journals`

**Tests cited** `TestAccountsController.test_31_unreconcile_return_exchange_journal`

---

<a id="e-acc-gl-459"></a>

### E-ACC-GL-459 · Reject ambiguous or inconsistent return exchange matches

`validation` · trigger `on_submit of Unreconcile Payment` · applies to Unreconcile Payment, Journal Entry · confidence high

Find submitted journal children referencing the return and, if the other invoice is named, restrict their parents to those also having a submitted child for its type and name. Keep submitted generated parents of the same company and note subtype. Require exactly the source journal and a single legacy exchange candidate. Cancel that candidate only if created no earlier than the source and the net debit on the return account agrees with the computed exchange difference at candidate total debit precision.

**Conditions**

- Legacy matching under [E-ACC-GL-458](/kb/rules/e-acc-gl-4/#e-acc-gl-458) produced at least one candidate.

**Refused when**

- Multiple candidates or a nonunique or wrong source match stop unlinking and direct the user to review and cancel the paired journals.
- An earlier candidate or nonzero rounded discrepancy stops cancellation and identifies the mismatched journals.

**Formula**

For account-currency debit less credit on the return row, subtract its rounded product with the row rate from its rounded product with the return conversion rate. Round the net account debit less this difference once more at the same precision.

**Evidence** [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [unreconcile_payment.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L102) `UnreconcilePayment.on_submit`; [unreconcile_payment.py L116–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L116-L154) `UnreconcilePayment.cancel_legacy_return_exchange_journal`; [unreconcile_payment.py L175–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L175-L209) `UnreconcilePayment.get_legacy_return_exchange_journals`; [unreconcile_payment.py L211–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L211-L253) `UnreconcilePayment.validate_legacy_return_exchange_journal`; [unreconcile_payment.py L155–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L155-L173) `UnreconcilePayment.cancel_legacy_return_exchange_journal`

**Tests cited** `TestAccountsController.test_31_unreconcile_return_exchange_journal`

---

<a id="e-acc-gl-460"></a>

### E-ACC-GL-460 · Unlink an employee advance on cancellation

`automation` · trigger `on_cancel` · applies to Employee Advance · confidence high

If enabled in HR Settings, remove Payment Entry references to the cancelled Employee Advance, then repair general, payment and advance ledger links using the same document identity. No payment number limits either operation. This path skips the journal child and invoice advance cleanup of [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209). With the option disabled neither operation runs.

**Conditions**

- The employee advance is being cancelled and HR Settings enables payment unlinking.

**Settings**

- HR Settings `unlink_payment_on_cancellation_of_employee_advance` defaults off.

**Evidence** [employee_advance.py L64–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L64-L67) `EmployeeAdvance.on_cancel`; [employee_advance.py L258–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L258-L266) `EmployeeAdvance.check_linked_payment_entry`; [hr_settings.json L306–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L306-L311) `<module>`; [utils.py L1109–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1132) `remove_ref_doc_link_from_pe`; [utils.py L989–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1005) `update_accounting_ledgers_after_reference_removal`

---

<a id="e-acc-gl-461"></a>

### E-ACC-GL-461 · Regenerate only the advance ledger for a retained payment

`posting` · trigger `called-by:remove_ref_doc_link_from_pe during E-ACC-GL-209 or E-ACC-GL-460` · applies to Payment Entry · confidence high

After successful cleanup, physically delete all advance ledger rows sourced from the payment type and number, including delinked rows. Build the payment map from the remaining references using party, bank, deduction, tax, regional and any nonzero rounding lines. Project it through [E-ACC-GL-260](/kb/rules/e-acc-gl-3/#e-acc-gl-260) through [E-ACC-GL-263](/kb/rules/e-acc-gl-3/#e-acc-gl-263) and submit only advance rows with permissions bypassed. An empty projection leaves the prior advance rows deleted. This step does not resubmit ordinary payment or GL rows.

**Conditions**

- The linked payment is submitted and separate advance booking is off.

**Steps**

1. For a missing party account field on a receipt or payment initialize the party side before rebuilding. A missing party account yields no party rows.
2. On remaining advance references use the payment itself as opposing voucher and the referenced document as advance. Other references point at the referenced voucher and carry any stored advance identity.
3. Credit a receipt and debit other payments. Invert that selection for negative invoice allocations on a Receivable payment out or Payable receipt. Only projected advance rows survive the submission filter.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable debit increases the signed advance amount. | Payable credit increases the signed advance amount. | Net account-currency amount for each eligible line naming an advance. | Replace the payment’s entire advance ledger after unlinking. |

**Evidence** [utils.py L1257–1258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1258) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [payment_entry.py L1506–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1525) `PaymentEntry.build_gl_map`; [utils.py L2163–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2258) `get_payment_ledger_entries`; [payment_entry.py L1546–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1636) `PaymentEntry.add_party_gl_entries`

**Tests cited** `TestUnreconcilePayment.test_08_adv_from_so_to_invoice_without_advance_account`

---

<a id="e-acc-gl-462"></a>

### E-ACC-GL-462 · Separate internal company defaults from the public permission check

`permission` · trigger `called-by:AccountsController.get_company_default and stock_reconciliation.get_difference_account` · applies to Company, Stock Reconciliation, Accounts Controller transactions · confidence high

The internal reader uses the same cache and falsy-value validation as [E-ACC-GL-222](/kb/rules/e-acc-gl-2/#e-acc-gl-222) without invoking its Company read check. Accounts Controller supplies its own company and forwards the validation bypass. Stock Reconciliation requires reconciliation read access, company selection and membership in any applicable Company user permission list. For Stock Reconciliation or Adjustment Entry purposes it requires `stock_adjustment_account`. Other purposes look up one nongroup Temporary account for the company instead.

**Conditions**

- The controller defaults to validating the field. The stock endpoint applies its permissions before branching.

**Refused when**

- A required falsy value prompts for the labeled default in the company.
- Missing Stock Reconciliation read permission denies the account request.
- A company the user cannot select or outside the allowed company list is refused.

**Evidence** [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`; [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [stock_reconciliation.py L2017–2020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2017-L2020) `_reconciliation_allowed_docs`; [stock_reconciliation.py L2023–2026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2023-L2026) `_require_reconciliation_permission`; [stock_reconciliation.py L2029–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L2029-L2042) `get_difference_account`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`

**Tests cited** `TestStockReconciliation.test_difference_account_needs_company_and_reconciliation_access`, `TestStockReconciliation.test_difference_account_applies_company_permission_for_stock_reconciliation`

---

<a id="e-acc-gl-463"></a>

### E-ACC-GL-463 · Select invoice candidates from Payment Entry

`permission` · trigger `client via get_outstanding_reference_documents and called-by:PaymentEntry.validate_allocated_amount_with_latest_data` · applies to Payment Entry · confidence high

The public method decodes string arguments as JSON, checks payment creation and any supplied company access, and filters results to readable voucher pairs by type using uncapped permission-aware lists. Internal allocation validation with references calls the inner lookup directly for the distinct voucher pairs, requesting invoices and orders. The inner lookup skips Member, checks party read access when both fields are present and returns an empty list for a supplier blocked for Payments or All through a missing or future release date. If neither collection was requested it enables invoices.

**Conditions**

- Invoice lookup requires the invoice flag after defaulting. Party read is checked at type level if the Payment Entry link ignores user permissions.
- Internal validation reaches the latest allocation lookup only for Customer or Supplier payments outside Internal Transfer and with references, after the request allocation check.

**Steps**

1. Use the party account alone, replacing a separate advance account with the first regular account when it matches the second returned account.
2. A complete voucher type and number overrides a supplied voucher list. Pass the optional company, cost center, populated active dimensions, inclusive posting and due bounds and amount bounds.
3. Split returned invoices by payment terms before the public readability filter.

**Refused when**

- The public request fails without Payment Entry create access.
- An inaccessible supplied company blocks the public request.
- Missing required party read permission blocks lookup.

**Evidence** [payment_entry.py L2542–2637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2542-L2637) `_get_outstanding_reference_documents`; [utils.py L1378–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1378-L1423) `get_outstanding_invoices`; [payment_entry.py L2510–2520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2510-L2520) `get_outstanding_reference_documents`; [payment_entry.py L2523–2539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2523-L2539) `filter_readable_vouchers`; [payment_entry.py L495–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L515) `PaymentEntry.validate_allocated_amount_with_latest_data`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`

**Tests cited** `TestPaymentEntry.test_outstanding_documents_filtered_by_voucher`, `TestPaymentEntry.test_outstanding_invoices_listed_after_supplier_release_date`

---

<a id="e-acc-gl-464"></a>

### E-ACC-GL-464 · Apply reconciliation filters before filling the invoice table

`report` · trigger `called-by:PaymentReconciliation.get_invoice_entries in manual or background reconciliation` · applies to Payment Reconciliation · confidence high

Start with the receivable or payable account and append a populated default advance account. Reset previous conditions and filter by company, optional cost center, inclusive invoice posting bounds and dimensions present on the payment ledger. Pass truthy invoice amount bounds, invoice name and selected vouchers. With explicit vouchers omit the invoice limit. Otherwise pass the limit to the ledger and slice again after removing Customer or Supplier return numbers. Sort those results by posting date using today for missing dates and replace invoice rows with type, number, posting date, numeric invoice and outstanding amounts and currency.

**Conditions**

- Apply permission restrictions for each available dimension with allowed values. Return exclusion uses voucher number alone and applies only to Customer and Supplier.
- Retrieval requires company, party type, party and receivable or payable account. The public fetch converts truthy payment and invoice limits to integers before fetching payments and then invoices. Zero means no limit.

**Settings**

- System Settings `apply_strict_user_permissions` defaults off. For an unselected restricted dimension, permit allowed values plus null and blank unless strict mode permits only allowed values.

**Refused when**

- A selected dimension outside a nonempty permitted list stops retrieval and identifies the forbidden type and value.
- A negative converted limit is refused and the user is asked for a nonnegative value.
- An unconvertible limit is refused and the user is asked for an integer for the affected limit.
- Missing company, party type, party or account stops retrieval with a prompt for the first missing field.

**Evidence** [utils.py L1378–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1378-L1423) `get_outstanding_invoices`; [payment_reconciliation.py L384–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L384-L424) `PaymentReconciliation.get_invoice_entries`; [payment_reconciliation.py L426–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L426-L437) `PaymentReconciliation.add_invoice_entries`; [payment_reconciliation.py L808–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L808-L831) `PaymentReconciliation.build_qb_filter_conditions`; [payment_reconciliation.py L794–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L794-L806) `PaymentReconciliation.build_dimensions_filter_conditions`; [payment_reconciliation.py L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L174-L175) `PaymentReconciliation.get_permitted_dimension_values`; [payment_reconciliation.py L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L177-L182) `PaymentReconciliation.validate_permitted_dimension_value`; [payment_reconciliation.py L184–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L184-L188) `PaymentReconciliation.get_user_permission_dimension_condition`; [system_settings.json L263–266](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L263-L266) `<module>`; [payment_reconciliation.py L135–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L135-L139) `PaymentReconciliation.get_unreconciled_entries`; [payment_reconciliation.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L141-L150) `PaymentReconciliation.validate_limits`; [payment_reconciliation.py L152–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L155) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L656-L659) `PaymentReconciliation.check_mandatory_to_fetch`; [process_payment_reconciliation.py L410–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L410-L425) `reconcile`

**Tests cited** `TestUtils.test_update_reference_in_payment_entry`

---

<a id="e-acc-gl-465"></a>

### E-ACC-GL-465 · Keep company and tree lists unpaged

`permission` · trigger `api:erpnext.accounts.utils.get_companies and api:erpnext.accounts.utils.get_children` · applies to Company, Account, Cost Center · confidence high

The Company endpoint in [E-ACC-GL-230](/kb/rules/e-acc-gl-2/#e-acc-gl-230) requests names in ascending order with no company or status filter. Like the child query in [E-ACC-GL-231](/kb/rules/e-acc-gl-2/#e-acc-gl-231) it supplies no page length or limit. The list engine keeps permission checks on, converts the absent limit to zero and adds no row cap. A caller can therefore receive the full visible list in one response.

**Conditions**

- These endpoints use ordinary permission-aware list queries.

**Evidence** [utils.py L1472–1475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1472-L1475) `get_companies`; [utils.py L1486–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1486-L1517) `get_children`; [__init__.py L1383–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1383-L1404) `get_list`; [qb_query.py L26–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L46) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`; [query.py L338–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L338-L342) `Engine.get_query`; [data.py L1166–1191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1191) `cint`

---

<a id="e-acc-gl-467"></a>

### E-ACC-GL-467 · Load and display chart balances in the Account tree

`report` · trigger `client on_node_render` · applies to Account, GL Entry · confidence high

Require GL Entry read access before displaying balances. On a cache miss and with display enabled, request the whole company chart with default finance book balances included. Cache a nonempty response and reuse it on later renders. Skip absent and root nodes. For defined company balances replace the previous display with absolute formatted values, showing a different account currency first and company currency last.

**Conditions**

- The user can read GL Entry. Only uncached requests check the display setting. Empty replies do not populate the cache.

**Settings**

- Accounts Settings `show_balance_in_coa` defaults on.

**Edge cases**

- The debit label requires a positive account balance or, when that amount is falsy, a positive company balance. Zero on both sides displays as credit.

**Evidence** [utils.py L1556–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1556-L1564) `get_account_balances_coa`; [account_tree.js L92–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L92-L141) `<module>`; [accounts_settings.json L385–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L385-L389) `<module>`

---

<a id="e-acc-gl-468"></a>

### E-ACC-GL-468 · Submit a cost center rename from the form

`state` · trigger `client refresh and update_cost_center_number` · applies to Cost Center · confidence high

On saved documents offer a dialog prefilled with the current required title and optional number, with merge off. If both values match exactly, close without a request even if merge changed. Otherwise freeze the interface and send the document name, title, stringified number, company and merge choice to [E-ACC-GL-238](/kb/rules/e-acc-gl-2/#e-acc-gl-238). Unfreeze in the callback. On success navigate to the returned new name or update both local fields from the dialog if no name came back, then close.

**Conditions**

- The document already exists. Only changed values issue a request and only a response without an exception triggers navigation or field changes.

**Evidence** [utils.py L1690–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1690-L1700) `update_cost_center`; [cost_center.js L17–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.js#L17-L23) `<module>`; [cost_center.js L50–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.js#L50-L109) `<module>`

---

<a id="e-acc-gl-469"></a>

### E-ACC-GL-469 · Handle setup chart preview selection and missing definitions

`integration` · trigger `client setup wizard and api:erpnext.accounts.utils.get_coa` · applies to Account · confidence high

The setup wizard starts at the translated all-accounts root with the selected template and uses a clicked node’s display value as parent. Expansion can reuse the last chart on request flags. The server filters the entire flattened template by exact parent display value as in [E-ACC-GL-244](/kb/rules/e-acc-gl-3/#e-acc-gl-244), so identical parent labels can combine branches. A valid chart with no matching children returns an empty list. A missing or empty definition instead returns no iterable from the builder and fails during filtering.

**Conditions**

- A falsy chart argument reuses the flag. The translated root is converted to a null parent. The caller supplies neither imported chart data nor an existing company.

**Refused when**

- An unresolved or empty template causes iteration to fail. This path supplies no custom recovery message.

**Evidence** [utils.py L1769–1785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1769-L1785) `get_coa`; [chart_of_accounts.py L251–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L251-L282) `build_tree_from_json`; [chart_of_accounts.py L109–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L109-L134) `get_chart`; [setup_wizard.js L277–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/setup_wizard.js#L277-L326) `<module>`

---

<a id="e-acc-gl-470"></a>

### E-ACC-GL-470 · Bound the dependent stock voucher scan

`automation` · trigger `called-by:get_reposted_vouchers during Repost Item Valuation` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

For a transaction combine the document’s items and warehouses with its stock ledger pairs grouped by item and warehouse in creation order, including cancelled rows in this seed query. The stock controller gathers ordinary and packed items, adding source and target warehouses for Stock Entry. For item-based reposts use the saved item list only when it contains multiple entries, otherwise use the repost’s own item and warehouse. Pass those sets and the company to [E-ACC-GL-245](/kb/rules/e-acc-gl-3/#e-acc-gl-245). Append the set of affected transactions from checkpoint data, empty if absent.

**Conditions**

- The upper limit requires perpetual inventory, a nonempty repost item list and a recorded endpoint for every pair in that list.

**Edge cases**

- Use the latest recorded endpoint as an inclusive upper bound. If any endpoint is missing the scan has no upper bound. The later sort handles duplicates between the two lists.

**Evidence** [utils.py L1919–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1919-L1951) `get_future_stock_vouchers`; [repost_item_valuation.py L827–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L827-L828) `get_reposted_vouchers`; [repost_item_valuation.py L831–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L831-L859) `_get_directly_dependent_vouchers`; [repost_item_valuation.py L862–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L862-L870) `get_reposted_till`; [repost_item_valuation.py L504–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L504-L505) `RepostItemValuation.get_item_wh_reposted_till`; [repost_item_valuation.py L541–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L541-L547) `RepostItemValuation.get_item_reposts`; [repost_item_valuation.py L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L641-L649) `get_repost_item`; [stock_controller.py L1269–1290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1269-L1290) `StockController.get_items_and_warehouses`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [stock_ledger.py L745–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L745-L752) `get_affected_transactions`

---

<a id="e-acc-gl-471"></a>

### E-ACC-GL-471 · Route stock valuation work to direct or separate GL reposts

`automation` · trigger `called-by:repost_item_valuation.repost_gl_entries` · applies to Repost Item Valuation · confidence high

Exit the GL phase for a company without perpetual inventory. An accounting-only transaction sends just its own pair. Otherwise use the supplied transactions or derive them under [E-ACC-GL-470](/kb/rules/e-acc-gl-4/#e-acc-gl-470) if the argument is null. Normally call the batch processor with the repost document, company and posting date. When separate processing is enabled for an Item and Warehouse repost that also rebuilds stock, submit accounting-only repost documents instead.

**Conditions**

- The direct transaction shortcut requires accounting-only mode. Separate routing requires item and warehouse mode, the setting and a stock rebuild.
- Validation resets accounting-only mode outside Transaction. An invoice without stock updates is eligible only for accounting-only work.

**Steps**

1. For separate work, take a snapshot of submitted queued accounting-only reposts linked to this repost. Skip pairs already in that snapshot.
2. Submit each other pair with company and parent repost reference, bypassing permissions. Continue past submission errors and log all failed pairs together.

**Settings**

- Company `enable_perpetual_inventory` defaults on in the schema and a falsy cached value disables this path.
- Stock Reposting Settings `enable_separate_reposting_for_gl` defaults off.

**Refused when**

- An accounting-only request against GL Entry itself is refused as an invalid repost source.
- A sales or purchase invoice with stock updates off cannot be used to create a stock rebuild. The refusal identifies the invoice.

**Evidence** [utils.py L1800–1818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1800-L1818) `repost_gle_for_stock_vouchers`; [repost_item_valuation.py L788–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L788-L824) `repost_gl_entries`; [repost_item_valuation.py L1099–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1099-L1120) `make_reposting_for_accounting_ledgers`; [repost_item_valuation.py L1123–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1123-L1143) `get_existing_reposting_only_gl_entries`; [stock_reposting_settings.json L103–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L103-L107) `<module>`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [company.json L494–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L494-L498) `<module>`; [repost_item_valuation.py L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L114) `RepostItemValuation.validate`; [repost_item_valuation.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L131-L133) `RepostItemValuation.reset_repost_only_accounting_ledgers`; [repost_item_valuation.py L135–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L135-L146) `RepostItemValuation.validate_repost_only_accounting_ledgers`; [repost_item_valuation.py L148–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L148-L158) `RepostItemValuation.validate_update_stock`

---

<a id="e-acc-gl-472"></a>

### E-ACC-GL-472 · Select the inventory account map for regeneration

`defaulting` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

For a submitted voucher using the stock controller, resolve inventory accounts by warehouse under [E-ACC-GL-362](/kb/rules/e-acc-gl-3/#e-acc-gl-362) unless the company uses item-level accounts. In item mode merge mappings from items, packed items, supplied items and stock items in that order. Prefer a populated raw material code over the item code and skip empty or already resolved codes within each table. Take the first available inventory account and associated currency from item, item group then brand defaults for this company. Item defaults overlay each matching company child in order. Group and brand lookups return the first matching company row and a missing brand contributes no account.

**Conditions**

- The voucher is submitted and the controller uses this inventory lookup. Item mapping requires the company flag.

**Settings**

- Company `enable_item_wise_inventory_account` defaults off.

**Refused when**

- Looking up a missing item mapping stops generation and asks for an inventory account on the item, group or brand.

**Evidence** [utils.py L1825–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1825-L1834) `repost_gle_for_stock_vouchers`; [stock_controller.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L370-L374) `StockController.get_inventory_account_map`; [stock_controller.py L302–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L302-L311) `StockController.get_item_wise_inventory_account_map`; [stock_controller.py L313–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L313-L315) `StockController.use_item_inventory_account`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [stock_controller.py L327–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L368) `StockController.get_inventory_account_dict`; [company.json L1015–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1015-L1020) `<module>`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`

---

<a id="e-acc-gl-473"></a>

### E-ACC-GL-473 · Regenerate the full voucher for stock repost comparison

`state` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to GL Entry · confidence high

Regenerate the full expected voucher, including noninventory lines, before comparison. Apply the sign and optional netting rules [E-ACC-GL-065](/kb/rules/e-acc-gl-1/#e-acc-gl-065), [E-ACC-GL-066](/kb/rules/e-acc-gl-1/#e-acc-gl-066) and [E-ACC-GL-340](/kb/rules/e-acc-gl-3/#e-acc-gl-340) to all three currency pairs even if the voucher has already processed its map. Reuse those normalized lines for replacement when comparison fails. The standard stock controller posts supplied lines only for a submitted voucher when at least one gate passes. The gates are stock or packed items under perpetual inventory, provisional nonstock accounting, or a fixed asset item.

**Conditions**

- The voucher is submitted. Its own controller determines the expected entries. The stock controller requires perpetual inventory for the stock or packed item branch.

**Steps**

1. Sales and purchase invoices merge entries before payment, write-off and rounding adjustments. Sales also adds loyalty redemption. Purchase includes withholding and purchase expense processing.
2. Purchase receipts include items, taxes, purchase expenses and regional updates. Subcontracting receipts return nothing without perpetual inventory and otherwise include items and landed costs.
3. Stock Reconciliation passes the difference account and cost center to the stock controller. Stock Entry adds costs, landed costs and purpose-specific manufacturing or receipt variance before processing.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` permits standard stock controller posting without an inventory map. It defaults off.

**Refused when**

- Stock Reconciliation without a cost center stops regeneration and requests one.

**Evidence** [utils.py L1825–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1825-L1842) `repost_gle_for_stock_vouchers`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [utils.py L1833–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1833-L1842) `repost_gle_for_stock_vouchers`; [sales_invoice.py L2009–2036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2009-L2036) `SalesInvoice.get_gl_entries`; [purchase_invoice.py L1103–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1103-L1131) `PurchaseInvoice.get_gl_entries`; [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_entry.py L3580–3655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3655) `StockEntry.get_gl_entries`; [company.json L795–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L795-L800) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-474"></a>

### E-ACC-GL-474 · Select which ledger tables to clear by source voucher

`state` · trigger `called-by:repost_accounting_ledger.repost, repost_ple_for_voucher, reconcile_against_document, repost_advance_payment_ledger and repost_gle_for_stock_vouchers` · applies to Repost Accounting Ledger, Repost Payment Ledger, Payment Entry, Journal Entry, Repost Item Valuation · confidence high

Each deletion removes every row of its ledger matching source type and number, regardless of status or opposing reference. The combined deletion clears GL before ordinary payments. Stock replacement uses just this pair. Repost Accounting Ledger also deletes advances when its deletion option is on. Repost Payment Ledger and ordinary reconciliation delete ordinary payments then advances without deleting GL. Advance-only regeneration clears just advances.

**Conditions**

- Accounting repost skips previously Reposted or Skipped vouchers and skips cancelled documents. Payment-only repost needs both identifiers and a nonempty map. Separate advance reconciliation uses detail posting instead.
- The payment repost endpoint checks submit permission on a named request and processes only submitted Queued or Failed requests. The accounting repost rechecks closed periods and deferrals before processing pending vouchers.
- Stock replacement requires a submitted voucher with no expected entries, no live baseline or a failed comparison. Advance-only regeneration follows [E-ACC-GL-461](/kb/rules/e-acc-gl-4/#e-acc-gl-461).

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` enables full deletion for each eligible voucher. It defaults off.

**Refused when**

- A user without submit permission cannot start the payment repost.
- Accounting repost is refused for a closed fiscal year if the latest submitted company closing date covers the latest selected posting for any checked voucher type.
- A submitted sales item with deferred revenue or purchase item with deferred expense on the selected invoices blocks accounting repost and identifies the affected invoices.

**Edge cases**

- Payment repost clears the error log and records Completed after the loop. On failure it rolls back, records any traceback and marks the request Failed.

**Porting notes**

- The accounting repost locks pending documents, rolls a failed voucher back to its savepoint and records the failure. Its commit flag determines whether each iteration commits.

**Evidence** [utils.py L1878–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1878-L1880) `_delete_gl_entries`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1883-L1888) `_delete_accounting_ledger_entries`; [utils.py L559–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L559-L570) `reconcile_against_document`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`; [utils.py L1835–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1835-L1842) `repost_gle_for_stock_vouchers`; [repost_accounting_ledger.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L17-L17) `<module>`; [repost_accounting_ledger.py L295–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L295-L340) `repost`; [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [repost_accounting_ledger.json L57–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L57-L61) `<module>`; [repost_payment_ledger.py L23–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L23-L53) `start_payment_ledger_repost`; [repost_accounting_ledger.py L52–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L52-L56) `RepostAccountingLedger.validate_repost_preconditions`; [repost_accounting_ledger.py L63–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L63-L88) `RepostAccountingLedger.validate_for_closed_fiscal_year`; [repost_accounting_ledger.py L470–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L497) `validate_docs_for_deferred_accounting`; [utils.py L1825–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1825-L1834) `repost_gle_for_stock_vouchers`

---

<a id="e-acc-gl-475"></a>

### E-ACC-GL-475 · Check manual journals against perpetual stock balances

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Skip the stock account check for a reverse depreciation entry, a periodic accounting entry or a company without perpetual inventory. Otherwise resolve the journal’s Stock accounts under [E-ACC-GL-252](/kb/rules/e-acc-gl-3/#e-acc-gl-252). Compare each account with stock for the company and posting date under [E-ACC-GL-253](/kb/rules/e-acc-gl-3/#e-acc-gl-253). Equal rounded balances block the journal. An existing difference passes this particular check regardless of the proposed amount.

**Conditions**

- The reverse depreciation flag is false, the company uses perpetual inventory and the voucher is not a periodic accounting entry.

**Refused when**

- Matching balances cause a stock account error identifying the account and requiring stock transactions for changes.

**Evidence** [utils.py L2008–2017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2008-L2017) `get_stock_accounts`; [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [journal_entry.py L146–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L146-L152) `JournalEntry.validate`; [journal_entry.py L394–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L394-L412) `JournalEntry.validate_stock_accounts`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [company.json L494–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L494-L498) `<module>`

**Tests cited** `TestJournalEntry.test_jv_against_stock_account`

---

<a id="e-acc-gl-476"></a>

### E-ACC-GL-476 · Prepare periodic journal lines from stock discrepancies

`calculation` · trigger `client via JournalEntry.get_balance_for_periodic_accounting` · applies to Journal Entry · confidence high

After checking the company and difference account, choose every company Stock asset leaf without list permission filtering when all are requested, otherwise require a specific stock account. Clear the existing journal rows. For each account compare stock with the account balance on the posting date. Alert and skip a zero rounded difference. For a positive difference debit stock and credit the difference account, reversing roles for a negative difference. Use absolute account-currency amounts and clear the opposite sides.

**Conditions**

- Perpetual inventory must be disabled and a difference account supplied. A nonperiodic voucher selects no accounts but still clears existing rows after those checks.

**Refused when**

- A perpetual-inventory company cannot use periodic accounting.
- A missing difference account stops preparation and prompts for one.
- Single-account mode without a selected stock asset account requests that account.

**Formula**

Difference = stock balance less GL balance, rounded at journal difference precision.

**Evidence** [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [journal_entry.py L228–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L228-L264) `JournalEntry.get_balance_for_periodic_accounting`; [journal_entry.py L266–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L266-L275) `JournalEntry.validate_company_for_periodic_accounting`; [journal_entry.py L277–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L277-L296) `JournalEntry.get_stock_accounts_for_periodic_accounting`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-gl-477"></a>

### E-ACC-GL-477 · Find the first stock discrepancy when a report start is missing

`report` · trigger `report:Incorrect Stock Value Report` · applies to GL Entry, Stock Ledger Entry · confidence high

With no supplied start, take the earliest stock ledger posting date without company, account or cancellation filters. Compare the selected account with company stock daily from there through today. Use the first day the absolute difference exceeds 0.1. No earliest date or no qualifying day yields an empty report. A supplied start bypasses the scan.

**Conditions**

- Report execution requires perpetual inventory and an account. The scan runs only without a start date.

**Refused when**

- The report refuses companies without perpetual inventory and identifies the company.
- No account selection blocks the report and prompts for a stock account.

**Evidence** [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [incorrect_stock_value_report.py L16–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L16-L28) `execute`; [incorrect_stock_value_report.py L31–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L31-L48) `get_unsync_date`; [incorrect_stock_value_report.py L51–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/incorrect_stock_value_report/incorrect_stock_value_report.py#L51-L54) `get_data`

---

<a id="e-acc-gl-478"></a>

### E-ACC-GL-478 · Reverse the removed separate advance allocation by detail

`posting` · trigger `called-by:remove_ref_doc_link_from_pe during E-ACC-GL-209 or E-ACC-GL-460` · applies to Payment Entry, GL Entry, Payment Ledger Entry · confidence high

For each restored child, construct the separate advance pair under [E-ACC-GL-318](/kb/rules/e-acc-gl-3/#e-acc-gl-318) through [E-ACC-GL-320](/kb/rules/e-acc-gl-3/#e-acc-gl-320) and request partial cancellation. The pair targets the referenced voucher and the payment itself, carrying the child name, party, cost center, effective date and any original advance identity. Match original GL rows by company, account, party type and name, both voucher pairs and detail. Stamp time and user even under immutable accounting. Swap debit and credit in company, account and transaction currency and create a reversal only if a company or account side is nonzero.

**Conditions**

- The payment books advances separately and the selected child refers to a sales invoice, purchase invoice, journal or payment. The immutable setting changes reversal status and date.

**Steps**

1. Choose the foreign source currency and rate first, then the foreign destination, otherwise company currency at unit rate. Use the allocation in matching transaction currency or divide its base amount by the transaction rate.
2. Request cancellation in the payment ledger before period, freeze and closing checks. The unlink handler in [E-ACC-GL-216](/kb/rules/e-acc-gl-2/#e-acc-gl-216) wraps failures.
3. The second leg changes side and account and clears the previous company and account sides. It does not explicitly clear the first transaction-currency side in the reused inputs.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off. When off, mark matching originals and reversals cancelled. When on, retain original status and post live reversals today.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Reverse an original credit on the reference account or on the payment party account for reverse payments. | Reverse the paired debit on the payment party account. Swap these roles for an original reference debit. | Restored account allocation and its payment-rate base equivalent under E-ACC-GL-319. | Reverse only the selected detail. Journal and reverse-payment directions follow E-ACC-GL-320. |

**Evidence** [utils.py L1237–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1249) `remove_ref_doc_link_from_pe`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1722–1791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1791) `PaymentEntry.add_advance_gl_for_reference`; [payment_entry.py L1702–1720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1702-L1720) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1494–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1494-L1504) `PaymentEntry.set_transaction_currency_and_rate`; [general_ledger.py L728–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L802) `make_reverse_gl_entries`; [general_ledger.py L818–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L818-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

**Tests cited** `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-gl-479"></a>

### E-ACC-GL-479 · Retain the last committed stock repost progress

`automation` · trigger `called-by:repost_item_valuation.repost` · applies to Repost Item Valuation · confidence high

A successful parent repost skips merged requests, marks itself Completed, clears the checkpoint pointer and permanently deletes all files attached to its repost data field with force and permission bypass. Outside tests, failure rolls back the current transaction and records the last message and available traceback. Job timeout, query deadlock, query timeout or traceback text indicating timeout or a found deadlock leaves status In Progress for retry. Other failures set Failed. A job timeout is rethrown after recording status. Outside tests the parent commits on exit.

**Conditions**

- The parent must still exist. Tests rethrow failures before recovery. Only a nonrecoverable failure with an enabled default outgoing email account sends a notification.

**Settings**

- Stock Reposting Settings `notify_reposting_error_to_role` selects the recipients, falling back to Stock Manager. The notice links to the repost and asks recipients to resolve the error and restart.

**Porting notes**

- Earlier committed chunks survive rollback. Files attached outside the repost data field remain in place.

**Evidence** [utils.py L1844–1852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1844-L1852) `repost_gle_for_stock_vouchers`; [repost_item_valuation.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L48-L48) `<module>`; [repost_item_valuation.py L657–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L657-L748) `repost`; [repost_item_valuation.py L751–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L751-L753) `remove_attached_file`; [repost_item_valuation.py L756–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L756-L765) `get_reposting_data_file_names`; [repost_item_valuation.py L873–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L873-L889) `notify_error_to_stock_managers`; [repost_item_valuation.py L891–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L891-L898) `get_recipients`

**Tests cited** `TestRepostItemValuation.test_rolled_back_checkpoint_keeps_the_saved_reposting_data`

---

<a id="e-acc-gl-480"></a>

### E-ACC-GL-480 · Apply invoice side effects when replacing stock postings

`posting` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Sales Invoice, Purchase Invoice · confidence high

For a submitted invoice with changed nonempty expected entries, use the supplied map without further merging and pass the repost flag. A purchase invoice first marks Purchase Receipt GL rows cancelled when their voucher numbers occur among linked receipts and their detail numbers occur among invoice rows naming a receipt. Both lists are collected independently. After posting, request exchange gain or loss journals. If outstanding updates were deferred, refresh the original invoice for a return with a return target, otherwise refresh this invoice.

**Conditions**

- [E-ACC-GL-251](/kb/rules/e-acc-gl-3/#e-acc-gl-251) calls the posting method only on replacement. Defer outstanding updates for point-of-sale sales, loyalty redemption, paid purchases or either kind of invoice with a write-off account.

**Steps**

1. Use the customer and debit account for sales and the supplier and credit account for purchases.
2. When none of the deferral flags applies, request outstanding updates during GL posting and omit this separate refresh.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Regenerated invoice debit accounts. | Regenerated invoice credit accounts. | Use the normalized full invoice amounts under E-ACC-GL-473. | Mark eligible provisional receipt rows cancelled before purchase reposting. Cancelled invoices do not enter this replacement path. |

**Evidence** [utils.py L1825–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1825-L1842) `repost_gle_for_stock_vouchers`; [sales_invoice.py L1968–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2004) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1069–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1069-L1089) `PurchaseInvoice.cancel_provisional_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`

---

<a id="e-acc-gl-481"></a>

### E-ACC-GL-481 · Recover the payment side of an advance GST reversal

`integration` · trigger `on_submit, on_update_after_submit, called-by:PaymentEntry.build_gl_map via add_regional_gl_entries` · applies to Payment Entry, Payment Ledger Entry · India-specific · confidence high

India Compliance can recreate a missing payment row for an existing advance GST reversal. For a taxed Payment Entry, consider Sales Invoice and Journal Entry references with a nonempty company GST tax breakdown. Use the later of payment and reference posting dates, the reference row name as detail and reversal remarks identifying payment and reference. If a GL row matches those three attributes, look for a linked payment row with the same attributes. When absent, project just the receivable credit as a forward advance adjustment with outstanding updates disabled. Either existing-GL outcome contributes no further GL rows for this reference.

**Conditions**

- The submission and post-submission handlers and the regional payment GL builder reach this check. Skip references of other types, empty taxes and empty GST breakdowns.
- Recovery requires an existing GL match and no matching payment row with `delinked` equal to 0. Without a GL match the caller continues its ordinary reversal path.

**Steps**

1. Sum base taxes by account for the company’s configured GST accounts. Subtract included taxes from base paid to find the taxable base, counting additions positively and deductions negatively.
2. Convert each allocation at the source rate for receipts, target rate for payments or unity otherwise, rounding at base paid precision. For each tax account prorate by this base allocation over taxable base, rounding at base tax precision and using zero for a zero denominator. On the last reference with nothing unallocated take the account total less the rounded shares of all other references.
3. Credit the reference account for the sum, using the payment party and reference voucher pair. Divide by the receipt source rate or otherwise target rate, falling back to unity after numeric conversion, and round at reference allocation precision in party account currency.

**Settings**

- GST Settings `gst_accounts` supplies the company account lists.

**Refused when**

- Without a company the GST account lookup stops and asks for one.

**Evidence** [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [hooks.py L216–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L216-L217) `<module>`; [hooks.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L401-L403) `<module>`; [payment_entry.py L1506–1516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1516) `PaymentEntry.build_gl_map`; [payment_entry.py L92–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L92-L97) `on_submit`; [payment_entry.py L99–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L99-L101) `on_update_after_submit`; [payment_entry.py L145–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L145-L159) `make_gst_revesal_entry_from_advance_payment`; [payment_entry.py L162–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L162-L170) `update_gl_for_advance_gst_reversal`; [payment_entry.py L173–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L173-L232) `_get_gl_for_advance_gst_reversal`; [payment_entry.py L289–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L289-L314) `get_proportionate_taxes_for_reversal`; [payment_entry.py L317–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L317-L319) `get_taxable_base_amount`; [payment_entry.py L322–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L322-L327) `get_proportionate_tax`; [payment_entry.py L330–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L330-L337) `get_proportionate_taxes_for_row`; [payment_entry.py L340–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L340-L355) `balance_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `get_all_gst_accounts`

---

<a id="e-acc-gl-482"></a>

### E-ACC-GL-482 · Direct invoice balance refresh after GL processing

`state` · trigger `called-by:SalesInvoice.make_gl_entries, PurchaseInvoice.make_gl_entries via update_supplier_outstanding, update_pos_return_ledger_entries.execute` · applies to Sales Invoice, Purchase Invoice · confidence high

During GL processing, a Sales Invoice with GL rows defers ordinary balance updates for point of sale, a write-off account or loyalty redemption. A Purchase Invoice does so for a paid invoice or a write-off account and reaches its supplier refresh even if the posting map was empty. In these cases submitted postings pass No for outstanding updates, then request a direct refresh. Cancellation calls GL reversal with its own defaults and can still reach this direct refresh. Use the original number for a linked return, otherwise the invoice’s own number.

**Conditions**

- Sales requires a nonempty supplied or rebuilt GL map and at least one deferral condition. Purchase requires the deferral choice No.
- The return flag and `return_against` must both be set to use the original. The POS repair path separately requires affected returns.

**Steps**

1. For sales, supply `debit_to`, Customer and the customer. For purchases, supply `credit_to`, Supplier and the supplier. Neither requests schedule synchronization.
2. The POS return repair separately fixes opposing references, selects the original number, debit account and customer for each affected return, and refreshes those original sales invoices.

**Evidence** [utils.py L2319–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2348) `update_voucher_outstanding`; [sales_invoice.py L1968–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2004) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [update_pos_return_ledger_entries.py L110–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_pos_return_ledger_entries.py#L110-L121) `update_outstanding_for_affected`; [update_pos_return_ledger_entries.py L124–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_pos_return_ledger_entries.py#L124-L127) `execute`; [general_ledger.py L728–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L736) `make_reverse_gl_entries`

---

<a id="e-acc-gl-483"></a>

### E-ACC-GL-483 · Explicit refresh after allocation changes

`state` · trigger `called-by:reconcile_against_document, UnreconcilePayment.on_submit, remove_ref_doc_link_from_pe` · applies to Payment Entry, Journal Entry, Unreconcile Payment · confidence high

After each reconciled voucher group, refresh every supplied opposing voucher with the allocation account and party pair and request schedule synchronization, including for separate advance accounts. On Unreconcile Payment submission cancel the legacy return exchange journal if applicable, then unlink each allocation’s reference from the payment and cancel its exchange journal before making the same refresh request. Mark the allocation unlinked afterwards. Payment reference removal separately refreshes each distinct complete advance pair with no account or party and the default schedule choice.

**Conditions**

- The reconciliation loop processes each new link after rebuilding. Unreconciliation processes each allocation. Only rows with both advance identifiers contribute to the separate advance set.
- The updater still exits for missing identifiers and returns after advance handling.
- Unreconciliation supports Payment Entry and Journal Entry. Unless permissions are bypassed, require write access to the source and user-permission access to each target. Before submission reload allocations by target pair and overwrite account, party type, party, allocated amount and account currency from the linked data.

**Refused when**

- An unsupported unreconciliation source is rejected with the supported voucher types.
- Missing or inaccessible source or target records fail the applicable permission check with access denied.
- If a requested allocation has no current linked pair, stop and identify the row, reference and source that are no longer allocated together.

**Evidence** [utils.py L2319–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2348) `update_voucher_outstanding`; [utils.py L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L581) `reconcile_against_document`; [utils.py L1207–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1215) `remove_ref_doc_link_from_pe`; [utils.py L1271–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1271-L1272) `remove_ref_doc_link_from_pe`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [utils.py L557–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L557-L571) `reconcile_against_document`; [unreconcile_payment.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L22-L22) `<module>`; [unreconcile_payment.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L45-L50) `UnreconcilePayment.validate`; [unreconcile_payment.py L52–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L52-L59) `UnreconcilePayment.validate_voucher_permissions`; [unreconcile_payment.py L61–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L61-L62) `UnreconcilePayment.before_submit`; [unreconcile_payment.py L64–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L64-L80) `UnreconcilePayment.set_allocations_from_ledger`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L253) `_is_within_user_permissions`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_unreconciling_discounted_payment_restores_payment_schedule`, `TestUnreconcilePayment.test_unreconcile_document_fences_the_vouchers`

---

<a id="e-acc-gl-484"></a>

### E-ACC-GL-484 · Use return balances as reconciliation payments

`report` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries via get_dr_or_cr_notes` · applies to Payment Reconciliation, Payment Ledger Entry · confidence high

For Customer or Supplier reconciliation, look for submitted sales or purchase returns respectively for that party with nonzero outstanding. Apply an optional payment-name substring and truthy payment limit to this unsorted invoice search. If none are found, skip the ledger query. Otherwise request negative balances for those vouchers with negated nonzero payment bounds and no further row limit. Discard a zero company balance and present the negative of the account residual as the available amount, with voucher pair, posting date, currency, cost center and remarks.

**Conditions**

- Only Customer and Supplier enter the return branch. The common predicates require company, selected party account and Receivable when configured for that party type, Payable otherwise.
- An optional cost center, inclusive payment date endpoints and eligible dimensions restrict the source side. Only dimensions with ledger columns participate.

**Steps**

1. Clear previous filters and apply company, inclusive payment dates when present and optional cost center. Test enabled dimensions plus cost center and project using current user permissions for Payment Ledger Entry.
2. Append available returns after payments and journals. Apply the truthy payment limit to that combined sequence before sorting by posting date ascending, with missing dates treated as today.
3. Replace the payments table with the selected rows. Set each advance indicator from its separate advance account flag.

**Settings**

- System Settings `apply_strict_user_permissions` excludes blank dimensions when filtering by a nonempty allowed list.

**Refused when**

- A selected dimension outside a nonempty applicable permission list stops retrieval and identifies the inaccessible type and value.

**Edge cases**

- Use unrestricted user permission entries and those specific to Payment Ledger Entry. A supplied permitted value requires equality. Without one, restrict to a nonempty allowed list, accepting null or blank too outside strict mode. No allowed list means no membership restriction.
- The initial party test is on the return document. The common ledger predicates do not repeat the party pair.

**Evidence** [utils.py L2660–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2660-L2682) `QueryPaymentLedger.query_for_outstanding`; [payment_reconciliation.py L152–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L159) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L306–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L306-L331) `PaymentReconciliation.get_return_invoices`; [payment_reconciliation.py L333–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L333-L374) `PaymentReconciliation.get_dr_or_cr_notes`; [payment_reconciliation.py L794–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L794-L806) `PaymentReconciliation.build_dimensions_filter_conditions`; [payment_reconciliation.py L808–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L808-L831) `PaymentReconciliation.build_qb_filter_conditions`; [payment_reconciliation.py L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L174-L175) `PaymentReconciliation.get_permitted_dimension_values`; [payment_reconciliation.py L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L177-L182) `PaymentReconciliation.validate_permitted_dimension_value`; [payment_reconciliation.py L184–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L184-L188) `PaymentReconciliation.get_user_permission_dimension_condition`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [__init__.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L109-L118) `get_party_account_type`; [payment_reconciliation.py L160–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L160-L172) `PaymentReconciliation.get_nonreconciled_payment_entries`; [payment_reconciliation.py L376–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L376-L382) `PaymentReconciliation.add_payment_entries`; [payment_reconciliation.py L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L72-L77) `PaymentReconciliation.__init__`; [payment_reconciliation.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L79-L81) `PaymentReconciliation.user_permissions`; [accounting_dimension.py L349–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L354) `get_dimensions`; [accounting_dimension.py L369–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L369-L382) `get_dimensions`

**Tests cited** `TestPaymentReconciliation.test_cr_note_payment_limit_filter`

---

<a id="e-acc-gl-485"></a>

### E-ACC-GL-485 · Exchange journal for reconciled returns

`integration` · trigger `called-by:PaymentReconciliation.reconcile_allocations via reconcile_dr_cr_note` · applies to Payment Reconciliation, Journal Entry · confidence high

After submitting the reconciliation journal for a sales or purchase return, create a separate exchange journal only for a nonzero difference. A positive difference debits the customer account or credits another party account. Reverse those choices for a negative difference, with the opposite offset side in each case. Pass the return as the first reference and the new journal as the second, both without detail numbers. Use the difference date and account, allocation cost center and active dimension values without a separate project argument.

**Conditions**

- The allocation must have an invoice number and nonzero allocation and refer to a Sales Invoice or Purchase Invoice. The note journal must submit successfully and `difference_amount` must differ from zero.
- Convert the difference numerically, with a missing value becoming zero. The gain or loss posting date supplies the difference date. The preliminary note is a Credit Note for a sales return and a Debit Note otherwise.

**Refused when**

- If absolute current return outstanding less the allocation rounds below zero at allocation field precision, stop and tell the user to fetch the changed voucher again.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | party if the first side is debit or otherwise offset | offset if reverse side is credit or otherwise party | absolute exchange difference in company currency with account sides initialized to zero | Linked generated journals are eligible for cancellation under E-ACC-GL-206. |

**Evidence** [utils.py L2724–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2751) `create_gain_loss_journal`; [payment_reconciliation.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L573-L597) `PaymentReconciliation.reconcile_allocations`; [payment_reconciliation.py L919–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L919-L962) `reconcile_dr_cr_note`; [payment_reconciliation.py L625–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L625-L654) `PaymentReconciliation.get_payment_details`; [payment_reconciliation.py L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L854-L872) `reconcile_dr_cr_note`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-acc-gl-486"></a>

### E-ACC-GL-486 · Cumulative expense advance exchange differences

`calculation` · trigger `on_submit via ExpenseClaim.create_exchange_gain_loss_je` · applies to Expense Claim, Journal Entry · confidence high

On Expense Claim submission HRMS can supply an employee exchange journal after updating claimed advances. For each eligible advance, add its rounded difference to a running balance. Whenever that balance is nonzero, write it to the advance row and add the entire running balance to the claim total. Only a nonzero total causes the claim to store that total and the company exchange account and request a journal. Credit the employee payable for a positive total or debit it for a negative total, with the opposite offset, then announce the linked journal.

**Conditions**

- Submission rejects draft approval. Without advances there is no calculation. Each participating row requires a truthy exchange rate, base allocation and claim base advance total.
- Only a nonzero running balance updates a row. Only a nonzero final total creates a journal.

**Settings**

- Company `exchange_gain_loss_account` supplies the offset.

**Refused when**

- A claim still in draft approval cannot be submitted and needs an approval or rejection decision.

**Edge cases**

- The journal uses today, the claim and detail 1 on both sides, the claim cost center, empty dimensions and no explicit project. A zero running balance does not clear an earlier stored row value.

**Formula**

Row difference = round(base allocation − allocation × advance rate, claim `total_exchange_gain_loss` precision). Claim total = sum of successive running balances over eligible rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | party if the first side is debit or otherwise offset | offset if reverse side is credit or otherwise party | absolute exchange difference in company currency with account sides initialized to zero | Linked generated journals are eligible for cancellation under E-ACC-GL-206. |

**Evidence** [utils.py L2724–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2751) `create_gain_loss_journal`; [expense_claim.py L195–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L195-L203) `ExpenseClaim.on_submit`; [expense_claim.py L421–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L421-L474) `ExpenseClaim.create_exchange_gain_loss_je`

**Tests cited** `TestExpenseClaim.test_advance_claim_multicurrency_gain_loss`, `TestExpenseClaim.test_no_exchange_gain_loss_when_advance_exchange_rate_missing`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-487"></a>

### E-ACC-GL-487 · Resolve applicable user permission values

`permission` · trigger `called-by:build_qb_match_conditions via build_match_conditions` · applies to all transactions · confidence high

The structured permission lookup uses the supplied user or session user. Return no restrictions for an ignored document type, missing user, Administrator, Guest or empty permission set. Otherwise consider the document’s own name first and then metadata links, excluding ignored fields. For each option keep values unrestricted by applicability or applicable to this document type. For the name field with a reference type, use that reference for restricted entries. Only populated value lists enter the single returned mapping, and no populated options means an empty list.

**Conditions**

- Use structured mode. A flag matching the queried type disables user permission processing. Descendant expansion requires an existing nested-set type and visible descendants.

**Steps**

1. Use cached permissions when present. Otherwise collect User Permission records for the user by allowed type and include each direct value even when its type no longer exists.
2. Unless `hide_descendants` is set, expand an existing tree type with names strictly inside the selected left and right bounds, in descending left order without permission filtering. Retain applicability and clear default status for descendants. A failed descendant fetch supplies no extra values.
3. Cache the completed collection. The engine excludes the placeholder selection option from metadata links and replaces an earlier populated list when the same option produces another nonempty list.

**Edge cases**

- The permission loader catches database SQL errors and returns what it has accumulated. A tree node with no interior positions adds nothing.

**Evidence** [utils.py L2914–2921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2921) `build_qb_match_conditions`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`; [query.py L294–318](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L294-L318) `Engine.get_query`; [query.py L1650–1657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1650-L1657) `Engine.get_doctype_link_fields`; [query.py L1851–1888](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1851-L1888) `Engine.build_match_conditions`; [meta.py L183–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L183-L184) `Meta.get_link_fields`; [permissions.py L349–352](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L349-L352) `get_user_permissions`; [user_permission.py L95–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L152) `get_user_permissions`; [database.py L1484–1492](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1484-L1492) `Database.get_descendants`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

---

<a id="e-acc-gl-488"></a>

### E-ACC-GL-488 · Subscription checks during refresh saves

`validation` · trigger `validate during refresh_subscription_status` · applies to Subscription · confidence high

Saving an existing subscription after a payment refresh still runs subscription validation. Check trial dates, then require at most one distinct billing interval and count across the named plans. Check the end date and calendar-month conditions before filling a missing cost center from the company. A party also requires every retrieved plan currency to equal its default billing currency, falling back to the company default. Validation itself only invokes another status calculation for new documents.

**Conditions**

- A subscription was loaded and is being saved. Trial checks depend on a start. The first-cycle end test needs plans and billing data. Calendar checks require `follow_calendar_months`. Currency validation requires a party.

**Refused when**

- If both trial dates exist and the end precedes the start, require chronological trial dates.
- If a trial starts without an end, request both dates.
- If trial start is after subscription start, require an earlier or equal trial start.
- If the plan lookup returns several distinct interval and count pairs, require one common cycle.
- If a specified end is on or before the first cycle end, require an end strictly after that calculated date.
- Calendar alignment without an end date requires one.
- Calendar alignment with a nonmonthly interval requires a monthly plan.
- If any retrieved plan uses another currency, identify the affected plans and required billing currency.

**Edge cases**

- An end-only trial passes the trial checks. An empty billing result skips the cycle-end test, but calendar alignment with an end date still indexes the first billing row.

**Formula**

First cycle ends at the subscription start plus the interval count in days, weeks, months or years, less one day. A week contributes 7 days.

**Evidence** [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [subscription.py L330–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L330-L341) `Subscription.validate`; [subscription.py L373–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L373-L385) `Subscription.validate_trial_period`; [subscription.py L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L201-L207) `Subscription.validate_plans_billing_cycle`; [subscription.py L209–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L209-L224) `Subscription.get_billing_cycle_and_interval`; [subscription.py L226–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L226-L251) `Subscription.get_billing_cycle_data`; [subscription.py L387–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L387-L400) `Subscription.validate_end_date`; [subscription.py L402–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L402-L412) `Subscription.validate_to_follow_calendar_months`; [subscription.py L343–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L343-L371) `Subscription.validate_party_billing_currency`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

**Tests cited** `TestSubscription.test_create_subscription_trial_with_wrong_dates`, `TestSubscription.test_validate_end_date_with_no_plans_does_not_crash`

---
