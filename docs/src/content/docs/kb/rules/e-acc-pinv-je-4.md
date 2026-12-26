---
title: "E-ACC-PINV-JE: rules 361 to 480"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 4 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-361"></a>

### E-ACC-PINV-JE-361 · Stock batch dispatch

`posting` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

Append any pending source reversal and legacy subcontract supplier warehouse entries before submitting movements with negative stock and landed-cost flags. For nonempty batches check stock closure and standard-cost date, mark closing outdated and invalidate future caches. For cancellation validate and mark original voucher cancelled, negate quantities and recover missing directional rates, clearing opposite rates when recovered. Skip zero movements. Update batch quantities and validate reservations after dispatch.

**Conditions**

- Append any pending source reversal and legacy subcontract supplier warehouse entries before submitting movements with negative stock and landed-cost flags.
- For cancellation validate and mark original voucher cancelled, negate quantities and recover missing directional rates, clearing opposite rates when recovered.
- Skip zero movements.
- Update batch quantities and validate reservations after dispatch.

**Steps**

1. Append any pending source reversal and legacy subcontract supplier warehouse entries before submitting movements with negative stock and landed-cost flags.
2. For nonempty batches check stock closure and standard-cost date, mark closing outdated and invalidate future caches.
3. For cancellation validate and mark original voucher cancelled, negate quantities and recover missing directional rates, clearing opposite rates when recovered.
4. Skip zero movements.
5. Update batch quantities and validate reservations after dispatch.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Positive warehouse movement | Negative warehouse movement | Signed stock units | Negate each original movement |

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1810–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1820) `BuyingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L275–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L307) `make_sl_entries`

**Tests cited** `TestPurchaseInvoice.test_auto_batch`, `TestPurchaseInvoice.test_update_stock_and_purchase_return`, `TestPurchaseInvoice.test_rejected_serial_no`

---

<a id="e-acc-pinv-je-362"></a>

### E-ACC-PINV-JE-362 · Future valuation repost

`automation` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

For stock updates on cancellation stop without any stock ledger history, otherwise force repost. On submit require force, later ledger rows found with update lock or queue requirement. Request unchanged entries be skipped. Create per-item reposts when enabled, falling back to accounting repost for forced submitted vouchers without resulting entries. Otherwise create voucher valuation repost.

**Conditions**

- For stock updates on cancellation stop without any stock ledger history, otherwise force repost.
- On submit require force, later ledger rows found with update lock or queue requirement.
- Create per-item reposts when enabled, falling back to accounting repost for forced submitted vouchers without resulting entries.
- Otherwise create voucher valuation repost.

**Steps**

1. For stock updates on cancellation stop without any stock ledger history, otherwise force repost.
2. On submit require force, later ledger rows found with update lock or queue requirement.
3. Request unchanged entries be skipped.
4. Create per-item reposts when enabled, falling back to accounting repost for forced submitted vouchers without resulting entries.
5. Otherwise create voucher valuation repost.

**Settings**

- Stock Reposting Settings `item_based_reposting` selects per-item work.

**Evidence** [purchase_invoice.py L1018–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1018-L1019) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2129–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2129-L2130) `PurchaseInvoice.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`

---

<a id="e-acc-pinv-je-363"></a>

### E-ACC-PINV-JE-363 · Shared ledger pipeline

`posting` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice, Journal Entry · confidence high

For nonempty noncancellation purchase and journal maps run new budget validation unless legacy mode, then dimension offsets, period and disabled checks. Distribute by cost center, merge if requested and normalize negative movements. For more than one surviving entry create payment ledger before saving general ledger, passing outstanding, advance and repost choices. Empty results do nothing. Cancellation sends the original map to reversal.

**Conditions**

- For nonempty noncancellation purchase and journal maps run new budget validation unless legacy mode, then dimension offsets, period and disabled checks.
- Distribute by cost center, merge if requested and normalize negative movements.
- For more than one surviving entry create payment ledger before saving general ledger, passing outstanding, advance and repost choices.

**Steps**

1. For nonempty noncancellation purchase and journal maps run new budget validation unless legacy mode, then dimension offsets, period and disabled checks.
2. Distribute by cost center, merge if requested and normalize negative movements.
3. For more than one surviving entry create payment ledger before saving general ledger, passing outstanding, advance and repost choices.
4. Empty results do nothing.
5. Cancellation sends the original map to reversal.

**Settings**

- Accounts Settings `use_legacy_budget_controller` suppresses the new budget check.

**Refused when**

- A single surviving row reports invalid ledger composition and asks to check accounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Obligation reductions | Obligation increases | Processed ledger amounts | Cancel payment ledger with general reversal |
| payment | Obligation reductions | Obligation increases | Processed ledger amounts | Cancel payment ledger with general reversal |

**Evidence** [purchase_invoice.py L1055–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1055-L1061) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_without_perpetual_inventory`, `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestJournalEntry.test_multi_currency`

---

<a id="e-acc-pinv-je-364"></a>

### E-ACC-PINV-JE-364 · Offset dimensions

`posting` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice, Journal Entry · confidence high

Select enabled dimensions with automatic balancing for the company and more than one distinct value across the map. For each original and each qualifying dimension append a copy using its offset account and currency. Clear party and against voucher identity. Reverse sides and divide base and transaction amounts independently by qualifying dimension count. Account amounts use divided base values. No eligible dimensions adds nothing.

**Conditions**

- Select enabled dimensions with automatic balancing for the company and more than one distinct value across the map.
- For each original and each qualifying dimension append a copy using its offset account and currency.
- No eligible dimensions adds nothing.

**Steps**

1. Select enabled dimensions with automatic balancing for the company and more than one distinct value across the map.
2. For each original and each qualifying dimension append a copy using its offset account and currency.
3. Clear party and against voucher identity.
4. Reverse sides and divide base and transaction amounts independently by qualifying dimension count.
5. Account amounts use divided base values.
6. No eligible dimensions adds nothing.

**Settings**

- Accounting Dimension Detail `automatically_post_balancing_accounting_entry` selects candidates and `offsetting_account` supplies ledger.

**Formula**

Offset debit = original credit / dimension count and offset credit = original debit / dimension count.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Offset for original credit | Offset for original debit | Equal shares across dimensions | Reverse with voucher |

**Evidence** [purchase_invoice.py L1055–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1055-L1061) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L73–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L138) `<module>`

**Tests cited** `TestPurchaseInvoice.test_offsetting_entries_for_accounting_dimensions`, `TestPurchaseInvoice.test_offsetting_entries_swap_transaction_currency_amounts`

---

<a id="e-acc-pinv-je-365"></a>

### E-ACC-PINV-JE-365 · Closed accounting periods

`validation` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice, Journal Entry · confidence high

For creation and reversal use the first entry's voucher type, posting date and company. Find enabled accounting periods closing that type over inclusive dates. Allow only the first matching period's exemption role when a match exists. Creation also checks company disabled leaf accounts against all used accounts.

**Conditions**

- Allow only the first matching period's exemption role when a match exists.

**Settings**

- Accounting Period `exempted_role` permits posting inside the closure.

**Refused when**

- Disabled posting accounts are listed and refused.
- Without the matching exempt role the closed period prevents creation or cancellation.

**Evidence** [purchase_invoice.py L1055–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1055-L1061) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`; [general_ledger.py L141–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L141-L192) `<module>`; [general_ledger.py L768–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L768-L768) `make_reverse_gl_entries`

---

<a id="e-acc-pinv-je-366"></a>

### E-ACC-PINV-JE-366 · Normalize signed amounts

`calculation` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice, Journal Entry · confidence high

For each base, account and transaction pair independently make equal negative sides both positive. Then move any negative debit to credit by subtraction and zero debit. Do the converse for remaining negative credit. With `post_net_value` and both sides nonzero retain only the excess on the larger side, clearing both on equality.

**Conditions**

- For each base, account and transaction pair independently make equal negative sides both positive.
- Then move any negative debit to credit by subtraction and zero debit.
- Do the converse for remaining negative credit.
- With `post_net_value` and both sides nonzero retain only the excess on the larger side, clearing both on equality.

**Steps**

1. For each base, account and transaction pair independently make equal negative sides both positive.
2. Then move any negative debit to credit by subtraction and zero debit.
3. Do the converse for remaining negative credit.
4. With `post_net_value` and both sides nonzero retain only the excess on the larger side, clearing both on equality.

**Formula**

Net debit = maximum of debit minus credit and zero, net credit = maximum of credit minus debit and zero when netting applies.

**Evidence** [purchase_invoice.py L1055–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1055-L1061) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

**Tests cited** `TestJournalEntry.test_negative_debit_and_credit_with_same_account_head`, `TestJournalEntry.test_toggle_debit_credit_if_negative`, `TestPurchaseInvoice.test_purchase_invoice_return_common_party_je_has_no_negative_amounts`

---

<a id="e-acc-pinv-je-367"></a>

### E-ACC-PINV-JE-367 · Full ledger reversal

`posting` · trigger `on_cancel` · applies to Purchase Invoice, Journal Entry · confidence high

Lock active invoice rows by voucher or take the supplied journal map. With rows default an unspecified reversal date to today only in immutable mode. First reverse receivable and payable payment movements in both currencies including advances, forwarding the outstanding flag. Mutable processing delinks matching originals and changes matched advance events to Cancel, while immutable counterentries stay linked at the reversal date. Test closed periods on the first original date and freezing and closing on the reversal date or first original date. Then mark active originals cancelled only in mutable mode, by names when complete or by the first voucher otherwise.

**Conditions**

- Full cancellation has at least one ledger row.
- The first matching enabled closed period for this company and type controls the inclusive original date test.
- Freeze checks exclude advance adjustments.
- Any opening row activates the opening check.

**Steps**

1. Reverse payment amounts as detailed in [E-ACC-PINV-JE-733](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-733) and perform the date and opening checks before cancelling originals.
2. Copy each row without its name, swap debit and credit separately in base, account and transaction currencies, replace remarks with a cancellation reference and apply the reversal date when set.
3. Mark copies cancelled only in mutable mode. Insert only rows with a nonzero base or account movement, always enabling general ledger outstanding updates.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off.

**Refused when**

- An applicable closed period blocks cancellation without its first matching exemption role.
- On or before the company freeze date an unauthorized user or Administrator is refused outside advance adjustments.
- Any submitted company closing voucher prevents opening reversal.
- A date through the latest submitted company period end is closed.

**Porting notes**

- The invoice path depends on row locks and voucher-level transaction boundaries.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Prior credit | Prior debit | Swapped amounts in each currency | Immutable mode leaves originals active |
| payment | Prior credit side | Prior debit side | Original map passed with cancellation requested | Payment ledger cancellation precedes general reversal |

**Evidence** [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L728–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L776) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [general_ledger.py L160–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L191) `validate_accounting_period`; [general_ledger.py L849–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L899) `check_freezing_date`; [general_ledger.py L902–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L902-L911) `set_as_cancel`; [utils.py L2163–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2256) `get_payment_ledger_entries`; [utils.py L2260–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2260-L2316) `<module>`; [utils.py L2424–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2468) `delink_original_entry`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L485-L490) `<module>`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_cancellation_post_account_freezing_date`, `TestJournalEntry.test_multi_currency`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-368"></a>

### E-ACC-PINV-JE-368 · Frozen reversal date

`permission` · trigger `on_cancel` · applies to Purchase Invoice, Journal Entry · confidence high

Unless advance adjustment, compare effective reversal date or original posting date against company freeze date. On or before the cutoff require the authorized role and exclude Administrator even with that role. Later dates and companies without freeze pass.

**Conditions**

- Unless advance adjustment, compare effective reversal date or original posting date against company freeze date.
- On or before the cutoff require the authorized role and exclude Administrator even with that role.
- Later dates and companies without freeze pass.

**Settings**

- Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` govern frozen postings.

**Refused when**

- An unauthorized frozen-date posting reports the cutoff.

**Edge cases**

- Administrator cannot use the role exception on or before the cutoff.

**Evidence** [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L770–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L770-L775) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_cancellation_post_account_freezing_date`

---

<a id="e-acc-pinv-je-369"></a>

### E-ACC-PINV-JE-369 · Advance Taxes and Charges record identity

`data-model` · trigger `metadata` · applies to Advance Taxes and Charges · confidence high

Advance Taxes and Charges is a child table without independent permission rows. No explicit naming pattern is defined here.

**Conditions**

- Advance Taxes and Charges is a child table without independent permission rows.

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L1-L8) `<module>`; [advance_taxes_and_charges.json L218–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L218-L232) `<module>`

---

<a id="e-acc-pinv-je-370"></a>

### E-ACC-PINV-JE-370 · Advance Taxes and Charges · charge type

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `charge_type` (Select, choices blank, Actual, On Paid Amount, On Previous Row Amount, On Previous Row Total, required).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L35–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L35-L45) `<module>`

---

<a id="e-acc-pinv-je-371"></a>

### E-ACC-PINV-JE-371 · Advance Taxes and Charges · row id

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `row_id` (Data). Display this field when `charge_type` uses the previous row amount or previous row total.

**Conditions**

- Display this field when `charge_type` uses the previous row amount or previous row total.

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L46-L53) `<module>`

---

<a id="e-acc-pinv-je-372"></a>

### E-ACC-PINV-JE-372 · Advance Taxes and Charges · cost center

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `cost_center` (Link, target Cost Center, default from Company).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L86–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L86-L94) `<module>`

---

<a id="e-acc-pinv-je-373"></a>

### E-ACC-PINV-JE-373 · Advance Taxes and Charges · add deduct tax

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `add_deduct_tax` (Select, choices Add, Deduct, required).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L162-L168) `<module>`

---

<a id="e-acc-pinv-je-374"></a>

### E-ACC-PINV-JE-374 · Advance Taxes and Charges · included in paid amount

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `included_in_paid_amount` (Check, default 0).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L169–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L169-L174) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-375"></a>

### E-ACC-PINV-JE-375 · Advance Taxes and Charges · currency

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `currency` (Link, target Currency, read-only, fetched from `account_head`.`account_currency`).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L175–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L175-L182) `<module>`

---

<a id="e-acc-pinv-je-376"></a>

### E-ACC-PINV-JE-376 · Advance Taxes and Charges · set by item tax template

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `set_by_item_tax_template` (Check, read-only, hidden, default 0).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L201-L210) `<module>`

---

<a id="e-acc-pinv-je-377"></a>

### E-ACC-PINV-JE-377 · Advance Taxes and Charges · is tax withholding account

`data-model` · trigger `client` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges form defines `is_tax_withholding_account` (Check, read-only, default 0).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L211-L217) `<module>`

---

<a id="e-acc-pinv-je-378"></a>

### E-ACC-PINV-JE-378 · Advance Taxes and Charges · account head fields

`data-model` · trigger `metadata` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges schema specifies these fields and their constraints. It includes `account_head` (Link, target Account, required), `description` (Small Text, required), `project` (Link, target Project, allowed on submitted records), `rate` (Float), `tax_amount` (Currency, currency from currency), `total` (Currency, currency from currency, read-only).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L54–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L54-L139) `<module>`

---

<a id="e-acc-pinv-je-379"></a>

### E-ACC-PINV-JE-379 · Advance Taxes and Charges · base tax amount fields

`data-model` · trigger `metadata` · applies to Advance Taxes and Charges · confidence high

The Advance Taxes and Charges schema specifies these fields and their constraints. It includes `base_tax_amount` (Currency, currency from company `default_currency`, read-only), `base_total` (Currency, currency from company `default_currency`, read-only), `net_amount` (Currency, currency from currency, read-only), `base_net_amount` (Currency, currency from company `default_currency`, read-only).

**Evidence** [advance_taxes_and_charges.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.py#L9-L9) `<module>`; [advance_taxes_and_charges.json L144–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L144-L200) `<module>`

---

<a id="e-acc-pinv-je-380"></a>

### E-ACC-PINV-JE-380 · Discounted Invoice record identity

`data-model` · trigger `metadata` · applies to Discounted Invoice · confidence high

Discounted Invoice is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables change tracking, quick entry.

**Conditions**

- Discounted Invoice is a child table without independent permission rows.

**Evidence** [discounted_invoice.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.py#L9-L9) `<module>`; [discounted_invoice.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L1-L7) `<module>`; [discounted_invoice.json L63–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L63-L77) `<module>`

---

<a id="e-acc-pinv-je-381"></a>

### E-ACC-PINV-JE-381 · Discounted Invoice · customer

`data-model` · trigger `client` · applies to Discounted Invoice · confidence high

The Discounted Invoice form defines `customer` (Link, target Customer, read-only, fetched from `sales_invoice`.customer).

**Evidence** [discounted_invoice.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.py#L9-L9) `<module>`; [discounted_invoice.json L25–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L25-L33) `<module>`

---

<a id="e-acc-pinv-je-382"></a>

### E-ACC-PINV-JE-382 · Discounted Invoice · posting date

`data-model` · trigger `client` · applies to Discounted Invoice · confidence high

The Discounted Invoice form defines `posting_date` (Date, read-only, fetched from `sales_invoice`.`posting_date`).

**Evidence** [discounted_invoice.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.py#L9-L9) `<module>`; [discounted_invoice.json L34–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L34-L41) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-383"></a>

### E-ACC-PINV-JE-383 · Discounted Invoice · outstanding amount

`data-model` · trigger `client` · applies to Discounted Invoice · confidence high

The Discounted Invoice form defines `outstanding_amount` (Currency, currency from company `default_currency`, fetched from `sales_invoice`.`outstanding_amount` only when empty).

**Evidence** [discounted_invoice.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.py#L9-L9) `<module>`; [discounted_invoice.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L42-L50) `<module>`

---

<a id="e-acc-pinv-je-384"></a>

### E-ACC-PINV-JE-384 · Discounted Invoice · debit to

`data-model` · trigger `client` · applies to Discounted Invoice · confidence high

The Discounted Invoice form defines `debit_to` (Link, target Account, read-only, fetched from `sales_invoice`.`debit_to`).

**Evidence** [discounted_invoice.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.py#L9-L9) `<module>`; [discounted_invoice.json L55–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L55-L62) `<module>`

---

<a id="e-acc-pinv-je-385"></a>

### E-ACC-PINV-JE-385 · Discounted Invoice · sales invoice fields

`data-model` · trigger `metadata` · applies to Discounted Invoice · confidence high

The Discounted Invoice schema specifies these fields and their constraints. It includes `sales_invoice` (Link, target Sales Invoice, required).

**Evidence** [discounted_invoice.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.py#L9-L9) `<module>`; [discounted_invoice.json L16–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/discounted_invoice/discounted_invoice.json#L16-L24) `<module>`

---

<a id="e-acc-pinv-je-386"></a>

### E-ACC-PINV-JE-386 · Exchange Rate Revaluation record identity

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation · confidence high

Exchange Rate Revaluation is a submittable transaction. Assign names with the series ACC-ERR-.YYYY.-.#####. Metadata enables imports, change tracking. The form grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write at the default permission level to System Manager, Accounts Manager, Accounts User.

**Conditions**

- Assign names with the series ACC-ERR-.YYYY.-.#####.

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L1-L11) `<module>`; [exchange_rate_revaluation.json L111–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L111-L172) `<module>`; [exchange_rate_revaluation.json L121–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L121-L172) `<module>`

---

<a id="e-acc-pinv-je-387"></a>

### E-ACC-PINV-JE-387 · Exchange Rate Revaluation access for System Manager, Accounts Manager, Accounts User

`permission` · trigger `metadata` · applies to Exchange Rate Revaluation · confidence high

The Exchange Rate Revaluation permission table grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write at the default permission level to System Manager, Accounts Manager, Accounts User.

**Conditions**

- The applicable role is System Manager or Accounts Manager or Accounts User.

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L121–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L121-L172) `<module>`

---

<a id="e-acc-pinv-je-388"></a>

### E-ACC-PINV-JE-388 · Exchange Rate Revaluation · posting date

`data-model` · trigger `client` · applies to Exchange Rate Revaluation · confidence high

The Exchange Rate Revaluation form defines `posting_date` (Date, required, default Today).

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L27–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L27-L34) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-389"></a>

### E-ACC-PINV-JE-389 · Exchange Rate Revaluation · rounding loss allowance

`data-model` · trigger `client` · applies to Exchange Rate Revaluation · confidence high

The Exchange Rate Revaluation form defines `rounding_loss_allowance` (Float, precision 9, default 0.05). The server accepts values from zero inclusive to one exclusive. Round each currency balance before comparing its magnitude to this allowance. Clear each side at or below the threshold and flag the account if either side is then zero.

**Conditions**

- The threshold applies independently to each rounded balance.

**Refused when**

- An allowance below zero or at least one must be brought into range.

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L103-L110) `<module>`; [exchange_rate_revaluation.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L46-L48) `ExchangeRateRevaluation.validate_rounding_loss_allowance`; [exchange_rate_revaluation.py L257–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L257-L270) `ExchangeRateRevaluation.get_account_balance_from_gle`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-390"></a>

### E-ACC-PINV-JE-390 · Exchange Rate Revaluation · company fields

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation · confidence high

The Exchange Rate Revaluation schema specifies these fields and their constraints. It includes `company` (Link, target Company, required), `get_entries` (Button), `accounts` (Table, target Exchange Rate Revaluation Account, required, excluded from copying), `amended_from` (Link, target Exchange Rate Revaluation, read-only, excluded from copying), `gain_loss_unbooked` (Currency, currency from company `default_currency`, read-only), `gain_loss_booked` (Currency, currency from company `default_currency`, read-only).

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L39–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L39-L91) `<module>`

---

<a id="e-acc-pinv-je-391"></a>

### E-ACC-PINV-JE-391 · Exchange Rate Revaluation · total gain loss fields

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation · confidence high

The Exchange Rate Revaluation schema specifies these fields and their constraints. It includes `total_gain_loss` (Currency, currency from company `default_currency`, read-only).

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L92-L98) `<module>`

---

<a id="e-acc-pinv-je-392"></a>

### E-ACC-PINV-JE-392 · Exchange Rate Revaluation Account record identity

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation Account · confidence high

Exchange Rate Revaluation Account is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables change tracking, quick entry.

**Conditions**

- Exchange Rate Revaluation Account is a child table without independent permission rows.

**Evidence** [exchange_rate_revaluation_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.py#L8-L8) `<module>`; [exchange_rate_revaluation_account.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.json#L1-L7) `<module>`; [exchange_rate_revaluation_account.json L149–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.json#L149-L163) `<module>`

---

<a id="e-acc-pinv-je-393"></a>

### E-ACC-PINV-JE-393 · Exchange Rate Revaluation Account · zero balance

`data-model` · trigger `client` · applies to Exchange Rate Revaluation Account · confidence high

The Exchange Rate Revaluation Account form defines `zero_balance` (Check, default 0).

**Evidence** [exchange_rate_revaluation_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.py#L8-L8) `<module>`; [exchange_rate_revaluation_account.json L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.json#L115-L121) `<module>`

---

<a id="e-acc-pinv-je-394"></a>

### E-ACC-PINV-JE-394 · Exchange Rate Revaluation Account · account fields

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation Account · confidence high

The Exchange Rate Revaluation Account schema specifies these fields and their constraints. It includes `account` (Link, target Account, required), `party_type` (Link, target DocType), `party` (Dynamic Link, target determined by `party_type`), `account_currency` (Link, target Currency, read-only), `balance_in_account_currency` (Currency, currency from `account_currency`, read-only), `current_exchange_rate` (Float, read-only, precision 9).

**Evidence** [exchange_rate_revaluation_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.py#L8-L8) `<module>`; [exchange_rate_revaluation_account.json L30–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.json#L30-L78) `<module>`

---

<a id="e-acc-pinv-je-395"></a>

### E-ACC-PINV-JE-395 · Exchange Rate Revaluation Account · balance in base currency fields

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation Account · confidence high

The Exchange Rate Revaluation Account schema specifies these fields and their constraints. It includes `balance_in_base_currency` (Currency, currency from company `default_currency`, read-only), `new_exchange_rate` (Float, required, precision 9), `new_balance_in_base_currency` (Currency, currency from company `default_currency`, read-only), `gain_loss` (Currency, currency from company `default_currency`, read-only), `new_balance_in_account_currency` (Currency, currency from `account_currency`, read-only).

**Evidence** [exchange_rate_revaluation_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.py#L8-L8) `<module>`; [exchange_rate_revaluation_account.json L79–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.json#L79-L128) `<module>`

---

<a id="e-acc-pinv-je-396"></a>

### E-ACC-PINV-JE-396 · Invoice Discounting record identity

`data-model` · trigger `metadata` · applies to Invoice Discounting · confidence high

Invoice Discounting is a submittable transaction. Assign names with the series ACC-INV-DISC-.YYYY.-.#####. Metadata enables imports, bulk edits, change tracking. The form grants amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- Assign names with the series ACC-INV-DISC-.YYYY.-.#####.

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L1-L12) `<module>`; [invoice_discounting.json L173–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L173-L205) `<module>`; [invoice_discounting.json L182–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L182-L205) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-397"></a>

### E-ACC-PINV-JE-397 · Invoice Discounting access for Accounts Manager

`permission` · trigger `metadata` · applies to Invoice Discounting · confidence high

The Invoice Discounting permission table grants amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- The applicable role is Accounts Manager.

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L182–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L182-L205) `<module>`

---

<a id="e-acc-pinv-je-398"></a>

### E-ACC-PINV-JE-398 · Invoice Discounting · posting date

`data-model` · trigger `client` · applies to Invoice Discounting · confidence high

The Invoice Discounting form defines `posting_date` (Date, required, default Today).

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L37-L44) `<module>`

---

<a id="e-acc-pinv-je-399"></a>

### E-ACC-PINV-JE-399 · Invoice Discounting · status

`data-model` · trigger `client` · applies to Invoice Discounting · confidence high

The Invoice Discounting form defines `status` (Select, choices Draft, Sanctioned, Disbursed, Settled, Cancelled, read-only, excluded from copying).

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L66–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L66-L73) `<module>`

---

<a id="e-acc-pinv-je-400"></a>

### E-ACC-PINV-JE-400 · Invoice Discounting · loan start date fields

`data-model` · trigger `metadata` · applies to Invoice Discounting · confidence high

The Invoice Discounting schema specifies these fields and their constraints. It includes `loan_start_date` (Date), `loan_period` (Int), `loan_end_date` (Date, read-only, excluded from copying), `company` (Link, target Company, required), `invoices` (Table, target Discounted Invoice, required), `total_amount` (Currency, currency from company `default_currency`, read-only).

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L45–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L45-L103) `<module>`

---

<a id="e-acc-pinv-je-401"></a>

### E-ACC-PINV-JE-401 · Invoice Discounting · bank charges fields

`data-model` · trigger `metadata` · applies to Invoice Discounting · confidence high

The Invoice Discounting schema specifies these fields and their constraints. It includes `bank_charges` (Currency, currency from company `default_currency`), `short_term_loan` (Link, target Account, required), `bank_account` (Link, target Account, required), `bank_charges_account` (Link, target Account, required), `accounts_receivable_credit` (Link, target Account, required), `accounts_receivable_discounted` (Link, target Account, required).

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L108–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L108-L156) `<module>`

---

<a id="e-acc-pinv-je-402"></a>

### E-ACC-PINV-JE-402 · Invoice Discounting · accounts receivable unpaid fields

`data-model` · trigger `metadata` · applies to Invoice Discounting · confidence high

The Invoice Discounting schema specifies these fields and their constraints. It includes `accounts_receivable_unpaid` (Link, target Account, required), `amended_from` (Link, target Invoice Discounting, read-only, excluded from copying).

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L157-L172) `<module>`

---

<a id="e-acc-pinv-je-403"></a>

### E-ACC-PINV-JE-403 · Journal Entry record identity

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

Journal Entry is a submittable transaction. Use the selected `naming_series` for the record name. Metadata enables imports, automatic repetition, change tracking. The form grants amend, cancel, create, delete, email, print, read, report, share, submit, write at the default permission level to Accounts User. The form grants amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write at the default permission level to Accounts Manager. The form grants email, print, read, report at the default permission level to Auditor. The display title comes from `title`.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L1-L13) `<module>`; [journal_entry.json L683–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L683-L737) `<module>`; [journal_entry.json L690–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L690-L737) `<module>`; [journal_entry.json L673–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L673-L673) `<module>`

---

<a id="e-acc-pinv-je-404"></a>

### E-ACC-PINV-JE-404 · Journal Entry access for Accounts User

`permission` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry permission table grants amend, cancel, create, delete, email, print, read, report, share, submit, write at the default permission level to Accounts User.

**Conditions**

- The applicable role is Accounts User.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L690–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L690-L737) `<module>`

---

<a id="e-acc-pinv-je-405"></a>

### E-ACC-PINV-JE-405 · Journal Entry access for Accounts Manager

`permission` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry permission table grants amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- The applicable role is Accounts Manager.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L690–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L690-L737) `<module>`

---

<a id="e-acc-pinv-je-406"></a>

### E-ACC-PINV-JE-406 · Journal Entry access for Auditor

`permission` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry permission table grants email, print, read, report at the default permission level to Auditor.

**Conditions**

- The applicable role is Auditor.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L690–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L690-L737) `<module>`

---

<a id="e-acc-pinv-je-407"></a>

### E-ACC-PINV-JE-407 · Journal Entry · voucher type

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `voucher_type` (Select, choices Journal Entry, Inter Company Journal Entry, Bank Entry, Cash Entry, Credit Card Entry, Debit Note, Credit Note, Contra Entry, Excise Entry, Write Off Entry, Opening Entry, Depreciation Entry, Asset Disposal, Periodic Accounting Entry, Exchange Rate Revaluation, Exchange Gain Or Loss, Deferred Revenue, Deferred Expense, required, default Journal Entry).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L104–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L104-L115) `<module>`

---

<a id="e-acc-pinv-je-408"></a>

### E-ACC-PINV-JE-408 · Journal Entry · naming series

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `naming_series` (Select, choices ACC-JV-.YYYY.-, required, excluded from copying, set once).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L116–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L116-L127) `<module>`

---

<a id="e-acc-pinv-je-409"></a>

### E-ACC-PINV-JE-409 · Journal Entry · cheque no

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `cheque_no` (Data, excluded from copying). Require this field when `voucher_type` is Bank Entry.

**Conditions**

- Require this field when `voucher_type` is Bank Entry.

**Refused when**

- The form requires `cheque_no` when `voucher_type` is Bank Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L185–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L185-L196) `<module>`

---

<a id="e-acc-pinv-je-410"></a>

### E-ACC-PINV-JE-410 · Journal Entry · cheque date

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `cheque_date` (Date, excluded from copying). Require this field when `voucher_type` is Bank Entry.

**Conditions**

- Require this field when `voucher_type` is Bank Entry.

**Refused when**

- The form requires `cheque_date` when `voucher_type` is Bank Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L197–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L197-L207) `<module>`

---

<a id="e-acc-pinv-je-411"></a>

### E-ACC-PINV-JE-411 · Journal Entry · difference

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `difference` (Currency, currency from company `default_currency`, read-only, excluded from copying). Display this field when difference is set.

**Conditions**

- Display this field when difference is set.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L241–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L241-L252) `<module>`

---

<a id="e-acc-pinv-je-412"></a>

### E-ACC-PINV-JE-412 · Journal Entry · get balance

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `get_balance` (Button). Display this field when difference is set.

**Conditions**

- Display this field when difference is set.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L253–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L253-L259) `<module>`

---

<a id="e-acc-pinv-je-413"></a>

### E-ACC-PINV-JE-413 · Journal Entry · multi currency

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `multi_currency` (Check, default 0).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L260–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L260-L266) `<module>`

---

<a id="e-acc-pinv-je-414"></a>

### E-ACC-PINV-JE-414 · Journal Entry · remark

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `remark` (Small Text, excluded from copying). Lock this field when `custom_remark` is unset.

**Conditions**

- Lock this field when `custom_remark` is unset.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L317–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L317-L327) `<module>`

---

<a id="e-acc-pinv-je-415"></a>

### E-ACC-PINV-JE-415 · Journal Entry · inter company journal entry reference

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `inter_company_journal_entry_reference` (Link, target Journal Entry, read-only). Display this field when `voucher_type` is Inter Company Journal Entry.

**Conditions**

- Display this field when `voucher_type` is Inter Company Journal Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L328–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L328-L335) `<module>`

---

<a id="e-acc-pinv-je-416"></a>

### E-ACC-PINV-JE-416 · Journal Entry · write off

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `write_off` (Section Break). Display this section when `voucher_type` is Write Off Entry.

**Conditions**

- Display this section when `voucher_type` is Write Off Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L363–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L363-L369) `<module>`

---

<a id="e-acc-pinv-je-417"></a>

### E-ACC-PINV-JE-417 · Journal Entry · write off based on

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `write_off_based_on` (Select, choices Accounts Receivable, Accounts Payable, default Accounts Receivable). Display this field when `voucher_type` is Write Off Entry.

**Conditions**

- Display this field when `voucher_type` is Write Off Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L370–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L370-L379) `<module>`

---

<a id="e-acc-pinv-je-418"></a>

### E-ACC-PINV-JE-418 · Journal Entry · get outstanding invoices

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `get_outstanding_invoices` (Button, target `get_outstanding_invoices`). Display this field when `voucher_type` is Write Off Entry.

**Conditions**

- Display this field when `voucher_type` is Write Off Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L380–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L380-L387) `<module>`

---

<a id="e-acc-pinv-je-419"></a>

### E-ACC-PINV-JE-419 · Journal Entry · write off amount

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `write_off_amount` (Currency, currency from company `default_currency`). Display this field when `voucher_type` is Write Off Entry.

**Conditions**

- Display this field when `voucher_type` is Write Off Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L392–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L392-L400) `<module>`

---

<a id="e-acc-pinv-je-420"></a>

### E-ACC-PINV-JE-420 · Journal Entry · is opening

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `is_opening` (Select, choices No, Yes, default No).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L467–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L467-L478) `<module>`

---

<a id="e-acc-pinv-je-421"></a>

### E-ACC-PINV-JE-421 · Journal Entry · stock entry

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `stock_entry` (Link, target Stock Entry, read-only). Display this field when `voucher_type` is Credit Note or Debit Note.

**Conditions**

- Display this field when `voucher_type` is Credit Note or Debit Note.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L479–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L479-L486) `<module>`

---

<a id="e-acc-pinv-je-422"></a>

### E-ACC-PINV-JE-422 · Journal Entry · tax withholding category

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `tax_withholding_category` (Link, target Tax Withholding Category). Display this field when `apply_tds` is set. Require this field when `apply_tds` is set.

**Conditions**

- Display this field when `apply_tds` is set.
- Require this field when `apply_tds` is set.

**Refused when**

- The form requires `tax_withholding_category` when `apply_tds` is set.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L518–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L518-L525) `<module>`

---

<a id="e-acc-pinv-je-423"></a>

### E-ACC-PINV-JE-423 · Journal Entry · apply tds

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `apply_tds` (Check, default 0). Display this field when `voucher_type` is Credit Note or Debit Note.

**Conditions**

- Display this field when `voucher_type` is Credit Note or Debit Note.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L526–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L526-L532) `<module>`

---

<a id="e-acc-pinv-je-424"></a>

### E-ACC-PINV-JE-424 · Journal Entry · reversal of

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `reversal_of` (Link, target Journal Entry, read-only). Display this field when docstatus is set.

**Conditions**

- Display this field when docstatus is set.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L533–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L533-L540) `<module>`

---

<a id="e-acc-pinv-je-425"></a>

### E-ACC-PINV-JE-425 · Journal Entry · is system generated

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `is_system_generated` (Check, read-only, excluded from copying, default 0). Display this field when `is_system_generated` is 1.

**Conditions**

- Display this field when `is_system_generated` is 1.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L548–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L548-L556) `<module>`

---

<a id="e-acc-pinv-je-426"></a>

### E-ACC-PINV-JE-426 · Journal Entry · periodic entry difference account

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `periodic_entry_difference_account` (Link, target Account). Display this field when `voucher_type` is Periodic Accounting Entry. Require this field when `voucher_type` is Periodic Accounting Entry.

**Conditions**

- Display this field when `voucher_type` is Periodic Accounting Entry.
- Require this field when `voucher_type` is Periodic Accounting Entry.

**Refused when**

- The form requires `periodic_entry_difference_account` when `voucher_type` is Periodic Accounting Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L557–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L557-L564) `<module>`

---

<a id="e-acc-pinv-je-427"></a>

### E-ACC-PINV-JE-427 · Journal Entry · section break tcvw

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `section_break_tcvw` (Section Break). Display this section when `voucher_type` is Periodic Accounting Entry.

**Conditions**

- Display this section when `voucher_type` is Periodic Accounting Entry.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L565–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L565-L570) `<module>`

---

<a id="e-acc-pinv-je-428"></a>

### E-ACC-PINV-JE-428 · Journal Entry · for all stock asset accounts

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `for_all_stock_asset_accounts` (Check, default 1).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L571-L576) `<module>`

---

<a id="e-acc-pinv-je-429"></a>

### E-ACC-PINV-JE-429 · Journal Entry · stock asset account

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `stock_asset_account` (Link, target Account). Display this field when `for_all_stock_asset_accounts` is 0.

**Conditions**

- Display this field when `for_all_stock_asset_accounts` is 0.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L577–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L577-L583) `<module>`

---

<a id="e-acc-pinv-je-430"></a>

### E-ACC-PINV-JE-430 · Journal Entry · party not required

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `party_not_required` (Check, hidden, excluded from copying, default 0).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L593–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L593-L600) `<module>`

---

<a id="e-acc-pinv-je-431"></a>

### E-ACC-PINV-JE-431 · Journal Entry · section tax withholding entry

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `section_tax_withholding_entry` (Section Break). Display this section when `apply_tds` is set. Apply the collapse condition to this section when `apply_tds` is set and docstatus is 0.

**Conditions**

- Display this section when `apply_tds` is set.
- Apply the collapse condition to this section when `apply_tds` is set and docstatus is 0.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L601–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L601-L606) `<module>`

---

<a id="e-acc-pinv-je-432"></a>

### E-ACC-PINV-JE-432 · Journal Entry · ignore tax withholding threshold

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `ignore_tax_withholding_threshold` (Check, default 0).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L613-L618) `<module>`

---

<a id="e-acc-pinv-je-433"></a>

### E-ACC-PINV-JE-433 · Journal Entry · override tax withholding entries

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `override_tax_withholding_entries` (Check, default 0).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L619–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L619-L624) `<module>`

---

<a id="e-acc-pinv-je-434"></a>

### E-ACC-PINV-JE-434 · Journal Entry · tax withholding entries

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `tax_withholding_entries` (Table, target Tax Withholding Entry). Lock this field when `override_tax_withholding_entries` is unset.

**Conditions**

- Lock this field when `override_tax_withholding_entries` is unset.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L625–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L625-L631) `<module>`

---

<a id="e-acc-pinv-je-435"></a>

### E-ACC-PINV-JE-435 · Journal Entry · tax withholding tab

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `tax_withholding_tab` (Tab Break). Display this section when `apply_tds` is set.

**Conditions**

- Display this section when `apply_tds` is set.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L653–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L653-L658) `<module>`

---

<a id="e-acc-pinv-je-436"></a>

### E-ACC-PINV-JE-436 · Journal Entry · custom remark

`data-model` · trigger `client` · applies to Journal Entry · confidence high

The Journal Entry form defines `custom_remark` (Check, default 0).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L664–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L664-L669) `<module>`

---

<a id="e-acc-pinv-je-437"></a>

### E-ACC-PINV-JE-437 · Journal Entry · title fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `title` (Data, hidden, excluded from copying, allowed on submitted records), `posting_date` (Date, required, excluded from copying), `company` (Link, target Company, required, remembers last selection), `finance_book` (Link, target Finance Book, read-only), `accounts` (Table, target Journal Entry Account, required), `user_remark` (Small Text, hidden, excluded from copying).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L95–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L95-L217) `<module>`

---

<a id="e-acc-pinv-je-438"></a>

### E-ACC-PINV-JE-438 · Journal Entry · total debit fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `total_debit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `total_credit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `total_amount_currency` (Link, target Currency, read-only, hidden, excluded from copying), `total_amount` (Currency, currency from `total_amount_currency`, read-only, hidden, excluded from copying), `total_amount_in_words` (Data, read-only, hidden, excluded from copying), `clearance_date` (Date, read-only, excluded from copying).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L218–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L218-L316) `<module>`

---

<a id="e-acc-pinv-je-439"></a>

### E-ACC-PINV-JE-439 · Journal Entry · bill no fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `bill_no` (Data), `bill_date` (Date), `due_date` (Date), `pay_to_recd_from` (Data, excluded from copying, allowed on submitted records), `letter_head` (Link, target Letter Head, allowed on submitted records), `select_print_heading` (Link, target Print Heading, excluded from copying, allowed on submitted records).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L340–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L340-L437) `<module>`

---

<a id="e-acc-pinv-je-440"></a>

### E-ACC-PINV-JE-440 · Journal Entry · mode of payment fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `mode_of_payment` (Link, target Mode of Payment), `payment_order` (Link, target Payment Order, read-only, excluded from copying), `auto_repeat` (Link, target Auto Repeat, read-only, excluded from copying, allowed on submitted records), `amended_from` (Link, target Journal Entry, read-only, excluded from copying, ignores user permissions), `from_template` (Link, target Journal Entry Template, excluded from copying), `process_deferred_accounting` (Link, target Process Deferred Accounting, read-only).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L446–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L446-L547) `<module>`

---

<a id="e-acc-pinv-je-441"></a>

### E-ACC-PINV-JE-441 · Journal Entry · get balance for periodic accounting fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `get_balance_for_periodic_accounting` (Button), `tax_withholding_group` (Link, target Tax Withholding Group).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L588–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L588-L612) `<module>`

---

<a id="e-acc-pinv-je-442"></a>

### E-ACC-PINV-JE-442 · Journal Entry Account record identity

`data-model` · trigger `metadata` · applies to Journal Entry Account · confidence high

Journal Entry Account is a child table without independent permission rows. The framework assigns a random name. Metadata enables bulk edits, change tracking.

**Conditions**

- Journal Entry Account is a child table without independent permission rows.

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L1-L10) `<module>`; [journal_entry_account.json L296–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L296-L312) `<module>`

---

<a id="e-acc-pinv-je-443"></a>

### E-ACC-PINV-JE-443 · Journal Entry Account · cost center

`data-model` · trigger `client` · applies to Journal Entry Account · confidence high

The Journal Entry Account form defines `cost_center` (Link, target Cost Center, allowed on submitted records, default from Company).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L67–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L67-L80) `<module>`

---

<a id="e-acc-pinv-je-444"></a>

### E-ACC-PINV-JE-444 · Journal Entry Account · reference type

`data-model` · trigger `client` · applies to Journal Entry Account · confidence high

The Journal Entry Account form defines `reference_type` (Select, choices blank, Sales Invoice, Purchase Invoice, Journal Entry, Sales Order, Purchase Order, Expense Claim, Asset, Loan, Payroll Entry, Employee Advance, Exchange Rate Revaluation, Invoice Discounting, Fees, Full and Final Statement, Payment Entry, Bank Transaction, excluded from copying).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L187-L194) `<module>`

---

<a id="e-acc-pinv-je-445"></a>

### E-ACC-PINV-JE-445 · Journal Entry Account · reference due date

`data-model` · trigger `client` · applies to Journal Entry Account · confidence high

The journal account reference due date is excluded from copies. The display condition passes the reference type string as the collection to `in_list` and the array containing Expense Claim, Asset, Employee Loan, Employee Advance and Bank Transaction as the search value. For ordinary select values the string does not contain the entire comma-joined array, so every populated choice passes, even the individually named types.

**Conditions**

- The `reference_type` is populated and lacks the joined search string.

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L203–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L203-L209) `<module>`; [number_format.js L283–285](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L283-L285) `<module>`

---

<a id="e-acc-pinv-je-446"></a>

### E-ACC-PINV-JE-446 · Journal Entry Account · is advance

`data-model` · trigger `client` · applies to Journal Entry Account · confidence high

The Journal Entry Account form defines `is_advance` (Select, choices No, Yes, excluded from copying).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L221–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L221-L230) `<module>`

---

<a id="e-acc-pinv-je-447"></a>

### E-ACC-PINV-JE-447 · Journal Entry Account · is tax withholding account

`data-model` · trigger `client` · applies to Journal Entry Account · confidence high

The Journal Entry Account form defines `is_tax_withholding_account` (Check, read-only, default 0).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L289–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L289-L295) `<module>`

---

<a id="e-acc-pinv-je-448"></a>

### E-ACC-PINV-JE-448 · Journal Entry Account · account fields

`data-model` · trigger `metadata` · applies to Journal Entry Account · confidence high

The Journal Entry Account schema specifies these fields and their constraints. It includes `account` (Link, target Account, required), `account_type` (Data, hidden), `party_type` (Link, target DocType), `party` (Dynamic Link, target determined by `party_type`), `account_currency` (Link, target Currency, read-only), `exchange_rate` (Float, precision 9).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L45–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L45-L126) `<module>`

---

<a id="e-acc-pinv-je-449"></a>

### E-ACC-PINV-JE-449 · Journal Entry Account · debit in account currency fields

`data-model` · trigger `metadata` · applies to Journal Entry Account · confidence high

The Journal Entry Account schema specifies these fields and their constraints. It includes `debit_in_account_currency` (Currency, currency from `account_currency`), `debit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `credit_in_account_currency` (Currency, currency from `account_currency`), `credit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `reference_name` (Dynamic Link, target determined by `reference_type`, excluded from copying), `project` (Link, target Project, allowed on submitted records).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L132–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L132-L216) `<module>`

---

<a id="e-acc-pinv-je-450"></a>

### E-ACC-PINV-JE-450 · Journal Entry Account · user remark fields

`data-model` · trigger `metadata` · applies to Journal Entry Account · confidence high

The Journal Entry Account schema specifies these fields and their constraints. It includes `user_remark` (Small Text, excluded from copying), `against_account` (Text, hidden, excluded from copying), `bank_account` (Link, target Bank Account), `reference_detail_no` (Data, hidden, excluded from copying), `advance_voucher_type` (Link, target DocType, read-only, excluded from copying), `advance_voucher_no` (Dynamic Link, target determined by `advance_voucher_type`, read-only, excluded from copying).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L231–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L231-L288) `<module>`

---

<a id="e-acc-pinv-je-451"></a>

### E-ACC-PINV-JE-451 · Journal Entry Template record identity

`data-model` · trigger `metadata` · applies to Journal Entry Template · confidence high

Journal Entry Template is a standalone record without submission. Use the value of `template_title` as the record name. Metadata enables change tracking. The form grants create, delete, email, export, print, read, report, share, write at the default permission level to Accounts User, Accounts Manager. The form grants email, export, print, read, report, share at the default permission level to Auditor.

**Conditions**

- Journal Entry Template is a standalone record without submission.

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L1-L11) `<module>`; [journal_entry_template.json L89–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L89-L138) `<module>`; [journal_entry_template.json L97–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L97-L138) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-452"></a>

### E-ACC-PINV-JE-452 · Journal Entry Template access for Accounts User, Accounts Manager

`permission` · trigger `metadata` · applies to Journal Entry Template · confidence high

The Journal Entry Template permission table grants create, delete, email, export, print, read, report, share, write at the default permission level to Accounts User, Accounts Manager.

**Conditions**

- The applicable role is Accounts User or Accounts Manager.

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L97–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L97-L138) `<module>`

---

<a id="e-acc-pinv-je-453"></a>

### E-ACC-PINV-JE-453 · Journal Entry Template access for Auditor

`permission` · trigger `metadata` · applies to Journal Entry Template · confidence high

The Journal Entry Template permission table grants email, export, print, read, report, share at the default permission level to Auditor.

**Conditions**

- The applicable role is Auditor.

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L97–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L97-L138) `<module>`

---

<a id="e-acc-pinv-je-454"></a>

### E-ACC-PINV-JE-454 · Journal Entry Template · voucher type

`data-model` · trigger `client` · applies to Journal Entry Template · confidence high

The Journal Entry Template form defines `voucher_type` (Select, choices Journal Entry, Inter Company Journal Entry, Bank Entry, Cash Entry, Credit Card Entry, Debit Note, Credit Note, Contra Entry, Excise Entry, Write Off Entry, Opening Entry, Depreciation Entry, Exchange Rate Revaluation, required).

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L28–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L28-L35) `<module>`

---

<a id="e-acc-pinv-je-455"></a>

### E-ACC-PINV-JE-455 · Journal Entry Template · is opening

`data-model` · trigger `client` · applies to Journal Entry Template · confidence high

The Journal Entry Template form defines `is_opening` (Select, choices No, Yes, default No).

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L50–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L50-L56) `<module>`

---

<a id="e-acc-pinv-je-456"></a>

### E-ACC-PINV-JE-456 · Journal Entry Template · naming series

`data-model` · trigger `client` · applies to Journal Entry Template · confidence high

The Journal Entry Template form defines `naming_series` (Select, required, excluded from copying, set once).

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L63-L71) `<module>`

---

<a id="e-acc-pinv-je-457"></a>

### E-ACC-PINV-JE-457 · Journal Entry Template · multi currency

`data-model` · trigger `client` · applies to Journal Entry Template · confidence high

The Journal Entry Template form defines `multi_currency` (Check, default 0).

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L83-L88) `<module>`

---

<a id="e-acc-pinv-je-458"></a>

### E-ACC-PINV-JE-458 · Journal Entry Template · company fields

`data-model` · trigger `metadata` · applies to Journal Entry Template · confidence high

The Journal Entry Template schema specifies these fields and their constraints. It includes `company` (Link, target Company, required, remembers last selection), `accounts` (Table, target Journal Entry Template Account), `template_title` (Data, required, unique).

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L36–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L36-L78) `<module>`

---

<a id="e-acc-pinv-je-459"></a>

### E-ACC-PINV-JE-459 · Journal Entry Template Account record identity

`data-model` · trigger `metadata` · applies to Journal Entry Template Account · confidence high

Journal Entry Template Account is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables change tracking.

**Conditions**

- Journal Entry Template Account is a child table without independent permission rows.

**Evidence** [journal_entry_template_account.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.py#L9-L9) `<module>`; [journal_entry_template_account.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.json#L1-L7) `<module>`; [journal_entry_template_account.json L61–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.json#L61-L75) `<module>`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-460"></a>

### E-ACC-PINV-JE-460 · Journal Entry Template Account · account fields

`data-model` · trigger `metadata` · applies to Journal Entry Template Account · confidence high

The Journal Entry Template Account schema specifies these fields and their constraints. It includes `account` (Link, target Account, required), `party_type` (Link, target DocType), `party` (Dynamic Link, target determined by `party_type`), `cost_center` (Link, target Cost Center), `project` (Link, target Project).

**Evidence** [journal_entry_template_account.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.py#L9-L9) `<module>`; [journal_entry_template_account.json L17–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.json#L17-L56) `<module>`

---

<a id="e-acc-pinv-je-461"></a>

### E-ACC-PINV-JE-461 · Opening Invoice Creation Tool record identity

`data-model` · trigger `metadata` · applies to Opening Invoice Creation Tool · confidence high

Opening Invoice Creation Tool is a singleton without submission. No explicit naming pattern is defined here. Metadata enables change tracking, quick entry, copying. The form grants create, email, print, read, share, write at the default permission level to System Manager.

**Conditions**

- Opening Invoice Creation Tool is a singleton without submission.

**Evidence** [opening_invoice_creation_tool.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L22-L22) `<module>`; [opening_invoice_creation_tool.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L1-L9) `<module>`; [opening_invoice_creation_tool.json L89–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L89-L116) `<module>`; [opening_invoice_creation_tool.json L99–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L99-L116) `<module>`

---

<a id="e-acc-pinv-je-462"></a>

### E-ACC-PINV-JE-462 · Opening Invoice Creation Tool access for System Manager

`permission` · trigger `metadata` · applies to Opening Invoice Creation Tool · confidence high

The Opening Invoice Creation Tool permission table grants create, email, print, read, share, write at the default permission level to System Manager.

**Conditions**

- The applicable role is System Manager.

**Evidence** [opening_invoice_creation_tool.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L22-L22) `<module>`; [opening_invoice_creation_tool.json L99–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L99-L116) `<module>`

---

<a id="e-acc-pinv-je-463"></a>

### E-ACC-PINV-JE-463 · Opening Invoice Creation Tool · create missing party

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool · confidence high

The Opening Invoice Creation Tool form defines `create_missing_party` (Check, default 0).

**Evidence** [opening_invoice_creation_tool.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L22-L22) `<module>`; [opening_invoice_creation_tool.json L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L32-L37) `<module>`

---

<a id="e-acc-pinv-je-464"></a>

### E-ACC-PINV-JE-464 · Opening Invoice Creation Tool · invoice type

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool · confidence high

The Opening Invoice Creation Tool form defines `invoice_type` (Select, choices Sales, Purchase, required).

**Evidence** [opening_invoice_creation_tool.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L22-L22) `<module>`; [opening_invoice_creation_tool.json L42–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L42-L49) `<module>`

---

<a id="e-acc-pinv-je-465"></a>

### E-ACC-PINV-JE-465 · Opening Invoice Creation Tool · company fields

`data-model` · trigger `metadata` · applies to Opening Invoice Creation Tool · confidence high

The Opening Invoice Creation Tool schema specifies these fields and their constraints. It includes `company` (Link, target Company, required, remembers last selection), `invoices` (Table, target Opening Invoice Creation Tool Item, required, bulk editable), `cost_center` (Link, target Cost Center), `project` (Link, target Project).

**Evidence** [opening_invoice_creation_tool.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L22-L22) `<module>`; [opening_invoice_creation_tool.json L23–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L23-L73) `<module>`

---

<a id="e-acc-pinv-je-466"></a>

### E-ACC-PINV-JE-466 · Opening Invoice Creation Tool Item record identity

`data-model` · trigger `metadata` · applies to Opening Invoice Creation Tool Item · confidence high

Opening Invoice Creation Tool Item is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables change tracking, quick entry.

**Conditions**

- Opening Invoice Creation Tool Item is a child table without independent permission rows.

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L1-L7) `<module>`; [opening_invoice_creation_tool_item.json L147–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L147-L162) `<module>`

---

<a id="e-acc-pinv-je-467"></a>

### E-ACC-PINV-JE-467 · Opening Invoice Creation Tool Item · party

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `party` (Dynamic Link, target determined by `party_type`). Require this field when the parent's `create_missing_party` is unset.

**Conditions**

- Require this field when the parent's `create_missing_party` is unset.

**Refused when**

- The form requires party when the parent's `create_missing_party` is unset.

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L37-L44) `<module>`

---

<a id="e-acc-pinv-je-468"></a>

### E-ACC-PINV-JE-468 · Opening Invoice Creation Tool Item · posting date

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `posting_date` (Date, default Today).

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L55–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L55-L61) `<module>`

---

<a id="e-acc-pinv-je-469"></a>

### E-ACC-PINV-JE-469 · Opening Invoice Creation Tool Item · due date

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `due_date` (Date, default Today).

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L62–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L62-L68) `<module>`

---

<a id="e-acc-pinv-je-470"></a>

### E-ACC-PINV-JE-470 · Opening Invoice Creation Tool Item · item name

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `item_name` (Data, default Opening Invoice Item).

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L73–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L73-L79) `<module>`

---

<a id="e-acc-pinv-je-471"></a>

### E-ACC-PINV-JE-471 · Opening Invoice Creation Tool Item · outstanding amount

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `outstanding_amount` (Currency, currency from currency, required, default 0).

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L88–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L88-L96) `<module>`

---

<a id="e-acc-pinv-je-472"></a>

### E-ACC-PINV-JE-472 · Opening Invoice Creation Tool Item · qty

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `qty` (Data, default 1). The tool requires a finite positive quantity. If item quantity precision changes it or the rounded unit rate cannot reproduce the rounded balance at amount precision, the tool appends the input quantity to the description and substitutes one unit at that balance.

**Conditions**

- The quantity defaults to one for null or empty input.
- The substitution applies on either precision failure.

**Refused when**

- The tool identifies the row and requires a positive finite quantity.

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L101–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L101-L107) `<module>`; [opening_invoice_creation_tool.py L120–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L120-L123) `OpeningInvoiceCreationTool.set_missing_values`; [opening_invoice_creation_tool.py L238–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L238-L249) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`

**Tests cited** `TestOpeningInvoiceCreationTool.test_quantity_rounding_preserves_opening_amount`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-473"></a>

### E-ACC-PINV-JE-473 · Opening Invoice Creation Tool Item · supplier invoice date

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `supplier_invoice_date` (Date). Display this field when the parent's `invoice_type` is Purchase.

**Conditions**

- Display this field when the parent's `invoice_type` is Purchase.

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L129-L134) `<module>`

---

<a id="e-acc-pinv-je-474"></a>

### E-ACC-PINV-JE-474 · Opening Invoice Creation Tool Item · party type fields

`data-model` · trigger `metadata` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item schema specifies these fields and their constraints. It includes `party_type` (Link, target DocType, read-only, hidden), `temporary_opening_account` (Link, target Account), `currency` (Link, target Currency), `cost_center` (Link, target Cost Center), `invoice_number` (Data), `party_name` (Data). The outstanding currency defaults to the company currency. The invoice number identifies the earlier system’s invoice.

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L29–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L29-L140) `<module>`

---

<a id="e-acc-pinv-je-475"></a>

### E-ACC-PINV-JE-475 · Opening Invoice Creation Tool Item · project fields

`data-model` · trigger `metadata` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item schema specifies these fields and their constraints. It includes `project` (Link, target Project).

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L141-L146) `<module>`

---

<a id="e-acc-pinv-je-476"></a>

### E-ACC-PINV-JE-476 · Purchase Invoice record identity

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

Purchase Invoice is a submittable transaction. Use the selected `naming_series` for the record name. Metadata enables imports, change tracking. The form grants amend, cancel, create, email, print, read, report, share, submit, write at the default permission level to Accounts User. The form grants email, print, read, report at the default permission level to Purchase User, Auditor. The form grants amend, cancel, create, delete, email, print, read, report, share, submit, write at the default permission level to Accounts Manager. The form grants read, write at permission level 1 to Accounts Manager. The form grants select at the default permission level to Manufacturing Manager, Quality Manager, Stock Manager. The display title comes from `supplier_name`.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1-L13) `<module>`; [purchase_invoice.json L1711–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1711-L1795) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---

<a id="e-acc-pinv-je-477"></a>

### E-ACC-PINV-JE-477 · Purchase Invoice access for Accounts User

`permission` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice permission table grants amend, cancel, create, email, print, read, report, share, submit, write at the default permission level to Accounts User.

**Conditions**

- The applicable role is Accounts User.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---

<a id="e-acc-pinv-je-478"></a>

### E-ACC-PINV-JE-478 · Purchase Invoice access for Purchase User, Auditor

`permission` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice permission table grants email, print, read, report at the default permission level to Purchase User, Auditor.

**Conditions**

- The applicable role is Purchase User or Auditor.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---

<a id="e-acc-pinv-je-479"></a>

### E-ACC-PINV-JE-479 · Purchase Invoice access for Accounts Manager

`permission` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice permission table grants amend, cancel, create, delete, email, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- The applicable role is Accounts Manager.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---

<a id="e-acc-pinv-je-480"></a>

### E-ACC-PINV-JE-480 · Purchase Invoice access for Accounts Manager

`permission` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice permission table grants read, write at permission level 1 to Accounts Manager.

**Conditions**

- The applicable role is Accounts Manager.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---
