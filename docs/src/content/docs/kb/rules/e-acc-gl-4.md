---
title: "E-ACC-GL: rules 361 to 381"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-361"></a>

### E-ACC-GL-361 · Persist the ordered repost checkpoint

`state` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

Merge the ordered voucher list into existing checkpoint data or a new mapping, assign a new checkpoint identifier and gzip the JSON. Find at most one spare File for this document type, name and repost field excluding the current URL when present, without explicit ordering. Overwrite a local spare, flushing and syncing it. Delete an S3 attachment spare and replace it, or create a new file if no spare exists. New files are private, attached to the repost field and saved with permissions bypassed. Store the resulting URL on the document and directly in storage.

**Conditions**

- No saved list was reused, a repost document exists and the sorted list exceeds 100 entries.

**Evidence** [utils.py L1855–1865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1855-L1865) `get_stock_vouchers_to_repost_gl`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [stock_ledger.py L820–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L820-L824) `save_gl_reposting_vouchers`; [stock_ledger.py L657–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L657-L674) `get_spare_reposting_file_name`; [stock_ledger.py L677–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L677-L696) `write_reposting_data_file`; [stock_ledger.py L699–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L699-L714) `create_file`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-362"></a>

### E-ACC-GL-362 · Resolve inventory accounts by warehouse

`defaulting` · trigger `called-by:get_stock_and_account_balance` · applies to Warehouse, Account · confidence high

Reuse a nonempty company map outside tests. Otherwise load all warehouses in left then right tree order, filtering only by a supplied company. Prefer the warehouse account. With a parent, try its entry in the accumulated map when that map is nonempty, otherwise select one enclosing same-company warehouse with a populated account by descending left boundary. Fall back to company default inventory account then the sole company Stock leaf. Omit unresolved rows without raising and cache resolved rows with account currency under the company or replace the whole map for an unrestricted lookup.

**Conditions**

- Comparison requests this map above one Stock leaf. Reposting requests it for a missing map. Inheritance requires a parent and missing account. The last two fallbacks require a company.

**Settings**

- Company `default_inventory_account` precedes the sole-leaf fallback.

**Evidence** [utils.py L2064–2076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2064-L2076) `get_stock_and_account_balance`; [utils.py L1812–1814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1812-L1814) `repost_gle_for_stock_vouchers`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L97) `get_warehouse_account`; [__init__.py L104–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L104-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

---

<a id="e-acc-gl-363"></a>

### E-ACC-GL-363 · Foreign balance selection for automatic revaluation

`calculation` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

Require company and posting date. Select that company’s non-Stock Balance Sheet leaves under Asset, Liability or Equity with a different account currency, ordered by name. For those accounts sum live GL through the date, grouping by account and party pair with blanks grouped as nulls and ordering by account. Compare unrounded balances first and retain unequal totals with at least one nonzero. Round each independently at [E-ACC-GL-224](/kb/rules/e-acc-gl-2/#e-acc-gl-224) precision, zero magnitudes at or below the allowance and mark the row for zero-balance treatment if either result is zero.

**Conditions**

- Automatic selection supplies no individual account or party filters and sets zero allowance. No eligible account skips GL aggregation.

**Refused when**

- Missing company or posting date prevents balance selection and prompts for both.

**Formula**

Each balance equals total debits less total credits in its currency before precision and allowance adjustments.

**Evidence** [utils.py L2104–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2112) `create_err_and_its_journals`; [exchange_rate_revaluation.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L73-L75) `ExchangeRateRevaluation.validate_mandatory`; [exchange_rate_revaluation.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L158-L163) `ExchangeRateRevaluation.fetch_and_calculate_accounts_data`; [exchange_rate_revaluation.py L166–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L166-L183) `ExchangeRateRevaluation.get_accounts_data`; [exchange_rate_revaluation.py L186–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L186-L272) `ExchangeRateRevaluation.get_account_balance_from_gle`

---

<a id="e-acc-gl-364"></a>

### E-ACC-GL-364 · New exchange balances and gains

`calculation` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

Process rows with two nonzero balances first. Use base divided by foreign balance as current rate. Keep foreign balance and multiply it by the posting-date account-to-company rate from the lookup in [E-ACC-GL-305](/kb/rules/e-acc-gl-3/#e-acc-gl-305) through [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308) without rounding the product. For a zero-balance row set both new balances and the new rate to zero. If old base is nonzero set the current rate to zero. Otherwise use the historical rate in [E-ACC-GL-368](/kb/rules/e-acc-gl-4/#e-acc-gl-368) or zero. If there are no calculated rows distinguish missing balances from no revaluation needed in a notice. Append only rows with truthy gain or loss and skip saving an empty document.

**Conditions**

- The zero-balance flag selects the second pass. A zero old base there requires historical lookup.

**Formula**

Gain = separately rounded new base less separately rounded old base at company-currency precision of the new base field, except for a zero old base where gain = −historical rate × foreign balance.

**Evidence** [utils.py L2104–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2112) `create_err_and_its_journals`; [exchange_rate_revaluation.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L158-L163) `ExchangeRateRevaluation.fetch_and_calculate_accounts_data`; [exchange_rate_revaluation.py L166–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L166-L183) `ExchangeRateRevaluation.get_accounts_data`; [exchange_rate_revaluation.py L275–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L275-L349) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L351-L356) `ExchangeRateRevaluation.throw_invalid_response_message`

---

<a id="e-acc-gl-365"></a>

### E-ACC-GL-365 · Validate and total revaluation gains

`validation` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

Require a nonnegative rounding allowance strictly below one. For ordinary rows recalculate gain as new less old base after rounding each at its own field precision. Round each gain at its row gain precision, accumulating booked amounts for zero-balance rows, unbooked amounts for others and an overall sum rounded again at total precision. Before submission discard rows with falsy gains and issue a removal alert if any rows remain.

**Conditions**

- Validation calculates totals. Submission requires a surviving row.

**Refused when**

- An allowance below zero or at least one is refused with the permitted range.
- If all gains are falsy the document cannot be submitted and the user must supply a gain or loss.

**Evidence** [utils.py L2104–2113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2113) `create_err_and_its_journals`; [exchange_rate_revaluation.py L42–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L42-L44) `ExchangeRateRevaluation.validate`; [exchange_rate_revaluation.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L46-L48) `ExchangeRateRevaluation.validate_rounding_loss_allowance`; [exchange_rate_revaluation.py L50–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L50-L71) `ExchangeRateRevaluation.set_total_gain_loss`; [exchange_rate_revaluation.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L77-L78) `ExchangeRateRevaluation.before_submit`; [exchange_rate_revaluation.py L80–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L80-L90) `ExchangeRateRevaluation.remove_accounts_without_gain_loss`

---

<a id="e-acc-gl-366"></a>

### E-ACC-GL-366 · Zero-balance revaluation journal

`posting` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

Require Journal Entry write access. Prepare a multicurrency Exchange Gain Or Loss journal first, only for a nonzero booked total and populated zero-balance rows. Use the revaluation company and date, default center and revaluation reference. Carry over account, currency and party, set rate zero and reverse the nonzero account balance if its replacement is zero, otherwise similarly reverse a remaining base balance. Round the magnitude at its balance field precision and clear the other currency. Pair each line with the company unrealized account at rate one, using its current balance and the same currency columns for the gain. Total the lines, save and announce the journal.

**Conditions**

- A submitted revaluation requests journals. A nonzero booked sum and at least one qualifying row are necessary. The worker submits only when enabled and the journal exists.

**Refused when**

- A caller lacking journal write access cannot request the journals.
- A missing company unrealized gain or loss account blocks creation and prompts for configuration.
- A journal row with both company sides populated is refused as two-sided.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Negative original balance or negative gain on the offset. | Positive original balance or positive gain on the offset. | Absolute original balance and absolute row gain in the selected columns. | Only submission posts. Journal cancellation follows the general ledger reversal rules. |

**Evidence** [utils.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2119) `create_err_and_its_journals`; [exchange_rate_revaluation.py L358–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L358-L366) `ExchangeRateRevaluation.get_for_unrealized_gain_loss_account`; [exchange_rate_revaluation.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L369-L384) `ExchangeRateRevaluation.make_jv_entries`; [exchange_rate_revaluation.py L386–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L386-L497) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`

---

<a id="e-acc-gl-367"></a>

### E-ACC-GL-367 · Ordinary revaluation journal and rounding offset

`posting` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

After the zero-balance attempt prepare a multicurrency Exchange Rate Revaluation journal with the same company and date. Skip foreign balances rounding to zero at row balance precision. Pair the rounded magnitude at the new rate with the reverse at the current rate, rounding each rate at its own precision and preserving party and currency. Use default center and revaluation reference throughout. Replace unbooked gain with the calculated company difference, append a rate-one unrealized account offset with its current balance, convert and total again, save and announce. Return each saved name or null, submitting the ordinary journal first when enabled.

**Conditions**

- Journal write access, a nonzero unbooked sum and at least one ordinary row are required. Automatic submission requires the company flag and an identifier.

**Steps**

1. Round journal account sides at their respective field precisions, multiply by the numeric rate and round each company side at its own precision.
2. For each side add the rounded line to its running total and round again at that total’s precision after every addition. Round debit total less credit total at difference precision.
3. Use the absolute difference in the offset account currency columns and repeat conversion and totals.

**Refused when**

- Without journal write permission the operation is denied.
- A missing unrealized account stops creation and requires company configuration.
- A row carrying both company debit and credit is refused.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Positive foreign at new rate, negative at current rate, negative difference on offset. | Negative foreign at new rate, positive at current rate, positive difference on offset. | Rounded foreign balance at both rates and an offset for the resulting company difference. | Only submission posts. Journal cancellation follows the general ledger reversal rules. |

**Evidence** [utils.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2119) `create_err_and_its_journals`; [exchange_rate_revaluation.py L358–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L358-L366) `ExchangeRateRevaluation.get_for_unrealized_gain_loss_account`; [exchange_rate_revaluation.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L369-L384) `ExchangeRateRevaluation.make_jv_entries`; [exchange_rate_revaluation.py L499–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L499-L595) `ExchangeRateRevaluation.make_jv_for_revaluation`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`

---

<a id="e-acc-gl-368"></a>

### E-ACC-GL-368 · Historical rate for a zero company balance

`calculation` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

For a zero old base find the latest live GL row for the company and account with a positive debit or credit in each currency. Match each populated party field. Select one by descending posting date then creation, without a revaluation cutoff. Repeat this order and limit for the chosen voucher pair and account alone, dropping party, company, sign and live-row predicates. Use the second row’s rate or zero.

**Conditions**

- The row is flagged for zero-balance handling and its company balance is zero. Both company and account are required for lookup.

**Edge cases**

- Both lookups index the first result without an empty-result guard.

**Formula**

Rate = (company debit − credit) / (account debit − credit).

**Evidence** [utils.py L2104–2111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2111) `create_err_and_its_journals`; [exchange_rate_revaluation.py L310–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L310-L330) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L642–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L642-L684) `calculate_exchange_rate_using_last_gle`

---

<a id="e-acc-gl-369"></a>

### E-ACC-GL-369 · Order advance balance writeback

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Order, Purchase Order · confidence high

For an order target sum linked advance ledger amounts matching company and opposing voucher type and number. Take the absolute value after summing and use the first aggregate result without grouping by currency. If that row supplies a currency, set party account currency in memory and storage. Directly save the rounded advance or zero and refresh advance payment status.

**Conditions**

- The updater has both identifiers and the target is an order. Currency changes only for a populated result currency.

**Formula**

Advance paid = absolute signed sum rounded at the order’s advance paid precision, with null or missing result treated as zero.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`; [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

---

<a id="e-acc-gl-370"></a>

### E-ACC-GL-370 · Order advance payment status

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Order, Purchase Order · confidence high

Sum grand total less outstanding for submitted Payment Requests matching the order type and number. Convert a nonzero advance when party and document currencies differ. Take the larger of the converted advance and the numeric request sum, treating null as zero. At zero, a null request sum gives Not Requested for sales or Not Initiated for purchases, otherwise Requested or Initiated respectively. A nonzero amount rounded at grand total precision reaching rounded total or, when falsy, grand total gives Fully Paid, otherwise Partially Paid. Only a change writes the advance status without touching modification time, persists document status and notifies listeners. The dated rate lookup follows the currency selection rules in [E-ACC-GL-305](/kb/rules/e-acc-gl-3/#e-acc-gl-305) through [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308). The order conversion divisor has no zero fallback.

**Conditions**

- Advance refresh has run. Conversion requires a nonzero advance and differing currencies. Only a changed status causes notification.

**Steps**

1. Multiply the advance by the party-to-company rate on the transaction date, then divide by the document conversion rate when conversion applies.
2. Compare with request payments before rounding the larger amount for the coverage test.

**Refused when**

- A falsy required exchange rate stops the refresh and identifies the currency pair and date.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`; [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`; [accounts_controller.py L2833–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2882) `AccountsController.set_advance_payment_status`

---

<a id="e-acc-gl-371"></a>

### E-ACC-GL-371 · Reconciled journal exchange adjustment

`integration` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

For submitted journals inspect each supplied allocation with a difference account and either difference or exchange gain rounding to nonzero at currency precision. Use the unrounded difference if truthy, otherwise the exchange gain. A positive value debits the party, otherwise credit it. Reverse this choice for a Payable account unless the target is a journal or payment. Unless already booked, create and announce the opposite-sided journal under [E-ACC-GL-284](/kb/rules/e-acc-gl-3/#e-acc-gl-284), using the difference date or source posting date, target and index, source journal and updated row name, cost center, project and dimensions. When no dimension mapping is supplied, use the active dimension values on the journal. A supplied empty mapping remains empty.

**Conditions**

- The source is a submitted Journal Entry with supplied arguments. Missing account, two rounded zeros or a duplicate suppress creation.

**Evidence** [utils.py L535–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L535-L543) `reconcile_against_document`; [accounts_controller.py L2163–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2227) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`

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

---

<a id="e-acc-gl-373"></a>

### E-ACC-GL-373 · Select queued reconciliation jobs

`automation` · trigger `scheduler:cron` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

If automatic reconciliation is disabled, notify the user where to enable it and exit. An inactive scheduler also produces a notice and no jobs. Otherwise fetch all submitted Queued documents newest creation first. Retain only the first for each combination of company, party type, party, receivable or payable account and default advance account, treating each falsy component as blank. Stop when the retained count equals the queue size and trigger each retained name in order.

**Conditions**

- Automation is enabled and the scheduler active. The filter tuple must be new.

**Settings**

- Accounts Settings `auto_reconcile_payments` defaults off. The `reconciliation_queue_size` defaults to 5 and a falsy value also uses 5.

**Evidence** [utils.py L2857–2900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2900) `sync_auto_reconcile_config`; [process_payment_reconciliation.py L194–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L222) `trigger_reconciliation_for_queued_docs`; [process_payment_reconciliation.py L223–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L223-L224) `trigger_reconciliation_for_queued_docs`; [process_payment_reconciliation.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L226-L240) `trigger_reconciliation_for_queued_docs`; [accounts_settings.json L415–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L415-L420) `<module>`; [accounts_settings.json L524–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L524-L530) `<module>`

---

<a id="e-acc-gl-374"></a>

### E-ACC-GL-374 · Start or resume reconciliation

`automation` · trigger `called-by:trigger_reconciliation_for_queued_docs` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

Ignore an absent name. Check document write access and the automation switch, then report and stop for an inactive scheduler. Change Queued to Running before checking for an existing worker. For Paused records also mark one associated process log Running when present. In either case enqueue an asynchronous long job only if the named worker is absent, deferring enqueue until commit only for the Queued path. Other statuses do nothing.

**Conditions**

- The scheduled caller supplies queued names. Resumption is available on a separate direct call for a paused record.

**Refused when**

- Without write permission the caller cannot start the selected reconciliation.
- If automatic payments have been disabled the caller is directed to enable them in Accounts Settings.

**Evidence** [utils.py L2863–2865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2863-L2865) `sync_auto_reconcile_config`; [process_payment_reconciliation.py L142–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L142-L191) `trigger_job_for_doc`; [process_payment_reconciliation.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L235-L237) `trigger_reconciliation_for_queued_docs`

---

<a id="e-acc-gl-375"></a>

### E-ACC-GL-375 · Current overdue amount for dunning review

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

For a linked dunning with overdue rows load all referenced sales invoices by name and all Sales Invoice schedules for parents having a linked installment, without submission filters. Use transaction currency, dividing invoice outstanding by its numeric rate if party currency differs. Cap each saved overdue balance by the converted invoice balance for unlinked rows or by the recalculated installment residual for linked rows, taking zero for a missing installment. Nonpositive invoice or row balances yield zero. For equal currencies cap again at invoice outstanding. Only positive results count as unpaid.

**Conditions**

- Review follows a changed nonreturn sales balance and a direction-eligible submitted dunning. Empty overdue rows yield no unpaid amount.

**Edge cases**

- The currency division has no unit fallback for a zero rate.

**Formula**

Unallocated payment = max(sum of term balances − transaction invoice outstanding, 0). Each term absorbs min(term balance, remaining unallocated payment) in ascending due date then index order, treating a missing date as today.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L535–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L562) `update_linked_dunnings`; [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`; [dunning.py L677–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L677-L697) `get_invoices_with_payment_schedules`; [dunning.py L700–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L700-L721) `get_current_outstanding`; [dunning.py L507–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L507-L511) `get_invoice_outstanding`; [dunning.py L514–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L514-L532) `get_payment_schedule_outstanding`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-376"></a>

### E-ACC-GL-376 · Outstanding dunning charges

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

During resolution ignore successor relief. Return zero for a falsy base charge. Sum only negative deductions linked to this dunning on its income account from submitted Customer receipts for its company and customer. Group by dunning, negate the numeric sum and use zero for a missing group. Subtract collections from the base charge and round at the base charge precision.

**Conditions**

- The manual waiver did not end review or a candidate successor is being tested. Only a positive remainder counts as unpaid.

**Formula**

Unpaid charge = round(base charge − collected company amount, base charge precision).

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L558–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L558-L562) `update_linked_dunnings`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [dunning.py L369–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L369-L380) `Dunning.get_unpaid_base_dunning_amount`; [dunning.py L616–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L616-L618) `get_paid_dunning_amount`; [dunning.py L621–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L621-L647) `get_paid_dunning_amounts`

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

`state` · trigger `called-by:update_voucher_outstanding` · applies to Leave Encashment · confidence high

Write the absolute sum of linked advance amounts matching company and opposing document type and name, defaulting to zero. Reject excess before writing. For submitted records choose Unpaid if encashment exceeds paid rounded at paid field precision, otherwise Paid. Draft and cancelled records take Draft and Cancelled respectively. Save status and notify even if unchanged.

**Conditions**

- HRMS registers the Leave Encashment target and both identifiers exist.

**Refused when**

- If the numeric aggregate exceeds encashment, refuse the update and report excessive payment.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [leave_encashment.py L207–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L207-L225) `LeaveEncashment.set_status`; [leave_encashment.py L273–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L273-L291) `LeaveEncashment.set_total_advance_paid`

---

<a id="e-acc-gl-379"></a>

### E-ACC-GL-379 · Gratuity settlement

`state` · trigger `called-by:update_voucher_outstanding` · applies to Gratuity · confidence high

Take the absolute sum of linked advance amounts for this company and opposing gratuity type and name, defaulting to zero. Write paid only after checking the limit. Submitted records become Paid only for positive paid value and equality of amount and paid after rounding each at paid precision. Otherwise they become Unpaid. Draft and cancelled records use their respective statuses. Persist a status change only when different.

**Conditions**

- HRMS registers Gratuity and the reference is complete.

**Refused when**

- Payment exceeding the gratuity total stops the update and is reported as overpayment.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [gratuity.py L37–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L37-L50) `Gratuity.set_status`; [gratuity.py L119–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L119-L136) `Gratuity.set_total_advance_paid`

**Audit** round 2: faithful

---

<a id="e-acc-gl-380"></a>

### E-ACC-GL-380 · Employee advance payments and returns

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Employee Advance · confidence high

Select linked advance ledger rows by company and opposing type and number. For Receivable, positive amounts are payments and negatives are returns. Reverse signs for Payable. Require Submit events for payments and exclude Expense Claim sources for returns. Take absolute sums of paid, base paid and returned amounts separately, defaulting to zero. Round paid and returned at their respective precisions before testing limits. Write paid and returned, refresh status and pending amount, then write the base paid sum without further rounding.

**Conditions**

- HRMS registers Employee Advance and the reference is complete. Only a positive return is tested for excess.

**Refused when**

- Any other account type prevents calculation and prompts for a receivable advance account.
- Paid above the rounded request is refused as excessive.
- A positive return above the rounded unclaimed balance is refused and the remaining claim limit is identified.

**Formula**

Maximum paid = requested amount rounded at paid precision. Maximum return = rounded paid minus claimed, with the difference rounded at return precision.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [employee_advance.py L151–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L151-L218) `EmployeeAdvance.set_total_advance_paid`

---

<a id="e-acc-gl-381"></a>

### E-ACC-GL-381 · Employee advance status and pending balance

`state` · trigger `called-by:update_voucher_outstanding` · applies to Employee Advance · confidence high

For submitted advances compare at paid precision in order. A positive claim equaling paid gives Claimed, a positive return equaling paid gives Returned and both positive with rounded sum equaling paid gives Partly Claimed and Returned. Otherwise positive paid equal to requested gives Paid, other positive paid gives Partially Paid and the rest Unpaid. Draft and cancelled records retain their lifecycle labels. Write status, request a balance refresh for the employee user and notify. Store the sum of requested less paid over this employee’s submitted Unpaid or Partially Paid advances through this posting date across companies, defaulting to zero.

**Conditions**

- Paid and returned amounts passed the advance checks. Positivity uses numeric values before status rounding.

**Evidence** [utils.py L2324–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2333) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [employee_advance.py L75–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L75-L77) `EmployeeAdvance.publish_update`; [employee_advance.py L108–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L108-L146) `EmployeeAdvance.set_status`; [employee_advance.py L212–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L212-L218) `EmployeeAdvance.set_total_advance_paid`; [employee_advance.py L240–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L240-L256) `EmployeeAdvance.set_pending_amount`

---
