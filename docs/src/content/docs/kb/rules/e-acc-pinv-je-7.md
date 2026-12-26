---
title: "E-ACC-PINV-JE: rules 774 to 809"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 7 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 7 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-774"></a>

### E-ACC-PINV-JE-774 · Manual withholding entries and entry status on journals

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

When the journal is eligible for withholding, the entry rows are generated anew from the category only if `override_tax_withholding_entries` is off; with the option on, the rows already in the entry table are kept and used as they are. In both cases the journal account rows are then updated from those entries, and afterwards each entry has its status set and its adjustments and withheld amount validated. The entry rules themselves belong to the withholding entry engine.

**Conditions**

- The journal passes the gate of [E-ACC-PINV-JE-319](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-319).

**Steps**

1. Load the category details and set the taxable amount.
2. Regenerate the entries unless the override option is on.
3. Update the journal account rows.
4. Set the status of each entry and validate it.

**Settings**

- Journal Entry `override_tax_withholding_entries`: keeps the manually maintained entry rows.

**Open questions**

- A journal that passes the gate but has no customer or supplier row has no party direction fields. Whether the calculation then fails or yields nothing was not established by running it.

**Evidence** [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`; [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`

---

<a id="e-acc-pinv-je-775"></a>

### E-ACC-PINV-JE-775 · Direction of a journal referenced on a journal row

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Unless a depreciation entry is being reversed, a row whose reference type is Journal Entry is tested by the root type of its account. On an Asset account a positive debit is refused, and on a Liability account a positive credit is refused. A system-generated multicurrency Exchange Gain Or Loss journal is exempt from both refusals. Other root types are not tested.

**Refused when**

- A debit on an Asset account with a journal reference is refused, asking for the account to be credited.
- A credit on a Liability account with a journal reference is refused, asking for the account to be debited.

**Evidence** [journal_entry.py L720–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L720-L748) `JournalEntry.validate_against_jv`; [journal_entry.py L150–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L150-L152) `JournalEntry.validate`

**Tests cited** `TestJournalEntry.test_journal_entry_with_against_jv`

---

<a id="e-acc-pinv-je-776"></a>

### E-ACC-PINV-JE-776 · Matching against an earlier journal

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Unless a depreciation entry is being reversed, a row referencing a journal is checked as follows. It may not name the current journal. The referenced journal must have a submitted row on the same account whose reference type is empty (blank or null), Sales Order or Purchase Order. When no such row exists the save is refused, except for any Exchange Gain Or Loss voucher. When rows exist, at least one must have a positive amount on the side opposite to the current row: debit if the current row has a positive credit, otherwise credit. System-generated multicurrency Exchange Gain Or Loss journals are exempt from that last test. The query does not filter by party.

**Conditions**

- A depreciation entry is not being reversed.
- The row reference type is Journal Entry.

**Refused when**

- A row that references the current journal is refused.
- A referenced journal without an unmatched row on the account is refused.
- A referenced journal without an unmatched amount on the opposite side is refused.

**Evidence** [journal_entry.py L750–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L750-L780) `JournalEntry.validate_against_jv`; [journal_entry.py L150–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L150-L152) `JournalEntry.validate`; [journal_entry.py L720–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L720-L723) `JournalEntry.system_generated_gain_loss`; [journal_entry.py L725–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L725-L728) `JournalEntry.validate_against_jv`

**Tests cited** `TestJournalEntry.test_journal_entry_with_against_jv`

---

<a id="e-acc-pinv-je-777"></a>

### E-ACC-PINV-JE-777 · Block cancellation while an asset value adjustment exists

`validation` · trigger `before_cancel` · applies to Journal Entry · confidence high

Before cancellation, the journal looks for a submitted Asset Value Adjustment that names it in `journal_entry`. When one exists the cancellation is refused with a link to the adjustment, which has to be cancelled first. The check is skipped when the flag `via_asset_value_adjustment` is set.

**Refused when**

- Cancellation is refused while a submitted Asset Value Adjustment is linked to the journal.

**Evidence** [journal_entry.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L203-L204) `JournalEntry.before_cancel`; [journal_entry.py L615–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L615-L627) `JournalEntry.has_asset_adjustment_entry`

---

<a id="e-acc-pinv-je-778"></a>

### E-ACC-PINV-JE-778 · Counterpart text on journal rows

`defaulting` · trigger `validate` · applies to Journal Entry · confidence high

While the journal is a draft, each row receives an `against_account` value. For Deferred Revenue and Deferred Expense vouchers it is the customer of the referenced document when the reference type is Sales Invoice and otherwise its supplier. For other vouchers, a debit row lists the distinct parties, or accounts where no party is set, of all credit rows, and a credit row lists those of all debit rows, joined by commas. The join comes from a set, so the order is not fixed. Outside those two voucher types a row with no positive amount keeps its earlier value, and on a row with both a positive debit and a positive credit the credit-row list is the one that remains. The withholding recalculation ([E-ACC-PINV-JE-322](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-322)) calls the same routine again without the draft guard.

**Evidence** [journal_entry.py L952–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L952-L973) `JournalEntry.set_against_account`; [journal_entry.py L154–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L154-L156) `JournalEntry.validate`; [tax_withholding_entry.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1512-L1515) `JournalTaxWithholding._recalculate_totals`

---

<a id="e-acc-pinv-je-779"></a>

### E-ACC-PINV-JE-779 · Journal must balance to be submitted

`validation` · trigger `before_submit` · applies to Journal Entry · confidence high

A journal with a non-zero `difference` cannot be submitted, and the message shows the difference. A multicurrency Exchange Gain Or Loss journal is exempt. The submit hook skips the check during data import. Saving a draft does not run it from the validate sequence, but the balancing action and the write-off row builder call it too.

**Refused when**

- Total debit must equal total credit; the refusal states the difference.

**Evidence** [journal_entry.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L212-L215) `JournalEntry.before_submit`; [journal_entry.py L981–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L981-L988) `JournalEntry.validate_total_debit_and_credit`; [journal_entry.py L1309–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1309-L1310) `JournalEntry.get_balance`; [journal_entry.py L1341–1341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1341-L1341) `JournalEntry.get_outstanding_invoices`

**Tests cited** `TestJournalEntry.test_totals_are_rounded_to_precision`

---

<a id="e-acc-pinv-je-780"></a>

### E-ACC-PINV-JE-780 · Place the difference on a row

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.JournalEntry.get_balance` · applies to Journal Entry · confidence high

The balancing action refuses a journal with no rows. It rounds the stored `difference` to its precision. When that is not zero, it picks the last row that has neither a debit nor a credit in account currency, or appends a row with the given `difference_account` and the company default cost center. That row gets `exchange_rate` 1, and receives the difference as a credit when positive or as a debit when negative, in both account and base amounts. Totals are then recomputed and the balance check runs, also when the difference was zero. A reused row on a foreign-currency account keeps the rate of 1 only until the next save, when the rate is looked up again and the company-currency amount changes.

**Refused when**

- A journal without entries cannot be balanced.

**Edge cases**

- The client action passes no `difference_account`, so an appended row has no account.
- A reused blank row has its `exchange_rate` replaced by 1.

**Porting notes**

- The method is exposed to remote callers.

**Formula**

balancing amount = absolute value of the rounded `difference`

**Evidence** [journal_entry.py L1277–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1277-L1310) `JournalEntry.get_balance`; [journal_entry.js L485–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L485-L489) `<module>`; [journal_entry.py L1044–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1044-L1069) `JournalEntry.set_exchange_rate`

---

<a id="e-acc-pinv-je-781"></a>

### E-ACC-PINV-JE-781 · Write-off rows from outstanding invoices

`posting` · trigger `client, api:erpnext.accounts.doctype.journal_entry.journal_entry.JournalEntry.get_outstanding_invoices` · applies to Journal Entry · confidence high

The action clears all account rows and adds one row per selected invoice with its account, party and invoice reference. With `write_off_based_on` Accounts Receivable the row is a Customer credit referencing the Sales Invoice; with Accounts Payable it is a Supplier debit referencing the Purchase Invoice. The row amounts are rounded at the credit precision for receivables and the debit precision for payables, while the running total adds each `outstanding_amount` rounded at the credit precision in both modes. One further row without an account is then appended with the total on the opposite side. The balance check runs on the stored `difference`, which is not recomputed here. The amounts are account-currency amounts only; no exchange rate, company-currency amount or cost center is set. The action is the form button for outstanding invoices.

**Refused when**

- When the stored `difference` is not zero, the action is refused by the balance check, except for a multicurrency Exchange Gain Or Loss journal.

**Edge cases**

- When no invoice matches, a row with neither account nor amount is still appended.

**Porting notes**

- The method is exposed to remote callers.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accounts Payable: the supplier rows; Accounts Receivable: the offset row without an account | Accounts Receivable: the customer rows; Accounts Payable: the offset row without an account | Outstanding amounts in account currency, the offset carrying their total | Only proposed rows are prepared; the method posts nothing. |

**Evidence** [journal_entry.py L1312–1341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1312-L1341) `JournalEntry.get_outstanding_invoices`; [journal_entry.json L382–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L382-L385) `<module>`; [journal_entry.py L982–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L982-L983) `JournalEntry.validate_total_debit_and_credit`

---

<a id="e-acc-pinv-je-782"></a>

### E-ACC-PINV-JE-782 · Payment journal draft from an invoice

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_payment_entry_against_invoice` · applies to Journal Entry · confidence high

When the payment-by-journal setting is on, the payment action of a sales or purchase invoice calls this method, which requires permission on the invoice. A sales invoice uses the Customer and the discounting account if one applies, else `debit_to`; otherwise the Supplier and `credit_to` are used. A positive sales outstanding or negative purchase outstanding credits the party and debits the bank; other cases debit the party and credit the bank. The amount is the given one, else (when empty or zero) the absolute outstanding, and the row is not marked as an advance. The side of the bank row follows the sign of the outstanding amount, whatever amount was requested. The party account currency is taken from the invoice (`party_account_currency`), also when the discounting account replaces `debit_to`. The draft builder also receives remarks naming the invoice and repeating its remarks, the `bank_account`, the optional `debit_in_account_currency` value and the `journal_entry` return flag. The method does not check that the invoice is submitted or has anything outstanding.

**Refused when**

- A user without permission on the invoice is refused.

**Porting notes**

- The method is exposed to remote callers. A re-implementation must check the invoice permission on the server.

**Evidence** [journal_entry.py L1493–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1493-L1531) `get_payment_entry_against_invoice`; [transaction.js L3231–3243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3231-L3243) `<module>`

---

<a id="e-acc-pinv-je-783"></a>

### E-ACC-PINV-JE-783 · Advance journal draft from an order

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_payment_entry_against_order` · applies to Journal Entry · confidence high

When the payment-by-journal setting is on, the payment action of a document other than a sales or purchase invoice calls this method. It requires permission on the order and refuses an order whose `per_billed`, rounded to 2 decimals, is above zero. A Sales Order credits the customer and debits the bank; other orders debit the supplier and credit the bank. Without a given `amount`, it uses the base grand total less `advance_paid` when the party account is in company currency, else the grand total less `advance_paid`. The row is marked as an advance.

**Refused when**

- A payment is refused for an order that already has billing.

**Evidence** [journal_entry.py L1447–1490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1447-L1490) `get_payment_entry_against_order`; [transaction.js L3231–3243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3231-L3243) `<module>`

---

<a id="e-acc-pinv-je-784"></a>

### E-ACC-PINV-JE-784 · Access check for reference outstanding

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_outstanding` · applies to Journal Entry · confidence high

The outstanding lookup, called by the client when a reference is chosen on a row, requires permission on Account. For a journal, Sales Invoice or Purchase Invoice reference it also requires read permission on that particular document before anything is returned.

**Refused when**

- A caller without Account access is refused.
- A caller who cannot read the referenced document is refused.

**Evidence** [journal_entry.py L1651–1660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1651-L1660) `get_outstanding`; [journal_entry.js L413–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L413-L426) `<module>`

---

<a id="e-acc-pinv-je-785"></a>

### E-ACC-PINV-JE-785 · Defaults when an account is chosen on a row

`defaulting` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_account_details_and_party_type` · applies to Journal Entry · confidence high

Choosing an account requires company and posting date in the client, and permission on the account on the server. A Receivable account sets party type Customer, a Payable account sets Supplier, and any other type clears party type and party. When no account record is found the lookup returns nothing. Otherwise it also returns the account type, the account currency or else the company currency, the matching Bank Account of the company or nothing, and an exchange rate for the posting date. The client keeps the rate already on the row when the currency is unchanged and that rate is neither 0 nor 1.

**Conditions**

- Company and posting date are filled (checked by the client).
- The caller has permission on the account (checked by the server).

**Refused when**

- The client refuses to look up the account while no company is selected.
- The client refuses to look up the account while no posting date is selected.
- A user without permission on the account is refused.

**Edge cases**

- The client passes the row debit and credit in account currency to the lookup, and no rate and no reference document.

**Porting notes**

- The method is exposed to remote callers.

**Evidence** [journal_entry.py L1727–1771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1727-L1771) `get_account_details_and_party_type`; [journal_entry.js L753–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L753-L779) `<module>`

---

<a id="e-acc-pinv-je-786"></a>

### E-ACC-PINV-JE-786 · Cancelling a disposal journal leaves the asset marks

`state` · trigger `on_cancel` · applies to Journal Entry, Asset · confidence medium

Submitting an Asset Disposal journal writes `disposal_date` and `journal_entry_for_scrap` on each referenced asset. Cancelling the journal does not clear them: the asset unwinding handles only Depreciation Entry journals and, for the voucher type Journal Entry, a refusal. Scrap journals are created with the voucher type Asset Disposal, so that refusal does not apply to them. The supported way back is asset restoration, which clears both fields and then cancels the journal.

**Conditions**

- The journal voucher type is Asset Disposal.

**Porting notes**

- A re-implementation should block or reverse a direct cancellation of a disposal journal explicitly.

**Open questions**

- The asset keeps a link field to the journal, so the framework linked-document check may refuse a direct cancellation of a submitted asset journal; this is outside the code read here.

**Evidence** [journal_entry.py L467–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L467-L482) `JournalEntry.update_asset_on_disposal`; [journal_entry.py L551–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L551-L553) `JournalEntry.unlink_asset_reference`; [journal_entry.py L595–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L595-L600) `JournalEntry.unlink_asset_reference`; [depreciation.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L455-L455) `create_journal_entry_for_scrap`; [depreciation.py L497–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L497-L501) `cancel_journal_entry_for_scrap`

---

<a id="e-acc-pinv-je-787"></a>

### E-ACC-PINV-JE-787 · Exchange rate method used by journals and tax rows

`defaulting` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_exchange_rate, called-by:set_exchange_rate, client` · applies to Journal Entry, Purchase Invoice · confidence high

The method returns the rate for an account. A rate passed as text is converted to a number, with 1 when the result is zero. The account is read from cache; company and account currency default from it. In company currency the rate is 1. In a foreign currency, when the reference is a named Sales Invoice or Purchase Invoice, the `conversion_rate` of that invoice replaces any passed rate; otherwise a passed rate that is empty, zero or 1 is replaced by the dated market rate when a currency and posting date are known, and any other passed rate is kept. A falsy result is returned as 1. The dated market rate lookup is described in [E-ACC-PINV-JE-657](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-657) through [E-ACC-PINV-JE-659](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-659).

**Conditions**

- The dated lookup needs an empty or unit passed rate, an account currency and a `posting_date`.

**Refused when**

- An account that cannot be found is refused.

**Edge cases**

- The `debit` and `credit` arguments are accepted and never used.
- When the named invoice is not found, the passed rate is overwritten by the empty result and 1 is returned.
- The method is callable remotely and performs no permission check of its own on the account or the referenced invoice.

**Porting notes**

- The method is exposed to remote callers.

**Evidence** [journal_entry.py L1774–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1774-L1817) `get_exchange_rate`

**Tests cited** `TestJournalEntry.test_multi_currency`

---

<a id="e-acc-pinv-je-788"></a>

### E-ACC-PINV-JE-788 · Average exchange rate of an account balance

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_average_exchange_rate` · applies to Journal Entry · confidence high

The method reads the balance of the account in account currency. When that balance is zero it returns 0; otherwise it reads the balance in company currency and returns company balance divided by account balance, without rounding. The balance reading rules, including permission, are in [E-ACC-PINV-JE-660](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-660).

**Conditions**

- The account currency balance is not zero.

**Edge cases**

- The two balances are read by separate queries with no explicit date.
- A search of the application code found no caller of this method.

**Porting notes**

- The method is exposed to remote callers.

**Formula**

exchange_rate = balance in company currency / balance in account currency

**Evidence** [journal_entry.py L1820–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1820-L1828) `get_average_exchange_rate`

---

<a id="e-acc-pinv-je-789"></a>

### E-ACC-PINV-JE-789 · Draft for the counterpart intercompany journal

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.make_inter_company_journal_entry, client` · applies to Journal Entry · confidence high

The method builds a new unsaved Journal Entry with the requested voucher type and company, today as posting date and `inter_company_journal_entry_reference` set to the given journal name, and returns it as data. It adds no account rows and saves nothing.

**Edge cases**

- The method does not check that the named journal exists, and performs no permission check of its own.

**Porting notes**

- The method is exposed to remote callers.

**Evidence** [journal_entry.py L1831–1838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1831-L1838) `make_inter_company_journal_entry`

**Tests cited** `TestJournalEntry.test_inter_company_jv`

---

<a id="e-acc-pinv-je-790"></a>

### E-ACC-PINV-JE-790 · Permission to request a reverse journal

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.make_reverse_journal_entry, called-by:make_reverse_journal, client` · applies to Journal Entry · confidence high

Before anything else the method checks that the user has permission on the source Journal Entry, so that the later refusals do not disclose which entry reverses which. Only then does it pass the source and optional target document to the reverse mapping ([E-ACC-PINV-JE-173](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-173) and [E-ACC-PINV-JE-174](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-174)).

**Refused when**

- A user without permission on the source journal is refused with a permission error.

**Edge cases**

- The exchange revaluation reversal calls this method for each journal, then sets today as posting date and saves the draft.

**Porting notes**

- The method is exposed to remote callers. A re-implementation must keep the permission check ahead of the reversal refusals.

**Evidence** [exchange_rate_revaluation.py L631–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L631-L634) `<module>`; [journal_entry.py L1841–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1841-L1848) `make_reverse_journal_entry`

**Tests cited** `TestJournalEntry.test_reverse_journal_entry`, `TestJournalEntry.test_disallow_reversal_of_a_reversal_journal_entry`

---

<a id="e-acc-pinv-je-791"></a>

### E-ACC-PINV-JE-791 · Naming series choices offered to journal templates

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry_template.journal_entry_template.get_naming_series, client` · applies to Journal Entry Template · confidence high

The method returns the options text of the `naming_series` field of Journal Entry, read from the document type definition, so that the template form can offer the same series.

**Evidence** [journal_entry_template.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L71-L73) `get_naming_series`

---

<a id="e-acc-pinv-je-792"></a>

### E-ACC-PINV-JE-792 · Immediate or queued creation of opening invoices

`automation` · trigger `api:erpnext.accounts.doctype.opening_invoice_creation_tool.opening_invoice_creation_tool.OpeningInvoiceCreationTool.make_invoices` · applies to Opening Invoice Creation Tool · confidence high

The POST-only method requires a company and prepares all invoices first. With fewer than 50 invoices it imports them at once and returns the successful names. With 50 or more it queues the import under a job id built from the tool name, on the default queue with a timeout of 6000 and the event name `opening_invoice_creation`, unless that job is already queued, and returns nothing. In developer mode or tests the queued call runs immediately.

**Conditions**

- The batch size decides between immediate and queued import.

**Settings**

- The site setting `developer_mode` makes a queued import run immediately.

**Refused when**

- A large batch is refused outside tests when the background scheduler is inactive.

**Porting notes**

- The test for an already queued job and the enqueue are separate calls. All invoices are prepared before that test, so row checks and the creation of missing parties (`create_missing_party`) have already run when an existing job suppresses the new import.

**Evidence** [opening_invoice_creation_tool.py L299–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L299-L323) `OpeningInvoiceCreationTool.make_invoices`; [opening_invoice_creation_tool.py L170–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L170-L177) `OpeningInvoiceCreationTool.get_invoices`; [opening_invoice_creation_tool.py L134–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L134-L134) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L138-L142) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`

---

<a id="e-acc-pinv-je-793"></a>

### E-ACC-PINV-JE-793 · Accounts hints when an invoice form loads

`defaulting` · trigger `onload` · applies to Purchase Invoice · confidence high

The inherited accounts load step sends the Accounts Settings value `make_payment_via_journal_entry` to the form. For a new document of the listed types, including Purchase Invoice, it also builds the payment schedule.

**Settings**

- Accounts Settings `make_payment_via_journal_entry` is passed to the form.

**Evidence** [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [purchase_invoice.py L278–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L278-L279) `PurchaseInvoice.onload`

---

<a id="e-acc-pinv-je-794"></a>

### E-ACC-PINV-JE-794 · Applying allocated advances to the invoice on submit

`posting` · trigger `on_submit` · applies to Purchase Invoice · confidence high

For a non-return invoice, each advance row with an allocated amount above zero is turned into a reconciliation request against this invoice and the payable account, with the exchange rate of the invoice when the party currency is foreign and 1 otherwise, plus the populated accounting dimensions. The requests are grouped by advance voucher. Each is checked as unchanged and within its unadjusted amount, the voucher line is pointed to the invoice (splitting it when only part is used), the voucher is saved without permission checks, its ledger entries are rebuilt, and the outstanding of the invoice and its payment schedule are updated.

**Conditions**

- The invoice is not a return.
- Only rows with a positive allocated amount are sent.

**Refused when**

- A negative allocation is refused.
- An allocation above the unadjusted amount is refused.
- An advance voucher that was changed since it was picked is refused.

**Edge cases**

- A Payment Entry that books advances in a separate party account posts per reference advance entries instead of rebuilding its ledger.
- For a Journal Entry an exchange gain or loss journal is made for the entry.

**Evidence** [purchase_invoice.py L998–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L999) `PurchaseInvoice.on_submit`; [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L517–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L517-L582) `reconcile_against_document`; [utils.py L594–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L594-L654) `check_if_advance_entry_modified`; [utils.py L657–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L657-L662) `validate_allocated_amount`; [utils.py L686–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L686-L698) `update_reference_in_journal_entry`

---

<a id="e-acc-pinv-je-795"></a>

### E-ACC-PINV-JE-795 · Billing status of zero-value orders and receipts

`state` · trigger `on_submit` · applies to Purchase Invoice, Purchase Order, Purchase Receipt · confidence high

On submission of a non-return invoice, linked purchase receipts and then purchase orders that are submitted and have `base_net_total` equal to 0 get their billed percentage from quantities: the smaller of the source quantity and the quantity on submitted invoice lines referencing it, divided by the source quantity, times 100. A value of 99.999999 or more becomes 100. The value is written to `per_billed`; where the source has a billing status it becomes Not Billed below 0.001, Fully Billed from 99.999999, and Partly Billed otherwise; the source status is then recomputed.

**Conditions**

- The invoice is not a return.
- Only linked sources with docstatus 1 and a zero net total are changed.

**Open questions**

- The behaviour of the framework helper `safe_div` for a zero divisor was taken to be a zero result.

**Formula**

per_billed = min(source quantity, billed quantity) / source quantity × 100, or 0 when the source quantity is zero

**Evidence** [purchase_invoice.py L998–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L1001) `PurchaseInvoice.on_submit`; [status_updater.py L841–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L841-L863) `StatusUpdater.update_billing_status_for_zero_amount_refdoc`; [status_updater.py L865–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L865-L898) `StatusUpdater.update_billing_status`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

---

<a id="e-acc-pinv-je-796"></a>

### E-ACC-PINV-JE-796 · Back-link from the intercompany sales invoice

`integration` · trigger `on_submit` · applies to Purchase Invoice, Sales Invoice · confidence high

When the submitted invoice names a counterpart in `inter_company_invoice_reference`, that Sales Invoice is updated directly in the database so that its `inter_company_invoice_reference` holds the name of this Purchase Invoice. Without a reference nothing happens.

**Conditions**

- The invoice has a counterpart reference.

**Evidence** [purchase_invoice.py L1024–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1024-L1024) `PurchaseInvoice.on_submit`; [sales_invoice.py L3009–3012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3009-L3012) `update_linked_doc`; [sales_invoice.py L2999–3003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2999-L3003) `get_inter_company_counterpart`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-797"></a>

### E-ACC-PINV-JE-797 · Common party offset on submit

`posting` · trigger `on_submit` · applies to Purchase Invoice · confidence high

With `enable_common_party_accounting` on, an invoice with a nonzero outstanding whose supplier is the secondary party of a Party Link gets a system generated Journal Entry that is saved and submitted. It is dated on the invoice posting date and moves the absolute outstanding between the two party accounts: one line settles this invoice on the account of the supplier, the other goes to the account of the primary party, flagged as advance unless the invoice is a return. For a purchase the invoice line is a debit, and a credit on a return.

**Conditions**

- The setting is on, a party link exists and the outstanding is not zero.

**Steps**

1. Resolve both party accounts and their currencies; use the invoice cost center or the company default and copy the accounting dimensions to both lines.
2. When either account is in a foreign currency, convert the outstanding with rates dated on the posting date into company currency and into the primary account currency.
3. Save and submit the journal.

**Settings**

- Accounts Settings `enable_common_party_accounting` switches the behaviour on.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier account of this invoice (ordinary purchase) | Account of the primary party | Absolute outstanding, converted when multi-currency | Handled by invoice cancellation |

**Evidence** [purchase_invoice.py L1026–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1026-L1026) `PurchaseInvoice.on_submit`; [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [accounts_controller.py L3471–3567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3567) `AccountsController.create_advance_and_reconcile`

---

<a id="e-acc-pinv-je-798"></a>

### E-ACC-PINV-JE-798 · Order and request quantities recalculated from the trackers

`state` · trigger `on_submit, on_cancel` · applies to Purchase Invoice · confidence high

After the status trackers are configured, the shared updater recalculates every tracked quantity or amount from them and then validates the quantities against the allowed limits. The trackers for this invoice are billing of order lines and, with stock update, received and returned quantities ([E-ACC-PINV-JE-191](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-191) and [E-ACC-PINV-JE-224](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-224)).

**Conditions**

- A return without `update_billed_amount_in_purchase_order` starts submission with an empty tracker list before the stock trackers are added.

**Evidence** [purchase_invoice.py L987–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L987-L992) `PurchaseInvoice.on_submit`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`

---

<a id="e-acc-pinv-je-799"></a>

### E-ACC-PINV-JE-799 · Supplier invoice number uniqueness

`validation` · trigger `called-by:validate` · applies to Purchase Invoice · confidence high

When a bill number is present and uniqueness checking is enabled, find the fiscal year of the posting date for the company and refuse the invoice if another Purchase Invoice of the same supplier with the same bill number, not cancelled, is posted within that year (start and end dates included). The setting defaults to off. How the fiscal year lookup can fail before the search is covered by [E-ACC-PINV-JE-712](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-712).

**Conditions**

- `bill_no` is nonempty.
- Accounts Settings `check_supplier_invoice_uniqueness` is on.
- The caller runs this check only for nonreturns.
- The setting is off by default.

**Steps**

1. Resolve the fiscal year from posting date and company before querying.
2. Match bill number and supplier, excluding this document, among drafts and submitted invoices inside the year's start and end dates.
3. Refuse with a link to the first match.

**Settings**

- Accounts Settings `check_supplier_invoice_uniqueness`

**Refused when**

- The supplier invoice number is already used by another invoice in the fiscal year.
- No active fiscal year covers the posting date, so the year lookup refuses first.

**Edge cases**

- The duplicate search has no company filter, so another company's invoice for the same supplier can block the number.
- Posting date decides the year, not the supplier bill date.

**Porting notes**

- The duplicate search is followed by a separate save, so concurrent requests can both pass it.
- The date window comes from the fiscal year resolved for the company, but the search itself is not limited to the company.
- The search states no ordering or row limit; the link shows the first match returned.

**Evidence** [purchase_invoice.py L2159–2188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2159-L2188) `PurchaseInvoice.validate_supplier_invoice`; [purchase_invoice.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L306-L309) `PurchaseInvoice.validate`; [accounts_settings.json L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L140-L144) `<module>`

---

<a id="e-acc-pinv-je-800"></a>

### E-ACC-PINV-JE-800 · Put a submitted invoice on hold

`state` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.PurchaseInvoice.block_invoice` · applies to Purchase Invoice · confidence high

On request by a user with write permission, hold the invoice after checking that it is not a return, is not a draft, has positive outstanding and any release date is in the future. Store the hold flag, the hold comment as text and the release date directly, all in one write. A failed check leaves the database unchanged.

**Conditions**

- The request uses POST and the user can write the invoice.

**Steps**

1. Check write permission.
2. Set hold flag and release date in memory.
3. Run the hold, outstanding and release date checks.
4. Persist `on_hold`, `hold_comment` and `release_date`.

**Refused when**

- A return invoice cannot be held.
- A draft cannot be held.
- A release date today or earlier is refused.
- An invoice without positive outstanding cannot be held ([E-ACC-PINV-JE-286](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-286)).

**Edge cases**

- The release date is optional, giving a hold with no end date.
- The stored status is not recalculated.
- The draft check does not itself exclude cancelled invoices.

**Porting notes**

- The method is exposed to remote callers. A re-implementation must check write permission on the server.

**Evidence** [purchase_invoice.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L490-L495) `PurchaseInvoice.validate_invoice_hold`; [purchase_invoice.py L513–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L513-L515) `PurchaseInvoice.validate_release_date`; [purchase_invoice.py L2285–2292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2285-L2292) `PurchaseInvoice.block_invoice`; [purchase_invoice.py L2311–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2311-L2316) `PurchaseInvoice.validate_block_invoice`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_explicit_block`, `TestPurchaseInvoice.test_rejected_hold_does_not_partially_update_invoice`, `TestPurchaseInvoice.test_hold_methods_are_whitelisted_document_methods`, `TestPurchaseInvoice.test_hold_methods_require_write_permission`

---

<a id="e-acc-pinv-je-801"></a>

### E-ACC-PINV-JE-801 · Release a held invoice

`state` · trigger `whitelisted:unblock_invoice` · applies to Purchase Invoice · confidence high

On a POST request by a user with write permission, clear the hold flag and the release date directly.

**Conditions**

- The user can write the invoice.

**Edge cases**

- No check on document state or current hold is made.
- The hold comment is left in place.

**Evidence** [purchase_invoice.py L2295–2297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2295-L2297) `PurchaseInvoice.unblock_invoice`

---

<a id="e-acc-pinv-je-802"></a>

### E-ACC-PINV-JE-802 · Change the release date of a hold

`state` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.PurchaseInvoice.change_release_date` · applies to Purchase Invoice · confidence high

On a POST request by a user with write permission, require the invoice to be on hold, rerun the hold checks with the new release date and store only that date. A failed check leaves the database unchanged.

**Conditions**

- The user can write the invoice.
- The invoice is currently on hold.

**Steps**

1. Check write permission.
2. Refuse an invoice that is not held.
3. Assign the date and run the checks under [E-ACC-PINV-JE-800](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-800).
4. Persist `release_date`.

**Refused when**

- An invoice that is not blocked cannot have its release date changed.
- A user without write permission on the invoice is refused.

**Edge cases**

- An empty date removes the release date and keeps the hold.
- A held invoice whose outstanding is no longer positive cannot have its date changed.

**Porting notes**

- The method is exposed to remote callers. A re-implementation must check write permission on the server.

**Evidence** [purchase_invoice.py L2299–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2299-L2309) `PurchaseInvoice.change_release_date`

**Tests cited** `TestPurchaseInvoice.test_change_release_date_of_held_invoice`, `TestPurchaseInvoice.test_release_date_cannot_be_changed_on_an_invoice_that_is_not_held`, `TestPurchaseInvoice.test_hold_methods_are_whitelisted_document_methods`, `TestPurchaseInvoice.test_hold_methods_require_write_permission`

---

<a id="e-acc-pinv-je-803"></a>

### E-ACC-PINV-JE-803 · Create a debit note from an invoice

`integration` · trigger `whitelisted:make_debit_note` · applies to Purchase Invoice · confidence high

Build an unsaved return Purchase Invoice from the named invoice through the common return mapper, optionally filling a supplied target document.

**Conditions**

- The mapper requires the source invoice to be submitted.

**Steps**

1. Call `make_return_doc` for Purchase Invoice.
2. The mapper marks the new document as a return against the source, negates quantities and links each row to its source row.

**Porting notes**

- The method is exposed to remote callers.

**Evidence** [sales_and_purchase_return.py L1161–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1161-L1170) `make_return_doc`; [sales_and_purchase_return.py L847–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L847-L851) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L942–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L943) `make_return_doc.update_item`; [sales_and_purchase_return.py L1022–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1022-L1022) `make_return_doc.update_item`; [purchase_invoice.py L2416–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2416-L2420) `make_debit_note`

**Tests cited** `TestPurchaseInvoice.test_debit_note`

---

<a id="e-acc-pinv-je-804"></a>

### E-ACC-PINV-JE-804 · Create a stock entry from an invoice

`integration` · trigger `whitelisted:make_stock_entry` · applies to Purchase Invoice, Stock Entry · confidence high

Map a submitted Purchase Invoice, using an optional target document, into an unsaved Stock Entry and its items into entry rows, carrying stock quantity as transfer quantity and the batch number.

**Conditions**

- The source invoice is submitted.

**Steps**

1. Map the header to Stock Entry.
2. Map each invoice item to Stock Entry Detail with `stock_qty` to `transfer_qty` and `batch_no`.
3. Return the mapped document without saving it.

**Refused when**

- Mapping is refused when the source invoice is not submitted.

**Edge cases**

- The mapper itself applies no filter for stock items, stock update or quantity already moved.

**Porting notes**

- The method is exposed to remote callers.

**Evidence** [purchase_invoice.py L2423–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2423-L2438) `make_stock_entry`

---

<a id="e-acc-pinv-je-805"></a>

### E-ACC-PINV-JE-805 · Create an intercompany sales invoice

`integration` · trigger `whitelisted:make_inter_company_sales_invoice` · applies to Purchase Invoice, Sales Invoice · confidence high

Map a submitted Purchase Invoice of an internal supplier into an unsaved Sales Invoice (optionally an existing target document) of the counterpart company using the shared intercompany transaction mapper.

**Conditions**

- The source invoice is submitted and passes the intercompany party and price list validation.

**Steps**

1. Call the shared mapper with Purchase Invoice as source doctype.
2. Link the new Sales Invoice to this invoice and set the counterpart company and customer.
3. Reset conversion rates and fill missing values.
4. Copy rows with positive quantity and the rate, without income account, expense account, cost center or warehouse; with stock update map source warehouse to target warehouse with batch and serial numbers.
5. Refuse if the Purchase Invoice already references a Sales Invoice or no rows remain.

**Refused when**

- The purchase invoice already has an intercompany sales invoice.
- No rows remain to be invoiced.

**Edge cases**

- Negative return rows are not copied.

**Porting notes**

- The method is exposed to remote callers.

**Evidence** [sales_invoice.py L3261–3281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3261-L3281) `make_inter_company_transaction`; [sales_invoice.py L3296–3297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3296-L3297) `make_inter_company_transaction.update_details`; [sales_invoice.py L3346–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3349) `make_inter_company_transaction.update_details`; [sales_invoice.py L3379–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3379-L3388) `make_inter_company_transaction.get_pending_qty`; [sales_invoice.py L3408–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3408-L3416) `make_inter_company_transaction`; [sales_invoice.py L3425–3432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3425-L3432) `make_inter_company_transaction`; [sales_invoice.py L3440–3470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3440-L3470) `make_inter_company_transaction`; [sales_invoice.py L3235–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3235-L3240) `validate_no_counterpart_sales_invoice`; [purchase_invoice.py L2441–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2441-L2445) `make_inter_company_sales_invoice`

---

<a id="e-acc-pinv-je-807"></a>

### E-ACC-PINV-JE-807 · Draft journal for a share movement

`integration` · trigger `whitelisted:make_jv_entry` · applies to Share Transfer, Journal Entry · confidence high

Return an unsaved Journal Entry of type Journal Entry for the given company, dated today, with two rows: a debit of the amount to the first account with the debit party, and a credit of the same amount to `payment_account` with the credit party, both in account currency.

**Conditions**

- The caller supplies company, both accounts, amount and both party type and party pairs.

**Steps**

1. Create the journal header.
2. Add the debit row, then the credit row.
3. Return the document as data without saving.

**Edge cases**

- The method does not read a Share Transfer, store any link to one or prevent creating the journal repeatedly.
- No exchange rate or cost center is set here.

**Porting notes**

- The method is exposed to remote callers.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The first supplied account | The payment account | The supplied amount in account currency | Only a proposed journal is returned; the method posts nothing. |

**Evidence** [share_transfer.py L348–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L348-L382) `make_jv_entry`

---

<a id="e-acc-pinv-je-808"></a>

### E-ACC-PINV-JE-808 · Journal accounts and parties by movement type

`defaulting` · trigger `client:create_journal_entry` · applies to Share Transfer · confidence high

On a submitted Share Transfer with both accounts filled, the form offers journal creation. A Transfer uses the equity or liability account on both sides, debiting the sender and crediting the recipient. An Issue debits the asset account without a party and credits equity or liability with the recipient as party. A Purchase debits equity or liability with the sender as party and credits the asset account without a party. Party type is Shareholder wherever a party is given, and the amount is the transfer amount. The form sends these values with the company and opens the returned draft.

**Conditions**

- `docstatus` is 1.
- `equity_or_liability_account` and `asset_account` are both set.

**Edge cases**

- A Transfer does not require an asset account and the form hides `asset_account` for that `transfer_type`, so the button normally appears for a Transfer only when a value was already stored.

**Evidence** [share_transfer.js L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L17-L21) `<module>`; [share_transfer.js L72–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L72-L119) `<module>`; [share_transfer.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L83-L89) `<module>`

---

<a id="e-acc-pinv-je-809"></a>

### E-ACC-PINV-JE-809 · Share transfer form restrictions

`validation` · trigger `client:form` · applies to Share Transfer · confidence high

The form excludes company holders from both party pickers, limits the equity or liability account to leaf Equity or Liability accounts and the asset account to leaf Asset accounts, both of the company and in its default currency (these two account filters are installed by the handler of the company field, when a company is set), requires the asset account except for Transfer, and recalculates amount as number of shares times rate when either changes, provided the other is defined and not null.

**Conditions**

- These limits apply in the desk form only.

**Edge cases**

- The server does not repeat the picker filters.

**Formula**

amount = `no_of_shares` × `rate`

**Evidence** [share_transfer.js L6–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L6-L64) `<module>`; [share_transfer.js L67–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L67-L70) `<module>`

---
