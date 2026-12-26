---
title: "E-ACC-PINV-JE: rules 391 to 510"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 4 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

**Audit** round 3 (after the re-read): faithful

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

The Exchange Rate Revaluation Account schema specifies these fields and their constraints. It includes `balance_in_base_currency` (Currency, currency from company `default_currency`, read-only), `new_exchange_rate` (Float, required, precision 9), `new_balance_in_base_currency` (Currency, currency from company `default_currency`, read-only), `gain_loss` (Currency, currency from company `default_currency`, read-only), `new_balance_in_account_currency` (Currency, currency from `account_currency`, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-393](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-393).

**Evidence** [exchange_rate_revaluation_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.py#L8-L8) `<module>`; [exchange_rate_revaluation_account.json L79–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation_account/exchange_rate_revaluation_account.json#L79-L128) `<module>`

---

<a id="e-acc-pinv-je-396"></a>

### E-ACC-PINV-JE-396 · Invoice Discounting record identity

`data-model` · trigger `metadata` · applies to Invoice Discounting · confidence high

Invoice Discounting is a submittable transaction. Assign names with the series ACC-INV-DISC-.YYYY.-.#####. Metadata enables imports, bulk edits, change tracking. The form grants amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- Assign names with the series ACC-INV-DISC-.YYYY.-.#####.

**Evidence** [invoice_discounting.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L17-L17) `<module>`; [invoice_discounting.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L1-L12) `<module>`; [invoice_discounting.json L173–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L173-L205) `<module>`; [invoice_discounting.json L182–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.json#L182-L205) `<module>`

**Audit** round 1 (before the re-read): incomplete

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

The Invoice Discounting schema specifies these fields and their constraints. It includes `loan_start_date` (Date), `loan_period` (Int), `loan_end_date` (Date, read-only, excluded from copying), `company` (Link, target Company, required), `invoices` (Table, target Discounted Invoice, required), `total_amount` (Currency, currency from company `default_currency`, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-399](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-399).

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

**Audit** round 3 (after the re-read): faithful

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

The Journal Entry form defines `section_tax_withholding_entry` (Section Break). Display this section when `apply_tds` is set. The section carries a `collapsible_depends_on` expression (true when `apply_tds` is set and docstatus is 0), but it is not declared collapsible. The framework only evaluates that expression for collapsible sections, so it has no effect and the section is never collapsed by it.

**Conditions**

- Display this section when `apply_tds` is set.
- The `collapsible_depends_on` expression has no effect, because the section is not declared collapsible.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L601–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L601-L606) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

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

The Journal Entry schema specifies these fields and their constraints. It includes `title` (Data, hidden, excluded from copying, allowed on submitted records), `posting_date` (Date, required, excluded from copying), `company` (Link, target Company, required, remembers last selection), `finance_book` (Link, target Finance Book, read-only), `accounts` (Table, target Journal Entry Account, required), `user_remark` (Small Text, hidden, excluded from copying). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-407](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-407), [E-ACC-PINV-JE-408](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-408), [E-ACC-PINV-JE-409](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-409), [E-ACC-PINV-JE-410](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-410).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L95–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L95-L217) `<module>`

---

<a id="e-acc-pinv-je-438"></a>

### E-ACC-PINV-JE-438 · Journal Entry · total debit fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `total_debit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `total_credit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `total_amount_currency` (Link, target Currency, read-only, hidden, excluded from copying), `total_amount` (Currency, currency from `total_amount_currency`, read-only, hidden, excluded from copying), `total_amount_in_words` (Data, read-only, hidden, excluded from copying), `clearance_date` (Date, read-only, excluded from copying). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-411](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-411), [E-ACC-PINV-JE-412](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-412), [E-ACC-PINV-JE-413](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-413).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L218–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L218-L316) `<module>`

---

<a id="e-acc-pinv-je-439"></a>

### E-ACC-PINV-JE-439 · Journal Entry · bill no fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `bill_no` (Data), `bill_date` (Date), `due_date` (Date), `pay_to_recd_from` (Data, excluded from copying, allowed on submitted records), `letter_head` (Link, target Letter Head, allowed on submitted records), `select_print_heading` (Link, target Print Heading, excluded from copying, allowed on submitted records). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-416](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-416), [E-ACC-PINV-JE-417](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-417), [E-ACC-PINV-JE-418](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-418), [E-ACC-PINV-JE-419](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-419).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L340–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L340-L437) `<module>`

---

<a id="e-acc-pinv-je-440"></a>

### E-ACC-PINV-JE-440 · Journal Entry · mode of payment fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `mode_of_payment` (Link, target Mode of Payment), `payment_order` (Link, target Payment Order, read-only, excluded from copying), `auto_repeat` (Link, target Auto Repeat, read-only, excluded from copying, allowed on submitted records), `amended_from` (Link, target Journal Entry, read-only, excluded from copying, ignores user permissions), `from_template` (Link, target Journal Entry Template, excluded from copying), `process_deferred_accounting` (Link, target Process Deferred Accounting, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-420](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-420), [E-ACC-PINV-JE-421](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-421), [E-ACC-PINV-JE-422](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-422), [E-ACC-PINV-JE-423](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-423), [E-ACC-PINV-JE-424](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-424).

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L446–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L446-L547) `<module>`

---

<a id="e-acc-pinv-je-441"></a>

### E-ACC-PINV-JE-441 · Journal Entry · get balance for periodic accounting fields

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

The Journal Entry schema specifies these fields and their constraints. It includes `get_balance_for_periodic_accounting` (Button), `tax_withholding_group` (Link, target Tax Withholding Group). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-430](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-430), [E-ACC-PINV-JE-431](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-431).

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

The journal account `reference_due_date` is a Date field excluded from copies. The display condition passes the reference type string as the collection to `in_list` and the array containing Expense Claim, Asset, Employee Loan, Employee Advance and Bank Transaction as the search value. For ordinary select values the string does not contain the entire comma-joined array, so every populated choice passes, even the individually named types.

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

The Journal Entry Account schema specifies these fields and their constraints. It includes `account` (Link, target Account, required), `account_type` (Data, hidden), `party_type` (Link, target DocType), `party` (Dynamic Link, target determined by `party_type`), `account_currency` (Link, target Currency, read-only), `exchange_rate` (Float, precision 9). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-443](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-443).

**Evidence** [journal_entry_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.py#L8-L8) `<module>`; [journal_entry_account.json L45–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L45-L126) `<module>`

---

<a id="e-acc-pinv-je-449"></a>

### E-ACC-PINV-JE-449 · Journal Entry Account · debit in account currency fields

`data-model` · trigger `metadata` · applies to Journal Entry Account · confidence high

The Journal Entry Account schema specifies these fields and their constraints. It includes `debit_in_account_currency` (Currency, currency from `account_currency`), `debit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `credit_in_account_currency` (Currency, currency from `account_currency`), `credit` (Currency, currency from company `default_currency`, read-only, excluded from copying), `reference_name` (Dynamic Link, target determined by `reference_type`, excluded from copying), `project` (Link, target Project, allowed on submitted records). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-445](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-445).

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

**Audit** round 1 (before the re-read): incomplete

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

The Journal Entry Template schema specifies these fields and their constraints. It includes `company` (Link, target Company, required, remembers last selection), `accounts` (Table, target Journal Entry Template Account), `template_title` (Data, required, unique). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-455](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-455), [E-ACC-PINV-JE-456](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-456).

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L36–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L36-L78) `<module>`

---

<a id="e-acc-pinv-je-459"></a>

### E-ACC-PINV-JE-459 · Journal Entry Template Account record identity

`data-model` · trigger `metadata` · applies to Journal Entry Template Account · confidence high

Journal Entry Template Account is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables change tracking.

**Conditions**

- Journal Entry Template Account is a child table without independent permission rows.

**Evidence** [journal_entry_template_account.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.py#L9-L9) `<module>`; [journal_entry_template_account.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.json#L1-L7) `<module>`; [journal_entry_template_account.json L61–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template_account/journal_entry_template_account.json#L61-L75) `<module>`

**Audit** round 1 (before the re-read): faithful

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

Opening Invoice Creation Tool is a singleton without submission. No explicit naming pattern is defined here. Metadata enables change tracking and quick entry. It sets the `allow_copy` flag, which despite its name hides copying, and `hide_toolbar`, which hides the sidebar, menu and comments. The form grants create, email, print, read, share, write at the default permission level to System Manager.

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

The Opening Invoice Creation Tool schema specifies these fields and their constraints. It includes `company` (Link, target Company, required, remembers last selection), `invoices` (Table, target Opening Invoice Creation Tool Item, required, bulk editable), `cost_center` (Link, target Cost Center), `project` (Link, target Project). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-463](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-463), [E-ACC-PINV-JE-464](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-464).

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

### E-ACC-PINV-JE-471 · Opening Invoice Creation Tool Item · outstanding amount and quantity

`data-model` · trigger `client` · applies to Opening Invoice Creation Tool Item · confidence high

The Opening Invoice Creation Tool Item form defines `outstanding_amount` (Currency, currency from currency, required, default 0) and `qty` (Data, default 1, optional). The quantity help text requires a positive value.

**Evidence** [opening_invoice_creation_tool_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.py#L8-L8) `<module>`; [opening_invoice_creation_tool_item.json L88–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool_item/opening_invoice_creation_tool_item.json#L88-L107) `<module>`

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

**Audit** round 1 (before the re-read): incomplete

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

The Opening Invoice Creation Tool Item schema specifies these fields and their constraints. It includes `party_type` (Link, target DocType, read-only, hidden), `temporary_opening_account` (Link, target Account), `currency` (Link, target Currency), `cost_center` (Link, target Cost Center), `invoice_number` (Data), `party_name` (Data). The outstanding currency defaults to the company currency. The invoice number identifies the earlier system’s invoice. Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-468](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-468), [E-ACC-PINV-JE-469](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-469), [E-ACC-PINV-JE-470](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-470), [E-ACC-PINV-JE-471](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-471), [E-ACC-PINV-JE-473](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-473).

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

<a id="e-acc-pinv-je-481"></a>

### E-ACC-PINV-JE-481 · Purchase Invoice access for Manufacturing Manager, Quality Manager, Stock Manager

`permission` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice permission table grants select at the default permission level to Manufacturing Manager, Quality Manager, Stock Manager.

**Conditions**

- The applicable role is Manufacturing Manager or Quality Manager or Stock Manager.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---

<a id="e-acc-pinv-je-482"></a>

### E-ACC-PINV-JE-482 · Purchase Invoice · naming series

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `naming_series` (Select, choices ACC-PINV-.YYYY.-, ACC-PINV-RET-.YYYY.-, required, excluded from copying, set once).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L216-L227) `<module>`

---

<a id="e-acc-pinv-je-483"></a>

### E-ACC-PINV-JE-483 · Purchase Invoice · supplier name

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `supplier_name` (Data, read-only, fetched from supplier.`supplier_name`). Display this field when supplier is set.

**Conditions**

- Display this field when supplier is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L240–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L240-L251) `<module>`

---

<a id="e-acc-pinv-je-484"></a>

### E-ACC-PINV-JE-484 · Purchase Invoice · tax id

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `tax_id` (Read Only, read-only, fetched from supplier.`tax_id`).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L252–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L252-L259) `<module>`

---

<a id="e-acc-pinv-je-485"></a>

### E-ACC-PINV-JE-485 · Purchase Invoice · is paid

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `is_paid` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L269–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L269-L275) `<module>`

---

<a id="e-acc-pinv-je-486"></a>

### E-ACC-PINV-JE-486 · Purchase Invoice · is return

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `is_return` (Check, excluded from copying, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L276–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L276-L283) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-487"></a>

### E-ACC-PINV-JE-487 · Purchase Invoice · apply tds

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `apply_tds` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L284–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L284-L290) `<module>`

---

<a id="e-acc-pinv-je-488"></a>

### E-ACC-PINV-JE-488 · Purchase Invoice · posting date

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `posting_date` (Date, required, default Today).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L313–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L313-L325) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-489"></a>

### E-ACC-PINV-JE-489 · Purchase Invoice · posting time

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `posting_time` (Time, excluded from copying, default Now).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L326–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L326-L335) `<module>`

---

<a id="e-acc-pinv-je-490"></a>

### E-ACC-PINV-JE-490 · Purchase Invoice · set posting time

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `set_posting_time` (Check, default 0). Display this field when docstatus is 0.

**Conditions**

- Display this field when docstatus is 0.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L336–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L336-L344) `<module>`

---

<a id="e-acc-pinv-je-491"></a>

### E-ACC-PINV-JE-491 · Purchase Invoice · sb 14

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `sb_14` (Section Break). Display this section when `on_hold` is set. The section is collapsible. It starts expanded when `on_hold` is set, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- Display this section when `on_hold` is set.
- The section is expanded when `on_hold` is set; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L357–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L357-L364) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-pinv-je-492"></a>

### E-ACC-PINV-JE-492 · Purchase Invoice · on hold

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `on_hold` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L365–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L365-L370) `<module>`

---

<a id="e-acc-pinv-je-493"></a>

### E-ACC-PINV-JE-493 · Purchase Invoice · release date

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `release_date` (Date). Display this field when `on_hold` is set.

**Conditions**

- Display this field when `on_hold` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L371–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L371-L378) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-494"></a>

### E-ACC-PINV-JE-494 · Purchase Invoice · hold comment

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `hold_comment` (Small Text). Display this field when `on_hold` is set.

**Conditions**

- Display this field when `on_hold` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L383–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L383-L388) `<module>`

---

<a id="e-acc-pinv-je-495"></a>

### E-ACC-PINV-JE-495 · Purchase Invoice · supplier invoice details

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `supplier_invoice_details` (Section Break). The section is collapsible. It starts expanded when `posting_date` is set, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- The section is expanded when `posting_date` is set; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L389–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L389-L395) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`; [layout.js L826–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L826-L833) `<module>`

---

<a id="e-acc-pinv-je-496"></a>

### E-ACC-PINV-JE-496 · Purchase Invoice · return against

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `return_against` (Link, target Purchase Invoice, read-only, excluded from copying). Display this field when `return_against` is set.

**Conditions**

- Display this field when `return_against` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L423–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L423-L433) `<module>`

---

<a id="e-acc-pinv-je-497"></a>

### E-ACC-PINV-JE-497 · Purchase Invoice · update billed amount in purchase order

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `update_billed_amount_in_purchase_order` (Check, default 0). Display this field when `is_return` is set.

**Conditions**

- Display this field when `is_return` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L434-L440) `<module>`

---

<a id="e-acc-pinv-je-498"></a>

### E-ACC-PINV-JE-498 · Purchase Invoice · update billed amount in purchase receipt

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `update_billed_amount_in_purchase_receipt` (Check, default 1). Display this field when `is_return` is set.

**Conditions**

- Display this field when `is_return` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L441–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L441-L447) `<module>`

---

<a id="e-acc-pinv-je-499"></a>

### E-ACC-PINV-JE-499 · Purchase Invoice · currency and price list

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `currency_and_price_list` (Section Break). The section is collapsible. It starts expanded when currency is set and differs from the company currency, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- The section is expanded when currency is set and differs from the company currency; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L512–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L512-L519) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-pinv-je-500"></a>

### E-ACC-PINV-JE-500 · Purchase Invoice · currency

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `currency` (Link, target Currency). Lock this field when `inter_company_invoice_reference` is set.

**Conditions**

- Lock this field when `inter_company_invoice_reference` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L520-L529) `<module>`

---

<a id="e-acc-pinv-je-501"></a>

### E-ACC-PINV-JE-501 · Purchase Invoice · ignore pricing rule

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `ignore_pricing_rule` (Check, default 0). This control uses permission level 1, for which Accounts Manager has read and write access.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L565–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L565-L572) `<module>`; [purchase_invoice.json L1724–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1724-L1795) `<module>`

---

<a id="e-acc-pinv-je-502"></a>

### E-ACC-PINV-JE-502 · Purchase Invoice · set warehouse

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `set_warehouse` (Link, target Warehouse). Display this field when `update_stock` is set.

**Conditions**

- Display this field when `update_stock` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L579–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L579-L586) `<module>`

---

<a id="e-acc-pinv-je-503"></a>

### E-ACC-PINV-JE-503 · Purchase Invoice · rejected warehouse

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `rejected_warehouse` (Link, target Warehouse, excluded from copying, ignores user permissions). Display this field when `update_stock` is set.

**Conditions**

- Display this field when `update_stock` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L587–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L587-L596) `<module>`

---

<a id="e-acc-pinv-je-504"></a>

### E-ACC-PINV-JE-504 · Purchase Invoice · is subcontracted

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `is_subcontracted` (Check, read-only, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L601–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L601-L608) `<module>`

---

<a id="e-acc-pinv-je-505"></a>

### E-ACC-PINV-JE-505 · Purchase Invoice · update stock

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `update_stock` (Check, default 0). Display this field when no item has `pr_detail`.

**Conditions**

- Display this field when no item has `pr_detail`.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L616–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L616-L625) `<module>`

---

<a id="e-acc-pinv-je-506"></a>

### E-ACC-PINV-JE-506 · Purchase Invoice · raw materials supplied

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `raw_materials_supplied` (Section Break). The section is collapsible. It starts expanded when `supplied_items` has at least one row, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- The section is expanded when `supplied_items` has at least one row; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L655–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L655-L661) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`; [layout.js L826–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L826-L833) `<module>`

---

<a id="e-acc-pinv-je-507"></a>

### E-ACC-PINV-JE-507 · Purchase Invoice · supplied items

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `supplied_items` (Table, target Purchase Receipt Item Supplied, excluded from copying). Display this field when `update_stock` is set.

**Conditions**

- Display this field when `update_stock` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L662–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L662-L669) `<module>`

---

<a id="e-acc-pinv-je-508"></a>

### E-ACC-PINV-JE-508 · Purchase Invoice · total net weight

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `total_net_weight` (Float, read-only). Display this field when `total_net_weight` is set.

**Conditions**

- Display this field when `total_net_weight` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L719–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L719-L726) `<module>`

---

<a id="e-acc-pinv-je-509"></a>

### E-ACC-PINV-JE-509 · Purchase Invoice · apply discount on

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `apply_discount_on` (Select, choices blank, Grand Total, Net Total, default Grand Total).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L864–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L864-L871) `<module>`

---

<a id="e-acc-pinv-je-510"></a>

### E-ACC-PINV-JE-510 · Purchase Invoice · base rounding adjustment

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `base_rounding_adjustment` (Currency, currency from company `default_currency`, read-only, excluded from copying). Display this field when `disable_rounded_total` is unset.

**Conditions**

- Display this field when `disable_rounded_total` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L907–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L907-L916) `<module>`

---
