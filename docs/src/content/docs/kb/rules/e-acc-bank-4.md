---
title: "E-ACC-BANK: rules 361 to 430"
description: "Rule catalogue for Banking, statement import and bank reconciliation, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Banking, statement import and bank reconciliation](/kb/accounting/e-acc-bank/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-bank-361"></a>

### E-ACC-BANK-361 · Exchange lookup precedence

`calculation` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Missing currencies return no value and equal valid currencies return unity. Normalize the date, using today for a missing day. Look up the latest stored direct rate through that day, breaking ties by descending name, then the reverse direction. Buying or selling filters require that flag and prefer records with the other flag off on equal dates, swapping flags for reverse lookup. A non-null direct value wins even if zero. After a miss in both directions return zero when external exchange is disabled.

**Conditions**

- Both currencies are valid and different for lookup.
- With stale rates disallowed the stored date must strictly exceed the transaction day minus the configured age.

**Settings**

- Accounts Settings `allow_stale` removes the lower date bound, otherwise `stale_days` determines it.
- Currency Exchange Settings `disabled` stops further retrieval.

**Refused when**

- A nonstring or unknown currency is rejected.
- A missing normalized date causes an invalid date error.

**Formula**

Reverse conversion = 1 ÷ reverse rate when truthy.

**Evidence** [bank_reconciliation_tool.py L1051–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1051-L1066) `set_multi_currency_amounts`; [utils.py L66–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L137) `<module>`; [data.py L119–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L129) `getdate`

**Tests cited** `TestCurrencyExchangeSettings.test_website_user_can_use_local_rates_but_not_request_provider`

---

<a id="e-acc-bank-362"></a>

### E-ACC-BANK-362 · Pegged currency paths

`calculation` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

When enabled load peg bases and numeric ratios. For two pegged currencies sharing a base use unity as the base conversion, otherwise recursively look up the dated conversion between bases and abandon this path if unavailable. When only the source is pegged directly to the target return its ratio. When only the target is pegged directly to the source return its reciprocal. Other cases or falsy results proceed to provider lookup.

**Conditions**

- Pegged retrieval is enabled and stored rates did not resolve the pair.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` enables peg resolution.

**Formula**

Two pegs give target ratio × base conversion ÷ source ratio.

**Evidence** [bank_reconciliation_tool.py L1051–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1051-L1066) `set_multi_currency_amounts`; [utils.py L20–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L20-L63) `<module>`; [utils.py L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L139-L144) `get_exchange_rate`

---

<a id="e-acc-bank-363"></a>

### E-ACC-BANK-363 · Fetch provider rate

`integration` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Use a site cache key by original date and currency pair. A falsy cache hit requires a system user to request a fresh rate. Substitute peg bases where present, URL-encode endpoint substitutions, format parameter values, issue GET, check status, decode JSON and follow formatted result keys. Reject booleans before float conversion and cache only positive finite results for 21600 seconds.

**Conditions**

- No prior path resolved the rate and the cached value is falsy for a live request.

**Settings**

- Site `currency_exchange_request_timeout` defaults to 10 seconds when falsy.

**Refused when**

- A nonsystem user cannot initiate the external request.
- Boolean responses are rejected as invalid.
- Nonpositive or nonfinite rates cause retrieval failure.
- Other provider failures are logged, prompt for manual entry and yield zero.

**Evidence** [bank_reconciliation_tool.py L1051–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1051-L1066) `set_multi_currency_amounts`; [utils.py L146–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L146-L188) `get_exchange_rate`; [utils.py L201–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L201-L218) `<module>`

**Tests cited** `TestCurrencyExchangeSettings.test_website_user_can_use_local_rates_but_not_request_provider`, `TestCurrencyExchangeSettings.test_provider_cache_is_isolated_between_sites`

---

<a id="e-acc-bank-364"></a>

### E-ACC-BANK-364 · Adjust provider rate

`calculation` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Convert the cached or retrieved value to a float and recheck positivity and finiteness before peg adjustment. Apply target multiplication before source division. Return the converted numeric value. Permission failures propagate while other failures log and return zero.

**Conditions**

- Peg adjustments require enabled pegging and membership of the corresponding currency.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` enables both adjustments.

**Refused when**

- Invalid numeric rates are rejected with manual rate guidance.
- Permission errors are rethrown.
- Other conversion errors prompt for manual entry and yield zero.

**Formula**

Rate = provider value × applicable target ratio ÷ applicable source ratio, with omitted ratios treated as unity.

**Evidence** [bank_reconciliation_tool.py L1051–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1051-L1066) `set_multi_currency_amounts`; [utils.py L190–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L190-L210) `get_exchange_rate`

**Tests cited** `TestCurrencyExchangeSettings.test_website_user_can_use_local_rates_but_not_request_provider`, `TestCurrencyExchangeSettings.test_provider_cache_is_isolated_between_sites`

---

<a id="e-acc-bank-365"></a>

### E-ACC-BANK-365 · Accounting period exception

`validation` · trigger `validate` · applies to Bank Clearance · confidence high

Bank Clearance is listed among document types for closed periods and appears as closed by default in the selection list. Its accounting period validation handler returns immediately without applying a period restriction.

**Conditions**

- The validated type is Bank Clearance.

**Evidence** [bank_clearance.py L19–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L19-L40) `<module>`; [hooks.py L406–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L410) `<module>`; [hooks.py L437–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L437-L439) `<module>`; [accounting_period.py L85–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L85-L95) `AccountingPeriod`; [accounting_period.py L109–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L109-L111) `validate_accounting_period_on_doc_save`

---

<a id="e-acc-bank-366"></a>

### E-ACC-BANK-366 · Party type search

`defaulting` · trigger `client` · applies to Bank Account · confidence high

The account form requests party types ordered by name without supplying an account filter. In English search the specified field for the entered substring and paginate in the query. Other languages search translated names case-insensitively and then slice by start and page length. No matches return an empty list.

**Conditions**

- No ledger filter is supplied by this form and the language selects the search path.

**Evidence** [bank_account.js L15–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.js#L15-L19) `<module>`; [party_type.py L34–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L34-L68) `get_party_type`

---

<a id="e-acc-bank-367"></a>

### E-ACC-BANK-367 · Ledger starting figure

`calculation` · trigger `called-by:get_account_balance` · applies to Bank Reconciliation Tool · confidence high

The starting figure is the ledger balance from uncancelled GL entries of the company posted through the requested date, excluding entries that carry a finance book, in the ledger’s account currency. The user needs read rights on the account unless a bypass flag applies. The balance service can pick up party filters from the request parameters, and then requires read access to that party. If no fiscal year covers a requested date that is today or earlier, the result is zero; if the uncovered date is in the future, the fiscal year of today is looked up instead, which raises an error when there is none. An empty total gives zero.

**Conditions**

- The tool supplies the bank ledger, cutoff and company and leaves account-currency mode enabled.
- The ledger is a leaf and no finance book is requested.

**Settings**

- A nonempty `currency_precision` default is taken as an integer, including zero. Otherwise precision follows `number_format` with a two-place fallback.

**Refused when**

- Without a permission bypass an unreadable ledger prevents calculation.
- An unreadable supplied party blocks a party-filtered balance.
- A future cutoff with no fiscal year for it or for today raises a fiscal year error.

**Formula**

Balance = sum of individually rounded account-currency debits − sum of individually rounded account-currency credits.

**Evidence** [bank_reconciliation_tool.py L120–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L120-L122) `get_account_balance`; [utils.py L200–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L248) `get_balance_on`; [utils.py L268–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L287) `get_balance_on`; [utils.py L303–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L343) `get_balance_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [utils.py L133–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L133-L143) `get_fiscal_years`

---

<a id="e-acc-bank-368"></a>

### E-ACC-BANK-368 · Historical party ledger choice

`defaulting` · trigger `called-by:get_party_account` · applies to Bank Reconciliation Tool · confidence high

Look up one submitted uncancelled GL Entry for the company, party type and party to determine historical currency. If that currency exists and the candidate account is absent or differs in currency, query one qualifying historical ledger separately. Cache by party type, name and company, regenerating null results.

**Conditions**

- A historical currency exists and the candidate is missing or has another currency.

**Porting notes**

- Neither lookup declares ordering, so multiple eligible ledgers can give inconsistent results.

**Evidence** [bank_reconciliation_tool.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L392-L397) `create_payment_entry_bts`; [party.py L554–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L554-L560) `find_party_account`; [party.py L621–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L666) `<module>`

---

<a id="e-acc-bank-369"></a>

### E-ACC-BANK-369 · Company-restricted party masters

`validation` · trigger `validate` · applies to Bank Account, Bank Transaction, Bank Transaction Rule · confidence high

The common validation hook exempts Bank Transaction. For other nonexempt documents whose type is not flagged as closed to user creation and has a populated Company link named `company`, collect direct and dynamic Item, Customer and Supplier references on the document and child rows. A restricted master must allow the selected company. Match dynamic links only for the corresponding type.

**Conditions**

- The type is not exempt, is not flagged `in_create` and has a populated Company link.
- A referenced master has `restrict_to_companies` enabled.

**Refused when**

- Blocked master names are reported together with the company that cannot use them.

**Evidence** [bank_account.py L28–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L28-L46) `<module>`; [bank_transaction.py L25–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L25-L49) `<module>`; [bank_transaction_rule.py L73–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L73-L86) `<module>`; [hooks.py L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L436) `<module>`; [company_restriction.py L14–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L14-L34) `<module>`; [company_restriction.py L201–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L201-L212) `get_master_links`; [company_restriction.py L244–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L244-L312) `<module>`

---

<a id="e-acc-bank-370"></a>

### E-ACC-BANK-370 · Visibility through party links

`permission` · trigger `called-by:has_inherited_permission` · applies to Bank Account, Bank Guarantee, Bank Transaction, Bank Transaction Rule · confidence high

For nonsingleton parent records, apply company permissions inherited through direct or matching dynamic customer, supplier or item links. A restricted linked master must share an allowed company for its type. Blank links and absent user company restrictions impose no extra filter. The list check limits criteria to master types having restriction rows. The document check collects references from the parent only.

**Conditions**

- The parent is neither a restricted master type nor a singleton or child.
- The relevant master type has user company restrictions and the linked master is restricted.

**Refused when**

- A restricted linked master outside all allowed companies denies document permission.

**Edge cases**

- The save-time exemption for Bank Transaction is not applied by these list and document permission filters.

**Evidence** [bank_account.py L42–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L42-L45) `<module>`; [bank_guarantee.py L28–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L28-L41) `<module>`; [bank_transaction.py L41–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L41-L44) `<module>`; [bank_transaction_rule.py L77–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L77-L82) `<module>`; [hooks.py L368–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L368-L368) `<module>`; [hooks.py L389–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L389-L389) `<module>`; [company_restriction.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L14-L14) `<module>`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [company_restriction.py L137–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L137-L212) `<module>`; [company_restriction.py L283–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L283-L312) `<module>`

---

<a id="e-acc-bank-371"></a>

### E-ACC-BANK-371 · Matching currency fallback

`defaulting` · trigger `called-by:get_matching_queries` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Resolve the bank ledger currency through a local cache keyed by account. If the account has no currency, use its company default. A missing account returns no currency without querying.

**Conditions**

- The fallback requires a ledger with a falsy currency.

**Evidence** [bank_reconciliation_tool.py L1516–1519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1516-L1519) `get_matching_queries`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-bank-372"></a>

### E-ACC-BANK-372 · Payment amendment clearance

`state` · trigger `called-by:copy_doc` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

A Payment Entry can have its clearance date written through reconciliation. Its read-only date is visible for submitted documents and excluded from copies. A new amendment therefore starts without the prior clearance date.

**Conditions**

- The payment is copied to create an amendment.

**Evidence** [bank_transaction.py L262–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L262-L279) `BankTransaction.clear_linked_payment_entry`; [payment_entry.json L432–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.json#L432-L440) `<module>`

**Tests cited** `TestBankTransaction.test_clearance_date_cleared_on_amend`

---

<a id="e-acc-bank-373"></a>

### E-ACC-BANK-373 · Journal cheque guards

`validation` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

When a generated journal is submitted, Bank Entry requires both cheque number and date. For all journal types a supplied cheque date requires a number. Check these before building GL entries.

**Conditions**

- The journal is being submitted.
- Bank Entry or a supplied cheque date activates a reference check.

**Refused when**

- A Bank Entry missing either reference value prompts for both.
- A supplied date without a number prompts for the missing number.

**Evidence** [bank_reconciliation_tool.py L330–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L330-L341) `create_journal_entry_bts`; [bank_reconciliation_tool.py L874–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L874-L875) `create_bank_entry_and_reconcile`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L683–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L683-L692) `JournalEntry.validate_cheque_info`

---

<a id="e-acc-bank-374"></a>

### E-ACC-BANK-374 · Payment counterpart checks

`validation` · trigger `validate` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

An internal transfer cannot have the same nonempty source and destination. A supplied party type must exist. For a nonemployee party with a party ledger, require its type to match the party type’s configured account type unless booking advances separately or using Equity for a shareholder. A supplied party must exist.

**Conditions**

- Transfer equality is checked only for a truthy source.
- Type and party checks require their respective inputs.
- Ledger comparison excludes Employees and has the stated exceptions.

**Refused when**

- An identical transfer pair requires two different accounts.
- An unknown party type is rejected.
- Incompatible ledger and party types prompt a mismatch error.
- An unknown party is reported missing.

**Evidence** [bank_reconciliation_tool.py L415–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L415-L426) `create_payment_entry_bts`; [bank_reconciliation_tool.py L659–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L659-L670) `create_internal_transfer`; [payment_entry.py L178–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L178-L188) `PaymentEntry.validate`; [payment_entry.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L729-L753) `PaymentEntry`

**Tests cited** `TestBankReconciliationTool.test_create_internal_transfer_refuses_counterpart_outside_account_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_counterpart_outside_company_fence`, `TestBankReconciliationTool.test_create_internal_transfer_refuses_non_dimension_fields`

---

<a id="e-acc-bank-375"></a>

### E-ACC-BANK-375 · Payment rate and amount guards

`validation` · trigger `validate` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

During payment validation without a reference override, a domestic source gets unity, otherwise a missing source rate is looked up for posting date. Equal ledger currencies copy source rate to target. For different currencies a supplied target rate survives, otherwise a target account prompts for lookup. Convert paid amount, received amount, source rate and target rate to numbers in order and require each to be positive.

**Conditions**

- Both exchange rates and both amounts must be positive.
- Fallback rate lookup requires the respective account and an absent rate.

**Refused when**

- A zero or unconvertible required amount or rate is reported missing.
- A negative amount or rate prompts for a positive value.

**Evidence** [bank_reconciliation_tool.py L642–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L642-L670) `create_internal_transfer`; [bank_reconciliation_tool.py L415–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L415-L426) `create_payment_entry_bts`; [payment_entry.py L187–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L187-L188) `PaymentEntry.validate`; [payment_entry.py L755–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L755-L789) `PaymentEntry`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_bulk_pay_converts_and_balances`

---

<a id="e-acc-bank-376"></a>

### E-ACC-BANK-376 · Base payment amounts

`calculation` · trigger `validate` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For equal currencies except internal transfers set received equal to paid before base conversion. Reject a larger received amount in equal currencies. Start base figures and difference at zero and convert each truthy amount at the corresponding rate with independent field precision.

**Conditions**

- The currency equality override excludes internal transfers.
- The upper bound applies to all equal-currency payments.

**Refused when**

- A same-currency receipt above the payment causes a validation error.

**Formula**

Base paid = round(paid × source rate, base paid precision). Base received = round(received × target rate, base received precision).

**Evidence** [bank_reconciliation_tool.py L415–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L415-L426) `create_payment_entry_bts`; [payment_entry.py L191–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L191-L196) `PaymentEntry.validate`; [payment_entry.py L1186–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1186-L1200) `PaymentEntry`; [payment_entry.py L1224–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1224-L1235) `PaymentEntry.set_amounts_in_company_currency`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`

---

<a id="e-acc-bank-377"></a>

### E-ACC-BANK-377 · After-tax matching basis

`calculation` · trigger `validate` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Sum base taxes outside the paid amount, negating Deduct rows and adding all others. Add this signed sum to each base amount and the corresponding converted tax to each ledger amount. Round all four outputs separately using their destination field precisions.

**Conditions**

- Only taxes with `included_in_paid_amount` false enter the adjustment.

**Formula**

After-tax paid = round(paid + tax ÷ source rate). After-tax received = round(received + tax ÷ target rate). Each after-tax base amount = round(base principal + tax).

**Evidence** [bank_reconciliation_tool.py L1626–1630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1626-L1630) `get_pe_matching_query`; [payment_entry.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L193-L194) `PaymentEntry.validate`; [payment_entry.py L1202–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1202-L1222) `PaymentEntry.set_amounts_after_tax`

**Tests cited** `TestBankReconciliationTool.test_deposit_matches_amount_received_in_bank_account`, `TestBankReconciliationTool.test_withdrawal_matches_amount_paid_from_bank_account`

---

<a id="e-acc-bank-378"></a>

### E-ACC-BANK-378 · Payment reference and difference

`validation` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Payment validation checks the target account for Receive and the source otherwise. A Bank ledger on that side requires both reference fields. On submission require a zero difference before ledger posting.

**Conditions**

- The account type Bank activates the reference requirement.
- Submission checks the remaining difference regardless of account type.

**Refused when**

- An absent bank reference number or date prompts for both.
- A nonzero difference blocks payment submission until balanced.

**Evidence** [bank_reconciliation_tool.py L415–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L415-L426) `create_payment_entry_bts`; [bank_reconciliation_tool.py L669–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L669-L670) `create_internal_transfer`; [payment_entry.py L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L194-L196) `PaymentEntry.validate`; [payment_entry.py L1437–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1437-L1443) `PaymentEntry.validate_transaction_reference`; [payment_entry.py L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L266-L273) `PaymentEntry.on_submit`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`, `TestBankReconciliationTool.test_multi_currency_bulk_pay_converts_and_balances`

---

<a id="e-acc-bank-379"></a>

### E-ACC-BANK-379 · Generated journal ledger values

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Start with company transaction currency and unit rate. In multi-currency mode adopt the first foreign row’s currency and rate. Include rows with a debit or credit, plus zero rows for Exchange Gain Or Loss. Round base and ledger debit and credit independently at each field’s precision. Retain party, cost center, project, finance book and references and join nonempty row and journal remarks with a newline. Advance references identify the journal itself as the against voucher and retain the advance separately.

**Conditions**

- The journal submits and a row has a nonzero side or the exchange gain or loss subtype.
- The first foreign row controls multi-currency conversion.

**Formula**

Transaction side = rounded ledger side when currencies match, otherwise rounded base side ÷ transaction rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Journal debit ledger | Journal credit ledger | Rounded company and account figures plus transaction currency equivalents | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L319–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L319-L341) `create_journal_entry_bts`; [bank_reconciliation_tool.py L857–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L857-L875) `create_bank_entry_and_reconcile`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1252) `JournalEntry.build_gl_map`

**Tests cited** `TestBankReconciliationTool.test_journal_entry_bts_rounds_the_foreign_amount`

---

<a id="e-acc-bank-380"></a>

### E-ACC-BANK-380 · Payment bank legs

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For Pay and Internal Transfer credit the source with paid amounts, using the party or transfer destination as contra and setting net presentation. For Receive and Internal Transfer debit the destination with received amounts against the party or transfer source. Both sides carry cost center. Transfers produce both legs.

**Conditions**

- The voucher is a payment, receipt or internal transfer and the corresponding side applies.

**Formula**

Transaction amount = account amount if account and transaction currencies agree, otherwise corresponding base amount ÷ transaction exchange rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Destination on receipt or transfer | Source on payment or transfer | Received or paid amount in ledger currency and its corresponding base amount | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L408–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L408-L426) `create_payment_entry_bts`; [bank_reconciliation_tool.py L662–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L662-L670) `create_internal_transfer`; [payment_entry.py L1506–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1525) `PaymentEntry.build_gl_map`; [payment_entry.py L1793–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1793-L1828) `PaymentEntry.add_bank_gl_entries`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`, `TestBankReconciliationTool.test_multi_currency_bulk_pay_converts_and_balances`, `TestBankReconciliationTool.test_create_bulk_internal_transfer_refuses_transaction_outside_company_fence`

---

<a id="e-acc-bank-381"></a>

### E-ACC-BANK-381 · Payment unallocated party leg

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Without a party ledger skip the party leg. For a nonzero unallocated payment balance credit the source party on Receive and debit the destination party on Pay against the bank. Use the payment’s remaining party amount, distinct from the statement remainder. When advances use a separate account, set the payment as its own against voucher.

**Conditions**

- The payment has a party ledger and a truthy unallocated amount.

**Formula**

Base = payment remainder × source rate for Receive or target rate for Pay. Transaction value = remainder in matching currency, otherwise base ÷ transaction rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party on Pay | Party on Receive | Unallocated party-currency amount with company and transaction equivalents | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L392–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L392-L426) `create_payment_entry_bts`; [payment_entry.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L163-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L1546–1568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1568) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1638–1670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1638-L1670) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`

---

<a id="e-acc-bank-382"></a>

### E-ACC-BANK-382 · Payment allocation to references

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For each supplied payment reference normally credit the party for Receive or debit for Pay. Reverse the initial side for a negative sales or purchase invoice allocation when paying a Receivable or receiving a Payable. Fall back to the sales invoice cost center when missing. Advance references and separate advance booking point the against voucher to the payment, otherwise to the reference. For nonadvances calculate exchange difference against the reference rate, defaulting a null rate to unity.

**Conditions**

- There is a party account and a supplied reference.
- Negative invoice allocations reverse initial sides only for the specified account and direction pairs.

**Edge cases**

- Every reference row is stamped with the target exchange rate as its transaction exchange rate.

**Formula**

Company allocation = round(allocation × party-side rate, base paid precision). Reference difference = company allocation − round(allocation × reference rate, same precision). Transaction amount = party allocation in matching currency, otherwise company allocation ÷ transaction rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for ordinary Pay or reversed Receive | Party for ordinary Receive or reversed Pay | Signed reference allocation and its base equivalent before sign normalization | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L1022–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1022-L1030) `create_payment_entry_and_reconcile`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1546–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1557) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1570–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1570-L1636) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1606–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1606-L1609) `PaymentEntry.add_party_gl_entries`

---

<a id="e-acc-bank-383"></a>

### E-ACC-BANK-383 · Exchange deduction posting

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Skip zero deductions. A nonzero exchange difference enters as a signed debit to its deduction ledger with the row cost center, against party or source. A negative debit becomes a credit during ledger normalization. Require company currency for the deduction account.

**Conditions**

- A nonzero deduction exists and its account currency matches the company.

**Refused when**

- A foreign deduction ledger is refused with the required currency.

**Formula**

Transaction deduction = signed deduction ÷ transaction exchange rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Exchange loss for a positive difference | Exchange gain for a negative difference | Absolute base paid less base received difference after deduction rounding | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L1068–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1068-L1075) `set_multi_currency_amounts`; [payment_entry.py L1330–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1346) `PaymentEntry.set_exchange_gain_loss`; [payment_entry.py L1367–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1367-L1376) `PaymentEntry.set_exchange_gain_loss`; [payment_entry.py L1895–1917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1895-L1917) `PaymentEntry.add_deductions_gl_entries`; [general_ledger.py L401–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L424) `toggle_debit_credit_if_negative`

**Tests cited** `TestBankReconciliationTool.test_multi_currency_pay_converts_and_balances`, `TestBankReconciliationTool.test_multi_currency_receive_converts_and_balances`, `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`

---

<a id="e-acc-bank-384"></a>

### E-ACC-BANK-384 · Tax legs of supplied payment

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

Require a company-currency tax account. For Pay and Internal Transfer debit Add tax and credit other tax. Reverse those sides for Receive. The tax leg uses tax amount in the base field, base tax in the ledger field and base tax divided by transaction rate for transaction currency. Unless already included, append an opposite leg on target for Receive or source otherwise. For a foreign payment account replace that leg’s base tax variable with tax divided by target or source rate respectively, rounded to paid amount precision.

**Conditions**

- Tax rows exist.
- The opposite payment leg requires a tax outside the paid amount.

**Refused when**

- An incompatible tax account prompts for company currency.

**Formula**

Opposite leg uses tax amount as base field, adjusted base tax as account field and adjusted base tax ÷ transaction rate as transaction field.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Tax or payment ledger by direction | Payment or tax ledger by direction | Tax amount and base tax as specified, with net presentation | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L1022–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1022-L1030) `create_payment_entry_and_reconcile`; [payment_entry.py L1830–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1830-L1893) `PaymentEntry.add_tax_gl_entries`; [payment_entry.py L1919–1923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1919-L1923) `PaymentEntry.get_party_account_for_taxes`

---

<a id="e-acc-bank-385"></a>

### E-ACC-BANK-385 · Voucher handoff to shared ledger

`posting` · trigger `on_submit` · applies to Bank Reconciliation Tool, Bank Transaction · confidence medium

On submission the shared ledger validates and processes the journal or payment batch. An empty result produces no postings. A single resulting row is rejected, while multiple rows cause payment ledger processing followed by general ledger saving.

**Conditions**

- A nonempty batch is being posted without cancellation.
- Budget validation here excludes legacy mode.
- Only a nonempty single-row result fails the cardinality check.

**Steps**

1. For a nonempty normal journal or payment batch the shared ledger invokes budget validation unless legacy budget processing is selected, adds dimension offsets and checks periods and disabled accounts.
2. Distribute cost center allocations, optionally merge and normalize signs.
3. Only multiple resulting rows produce the payment-ledger call followed by GL saving.
4. Empty output skips saving.
5. Deferred Revenue and Deferred Expense journals suppress outstanding updates.
6. Payment vouchers also process their map before handoff.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls consolidation and `use_legacy_budget_controller` bypasses the new budget check.

**Refused when**

- A single processed row causes an invalid ledger row count error asking the user to check accounts.

**Open questions**

- Which regional, advance and payment ledger extensions apply to the submitted vouchers beyond the bank-side instructions?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Voucher debit accounts | Voucher credit accounts | Processed payment or journal values | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |
| payment | Determined by the shared payment ledger routine | Determined by the shared payment ledger routine | Eligible amounts from the voucher batch | Full reversal calls the payment ledger routine with cancellation enabled under E-ACC-BANK-386. |

**Evidence** [bank_reconciliation_tool.py L425–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L425-L426) `create_payment_entry_bts`; [bank_reconciliation_tool.py L874–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L874-L875) `create_bank_entry_and_reconcile`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`

**Tests cited** `TestBankReconciliationTool.test_payment_entry_bts_rounds_the_party_amount`, `TestBankReconciliationTool.test_journal_entry_bts_rounds_the_foreign_amount`

---

<a id="e-acc-bank-386"></a>

### E-ACC-BANK-386 · Reverse a created accounting voucher

`posting` · trigger `on_cancel` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

When the accounting voucher itself is cancelled, the system invokes payment ledger cancellation and reverses eligible ledger rows by exchanging debit and credit amounts. Immutable accounting determines whether the original and reversal rows remain active and which day is used by default.

**Conditions**

- An actual voucher cancellation reaches the ledger with a nonempty batch.
- This describes full cancellation, excluding partial advance reversal.

**Steps**

1. Cancellation routes the voucher batch to reversal and calls payment ledger cancellation.
2. Check accounting period, freezing and closing constraints.
3. Without immutable accounting mark the original rows cancelled by names or voucher when names are missing, retaining the original day unless overridden.
4. With immutable accounting retain active originals and use the supplied day or cancellation day.
5. For each row with a nonzero base or account side create a reversal with a new identity and swapped sides across base, account and transaction currency.
6. Reversal rows are active only in immutable mode.

**Settings**

- Accounts Settings `enable_immutable_ledger` changes cancellation flags and posting date.

**Formula**

Each reversal debit equals the corresponding original credit and each reversal credit equals the original debit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit accounts | Original debit accounts | Original base, ledger and transaction values with sides exchanged | This is the full cancellation itself. Immutable mode keeps both sets active, otherwise both are marked cancelled. |
| payment | Determined by the shared payment ledger routine | Determined by the shared payment ledger routine | Eligible amounts from the voucher batch | Full reversal calls the payment ledger routine with cancellation enabled under E-ACC-BANK-386. |

**Evidence** [bank_transaction.py L397–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L397-L402) `unreconcile_transaction`; [bank_transaction.py L414–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L414-L420) `unreconcile_transaction_entry`; [payment_entry.py L380–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L385) `PaymentEntry.on_cancel`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [journal_entry.py L309–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L333) `JournalEntry.on_cancel`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L728–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L776) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Tests cited** `TestBankTransaction.test_cancel_voucher`, `TestBankTransaction.test_clearance_date_cleared_on_amend`

---

<a id="e-acc-bank-387"></a>

### E-ACC-BANK-387 · Frozen reversal day

`validation` · trigger `on_cancel` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

For a non-advance adjustment use the chosen reversal posting day or the first original posting day. When company accounts are frozen through that day, only a holder of the configured modifier role other than Administrator may proceed.

**Conditions**

- The advance adjustment flag is false and the date is on or before the configured freeze boundary.

**Settings**

- Company `accounts_frozen_till_date` sets the inclusive limit and `role_allowed_for_frozen_entries` supplies the exception.

**Refused when**

- An unauthorized user or Administrator is blocked from changing entries through the frozen date.

**Edge cases**

- When the company has a frozen-until date but no modifier role, no user can reverse entries dated on or before it.

**Evidence** [bank_transaction.py L397–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L397-L402) `unreconcile_transaction`; [general_ledger.py L770–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L770-L775) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`

---

<a id="e-acc-bank-388"></a>

### E-ACC-BANK-388 · Bank Account related-document connections

`data-model` · trigger `called-by:metadata` · applies to Bank Account · confidence high

The Bank Account definition lists related documents. Payment Request, Payment Order, Bank Guarantee and Bank Transaction are grouped under Transactions, and Payment Entry and Journal Entry under Accounting, all matched by `bank_account`. Customer and Supplier are grouped under Party and matched by `default_bank_account`.

**Evidence** [bank_account.json L242–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.json#L242-L283) `<module>`; [bank_account.py L19–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L19-L30) `<module>`

---

<a id="e-acc-bank-389"></a>

### E-ACC-BANK-389 · Stale grid template mapping on Bank Clearance

`data-model` · trigger `called-by:metadata` · applies to Bank Clearance · confidence medium

The clearance controller module registers the reconciliation grid template for a table named `journal_entries`, while the clearance definition names its entry table `payment_entries`.

**Edge cases**

- The registration does not match the declared table name, so it is not expected to affect that table.

**Open questions**

- Is the grid template still used by any installed extension?

**Evidence** [bank_clearance.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L16-L16) `<module>`; [bank_clearance.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.json#L81-L87) `<module>`

---

<a id="e-acc-bank-390"></a>

### E-ACC-BANK-390 · Banking web application route

`integration` · trigger `called-by:routing` · applies to Website · confidence high

Website requests under `/banking/<path:app_path>` are routed to the `banking` page, so sub-paths of the newer banking module resolve to one page. The reconciliation tool links to `/banking`.

**Evidence** [hooks.py L260–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L260-L260) `<module>`; [bank_reconciliation_tool.js L91–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L91-L94) `<module>`

---

<a id="e-acc-bank-391"></a>

### E-ACC-BANK-391 · Bank details fill the payment

`defaulting` · trigger `called-by:set_bank_account_data; client` · applies to Bank Account, Payment Entry · confidence high

The bank detail lookup of [E-ACC-BANK-101](/kb/rules/e-acc-bank-1/#e-acc-bank-101) supplies payment forms. On the server, a payment with a `bank_account` copies the returned `bank` and `bank_account_no`, and puts the linked ledger into `paid_from` for a Pay payment or into `paid_to` for any other type, only when that field is still empty. The desk form calls the same service for Pay and Receive payments when a bank account is chosen, and ignores a reply that arrives after the bank account, company, payment type or mode of payment has changed.

**Refused when**

- A user without read rights on the bank account is refused the details.

**Evidence** [bank_account.py L148–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L148-L152) `get_bank_account_details`; [payment_entry.py L415–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L415-L427) `PaymentEntry.set_bank_account_data`; [payment_entry.js L1378–1394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1378-L1394) `<module>`

---

<a id="e-acc-bank-392"></a>

### E-ACC-BANK-392 · Account list visibility and order

`permission` · trigger `api:erpnext.accounts.doctype.bank_account.bank_account.get_list` · applies to Bank Account · confidence high

The company account list of [E-ACC-BANK-102](/kb/rules/e-acc-bank-1/#e-acc-bank-102) is read through the permission-aware list query, so bank accounts the caller may not see are silently absent. The only ordering requested is default accounts first; no second sort key is given. The account currency is then added to each row from the cached ledger record.

**Evidence** [bank_account.py L169–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L169-L193) `get_list`

---

<a id="e-acc-bank-393"></a>

### E-ACC-BANK-393 · Latest balance permission and empty result

`permission` · trigger `api:erpnext.accounts.doctype.bank_account.bank_account.get_closing_balance_as_per_statement` · applies to Bank Account Balance · confidence high

The latest statement balance of [E-ACC-BANK-105](/kb/rules/e-acc-bank-1/#e-acc-bank-105) is read through the permission-aware list query on `Bank Account Balance`, so records the caller may not see are skipped and an older visible balance can be returned. The action makes no separate check on the bank account. A result of zero with a null `date` means no visible balance, which differs from a recorded balance of zero only by the date.

**Evidence** [bank_account.py L197–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L197-L211) `get_closing_balance_as_per_statement`

---

<a id="e-acc-bank-394"></a>

### E-ACC-BANK-394 · Clearance fetch is read-only

`integration` · trigger `api:erpnext.accounts.doctype.bank_clearance.bank_clearance.BankClearance.get_payment_entries` · applies to Bank Clearance, Bank Clearance Detail · confidence high

Fetching candidates only rebuilds the in-memory `payment_entries` rows ([E-ACC-BANK-117](/kb/rules/e-acc-bank-1/#e-acc-bank-117)); it writes no voucher and saves nothing. Each row keeps the fetched voucher type and name, cheque number and date, contra account and existing clearance date. Because the sort uses only the posting date and is stable, rows of the same day stay in the provider order ([E-ACC-BANK-122](/kb/rules/e-acc-bank-2/#e-acc-bank-122)). A configured `currency_precision` of zero is treated as 2 for display.

**Evidence** [bank_clearance.py L42–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L42-L70) `BankClearance.get_payment_entries`

---

<a id="e-acc-bank-395"></a>

### E-ACC-BANK-395 · Screen batch row handling

`state` · trigger `api:erpnext.accounts.doctype.bank_clearance.bank_clearance.BankClearance.update_clearance_date` · applies to Bank Clearance, Bank Clearance Detail · confidence high

The Bank Clearance update matches each submitted row to a freshly fetched candidate by voucher type and name only, and takes the cheque date from that candidate. A sales invoice with several payments on the ledger produces several rows with the same key; each changed row is checked separately, and the writes are applied in row order to all nonzero payments of that invoice on the ledger, so the last changed row decides the stored date. All rows are checked before the first write. When no row has changed, the user is told that no clearance date was given and the list is not refetched.

**Conditions**

- The user can write the Bank Clearance tool.
- A row has a date, or `include_reconciled_entries` is set.

**Refused when**

- A row whose voucher is not among the fetched candidates refuses the whole update as ineligible for the chosen filters.
- A user without write rights on the tool is refused.

**Evidence** [bank_clearance.py L99–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L99-L138) `BankClearance.update_clearance_date`; [bank_clearance.py L140–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_clearance/bank_clearance.py#L140-L157) `BankClearance.update_clearance_date`

---

<a id="e-acc-bank-396"></a>

### E-ACC-BANK-396 · Guarantee order lookup limits

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_guarantee.bank_guarantee.get_voucher_details` · applies to Bank Guarantee, Sales Order, Purchase Order · confidence high

The order lookup of [E-ACC-BANK-112](/kb/rules/e-acc-bank-1/#e-acc-bank-112) reads by name only: it applies no document status or company condition, returns nothing when no order has that name, and returns `grand_total` as stored on the order with no currency conversion.

**Refused when**

- A reference name that is not text is rejected with a type error.
- A user without permission on Bank Guarantee is refused.

**Evidence** [bank_guarantee.py L58–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_guarantee/bank_guarantee.py#L58-L76) `get_voucher_details`

---

<a id="e-acc-bank-397"></a>

### E-ACC-BANK-397 · Statement line listing refusals and visibility

`validation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_bank_transactions` · applies to Bank Transaction, Bank Reconciliation Tool · confidence high

The statement line list of [E-ACC-BANK-193](/kb/rules/e-acc-bank-2/#e-acc-bank-193) is refused when both bounds are given and `from_date` is later than `to_date`; equal days pass and a missing bound leaves that side open. The action has no explicit permission check of its own; rows are read through the permission-aware list query. Automatic reconciliation calls it with only the bank account.

**Refused when**

- A start date later than the end date is refused.

**Evidence** [bank_reconciliation_tool.py L61–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L61-L102) `get_bank_transactions`; [bank_reconciliation_tool.py L1374–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1374-L1388) `validate_date_range`; [bank_reconciliation_tool.py L1151–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1151-L1151) `auto_reconcile_vouchers`

**Tests cited** `TestBankReconciliationTool.test_rejects_reversed_date_ranges`

---

<a id="e-acc-bank-398"></a>

### E-ACC-BANK-398 · Balance estimate precision and company

`calculation` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_account_balance` · applies to Bank Reconciliation Tool · confidence high

The estimate of [E-ACC-BANK-194](/kb/rules/e-acc-bank-2/#e-acc-bank-194) is not rounded after its terms are combined. The `company` used for every term is the value the caller passes; the action checks read access to the bank account but does not compare the company with that of the account. No finance book is passed, and sales invoice payments are always requested.

**Evidence** [bank_reconciliation_tool.py L105–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L105-L131) `get_account_balance`

---

<a id="e-acc-bank-399"></a>

### E-ACC-BANK-399 · Reference and party edit path

`state` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.update_bank_transaction` · applies to Bank Transaction · confidence high

Editing the reference and party of a statement line ([E-ACC-BANK-198](/kb/rules/e-acc-bank-2/#e-acc-bank-198)) saves the Bank Transaction, so ordinary document write permission applies; unlike voucher creation, the action runs no separate party permission check. `reference_number`, `party_type` and `party` may change after submission. Saving a submitted line runs the after-submission processing of [E-ACC-BANK-143](/kb/rules/e-acc-bank-2/#e-acc-bank-143), which can reallocate and change the status. The desk tool’s update dialog calls this action.

**Evidence** [bank_reconciliation_tool.py L134–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L134-L146) `update_bank_transaction`; [bank_transaction.py L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L139-L144) `BankTransaction.before_update_after_submit`; [bank_transaction.json L123–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L123-L128) `<module>`; [bank_transaction.json L180–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L180-L186) `<module>`; [bank_transaction.json L187–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.json#L187-L193) `<module>`

---

<a id="e-acc-bank-400"></a>

### E-ACC-BANK-400 · Older item count ignores permissions

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_older_unreconciled_transactions` · applies to Bank Transaction, Bank Reconciliation Tool · confidence high

The count of older unreconciled lines ([E-ACC-BANK-199](/kb/rules/e-acc-bank-2/#e-acc-bank-199)) is a plain database count with no permission check on the bank account or the transactions, while the oldest date is read through the permission-aware list query. A caller who can see none of the counted rows would leave that list empty, and the action would then fail on reading its first row.

**Evidence** [bank_reconciliation_tool.py L443–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L443-L473) `get_older_unreconciled_transactions`

---

<a id="e-acc-bank-401"></a>

### E-ACC-BANK-401 · Tool clearance writes leave no trail

`state` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.update_clearance_date; api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.clear_clearing_date` · applies to Bank Reconciliation Tool, Payment Entry, Journal Entry, Purchase Invoice, Sales Invoice · confidence high

The two reconciliation tool setters ([E-ACC-BANK-200](/kb/rules/e-acc-bank-2/#e-acc-bank-200), [E-ACC-BANK-201](/kb/rules/e-acc-bank-2/#e-acc-bank-201)) add no comment to the voucher, unlike the Bank Clearance screen. Setting a date is a direct database write that runs no document events. Clearing a date uses the document setter for vouchers other than sales invoices, which runs change events, and a direct write for sales invoice payment rows. The voucher types accepted are those registered by `bank_reconciliation_doctypes`: Payment Entry, Journal Entry, Purchase Invoice and Sales Invoice in ERPNext, with Loan Repayment and Loan Disbursement added by Lending and Expense Claim by HRMS when installed.

**Refused when**

- A voucher type that is not registered is refused by both actions.
- A user without write rights on Bank Clearance is refused.
- An empty or unwritable voucher name is refused when setting a date.

**Evidence** [bank_reconciliation_tool.py L476–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L476-L513) `update_clearance_date`; [bank_reconciliation_tool.py L516–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L516-L538) `clear_clearing_date`; [hooks.py L638–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L638-L643) `<module>`; [hooks.py L264–267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L264-L267) `<module>`; [hooks.py L302–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L302-L302) `<module>`

---

<a id="e-acc-bank-402"></a>

### E-ACC-BANK-402 · Candidate list callers

`integration` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.get_linked_payments; client` · applies to Bank Reconciliation Tool, Bank Transaction · confidence high

The candidate list of [E-ACC-BANK-230](/kb/rules/e-acc-bank-2/#e-acc-bank-230) is requested by both user interfaces. The desk tool passes its statement date range, the reference date switch and the reference date range. The banking application passes its ordinary date range with the reference switch off and asks for `payment_entry` and `journal_entry` when no match filter is chosen. The read permission filter is applied after ranking and after allocation subtraction, so it removes rows without changing the order of the rest.

**Evidence** [bank_reconciliation_tool.py L1310–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1310-L1324) `get_linked_payments`; [dialog_manager.js L141–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/bank_reconciliation_tool/dialog_manager.js#L141-L152) `<module>`; [utils.ts L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/BankReconciliation/utils.ts#L131-L137) `<module>`

---

<a id="e-acc-bank-403"></a>

### E-ACC-BANK-403 · Transfer suggestion visibility

`permission` · trigger `api:erpnext.accounts.doctype.bank_reconciliation_tool.bank_reconciliation_tool.search_for_transfer_transaction; client` · applies to Bank Transaction · confidence high

The transfer suggestion of [E-ACC-BANK-222](/kb/rules/e-acc-bank-2/#e-acc-bank-222) makes no permission check on the transaction named in the request before reading its company, amounts, date and bank account. Candidate lines are read through the permission-aware list query, so lines the user may not see can neither be suggested nor make the result ambiguous. Currency is not compared, although it is returned. The banking application calls this from its transfer dialog.

**Evidence** [bank_reconciliation_tool.py L1087–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1087-L1134) `search_for_transfer_transaction`; [TransferModalContent.tsx L437–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/BankReconciliation/TransferModalContent.tsx#L437-L439) `<module>`

---

<a id="e-acc-bank-404"></a>

### E-ACC-BANK-404 · Preview source precedence

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.get_preview_from_template` · applies to Bank Statement Import · confidence high

For the preview of [E-ACC-BANK-256](/kb/rules/e-acc-bank-3/#e-acc-bank-256), a supplied file or sheet URL replaces the value on the loaded document only for this request and is not saved. When both a sheet URL and a file are present, the importer reads the sheet. An attachment without a sheet URL must resolve to a file the user can access, otherwise the preview is refused.

**Refused when**

- An inaccessible attachment causes a permission denial.

**Evidence** [bank_statement_import.py L238–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L238-L242) `get_preview_from_template`; [data_import.py L199–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L199-L209) `DataImport.get_preview_from_template`; [data_import.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L245-L248) `DataImport.get_importer`

---

<a id="e-acc-bank-405"></a>

### E-ACC-BANK-405 · Start reply and the form

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.form_start_import; client` · applies to Bank Statement Import · confidence high

Starting an import from the form ([E-ACC-BANK-257](/kb/rules/e-acc-bank-3/#e-acc-bank-257)) returns the job identifier when a job was queued and null when one with that identifier is already queued or running. The form disables saving only when the reply is exactly boolean true, which this server routine never returns, so the form does not change its save state on the reply.

**Evidence** [bank_statement_import.py L245–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L245-L249) `form_start_import`; [bank_statement_import.py L96–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L96-L115) `BankStatementImport.start_import`; [bank_statement_import.js L240–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L240-L249) `<module>`

---

<a id="e-acc-bank-406"></a>

### E-ACC-BANK-406 · Exports read the source again

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.download_errored_template; api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.download_import_log` · applies to Bank Statement Import · confidence high

Both download actions ([E-ACC-BANK-275](/kb/rules/e-acc-bank-3/#e-acc-bank-275), [E-ACC-BANK-276](/kb/rules/e-acc-bank-3/#e-acc-bank-276)) require read access to the import and first build an importer from the current source, preferring the sheet URL over the attachment. An unreadable source therefore blocks even the log export. Failed rows are taken from the source as it is now, matched by the row numbers in the logs, so a changed sheet or file can export different content from what failed.

**Refused when**

- A user without read access to the import is refused.

**Evidence** [bank_statement_import.py L252–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L252-L256) `download_errored_template`; [bank_statement_import.py L259–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L259-L263) `download_import_log`; [data_import.py L243–250](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L243-L250) `DataImport.get_importer`; [importer.py L660–673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/importer.py#L660-L673) `Importer.export_errored_rows`

---

<a id="e-acc-bank-407"></a>

### E-ACC-BANK-407 · Conversion input and refusal order

`validation` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.convert_mt940_to_csv; client` · applies to Bank Statement Import · confidence high

The MT940 conversion ([E-ACC-BANK-263](/kb/rules/e-acc-bank-3/#e-acc-bank-263)) converts the file named by the caller, which need not be the one stored on the import. It checks the content markers before the `import_mt940_fromat` switch, so content without the markers is rejected as not MT940 even when the switch is off. The desk form calls it when the attached file name ends in .txt, then stores the returned file as `import_file` and saves, which rebuilds the bank column mapping ([E-ACC-BANK-253](/kb/rules/e-acc-bank-3/#e-acc-bank-253)).

**Refused when**

- Content lacking the MT940 markers is refused.
- A recognized MT940 file with the switch off is refused.
- A preprocessing or parsing failure is reported.
- A result with no transactions is refused.

**Evidence** [bank_statement_import.py L173–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L173-L194) `convert_mt940_to_csv`; [bank_statement_import.js L317–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.js#L317-L329) `<module>`

---

<a id="e-acc-bank-408"></a>

### E-ACC-BANK-408 · Statement log reads any file by URL

`permission` · trigger `before_insert, called-by:BankStatementImportLog.get_data, called-by:BankStatementImportLog.prepare_pdf_tables` · applies to Bank Statement Import Log · confidence high

The statement import log loads its attachment as the first `File` record matching `file_url` equal to the log's `file`, and reads its content, without testing whether the current user may read that file. This differs from the older Bank Statement Import, which refuses a file the user cannot download.

**Porting notes**

- A user allowed to create a log can name the URL of another user's file and see its rows in the preview. A re-implementation should decide whether to keep this.

**Open questions**

- Whether the framework restricts which URL may be saved in an attach field before `before_insert` runs was not established.

**Evidence** [bank_statement_import_log.py L171–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L171-L172) `BankStatementImportLog.get_file_doc`; [bank_statement_import_log.py L199–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L199-L202) `BankStatementImportLog.get_data`; [bank_statement_import_log.py L351–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L351-L351) `BankStatementImportLog.prepare_pdf_tables`; [bank_statement_import.py L465–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L465-L469) `get_accessible_file`

---

<a id="e-acc-bank-409"></a>

### E-ACC-BANK-409 · Import runs on the client copy of the log

`permission` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.BankStatementImportLog.insert_transactions` · applies to Bank Statement Import Log · confidence high

The banking screen starts the import by sending its copy of the log to the generic document-method endpoint. The endpoint builds the log from the sent values, requires read permission on the stored log, and rejects the call when the sent `modified` timestamp differs from the stored one. The import method is POST only. It then works on the sent values, so fields such as the bank account, mapping, stored tables, closing balance and status are not reloaded from the database; write permission on the log is only tested by the save at the end, after the transactions have been inserted.

**Conditions**

- The call passes the whole document rather than a type and name.

**Refused when**

- A user without read permission on the log is refused.
- A stale copy is refused with a message that the document was modified and should be refreshed.

**Porting notes**

- The timestamp check loads the stored row with a lock for update, so a second concurrent import waits and then fails the timestamp comparison once the first has committed.
- A re-implementation should reload the log on the server and check write permission before creating transactions.

**Evidence** [StatementDetails.tsx L65–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/BankStatementImporter/CSV/StatementDetails.tsx#L65-L70) `<module>`; [handler.py L325–344](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L325-L344) `run_doc_method`; [document.py L1402–1410](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1402-L1410) `Document.check_if_latest`; [document.py L1774–1774](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1774-L1774) `Document.load_doc_before_save`; [bank_statement_import_log.py L488–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L488-L491) `BankStatementImportLog.insert_transactions`; [bank_statement_import_log.py L571–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L571-L572) `BankStatementImportLog.insert_transactions`

---

<a id="e-acc-bank-410"></a>

### E-ACC-BANK-410 · Account column matching limits

`defaulting` · trigger `called-by:start_import` · applies to Bank Statement Import · confidence high

This adds to [E-ACC-BANK-267](/kb/rules/e-acc-bank-3/#e-acc-bank-267). The first prepared row is taken as the header, and a column counts as the account column only when its header is exactly `Bank Account`, with the same case and spacing. Any other spelling is ignored and a new column is appended. No check is made that rows have the same length as the header.

**Conditions**

- An attached file path was given.

**Edge cases**

- A data row shorter than the located column position raises an error.
- When the column is appended, a data row shorter or longer than the header receives the account under a different column.
- A file with no non-blank row raises an error because there is no first row.

**Evidence** [bank_statement_import.py L329–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L329-L343) `add_bank_account`; [bank_statement_import.py L300–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L300-L302) `start_import`

---

<a id="e-acc-bank-411"></a>

### E-ACC-BANK-411 · Import status reply keys

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.get_import_status, client` · applies to Bank Statement Import · confidence high

This adds to [E-ACC-BANK-277](/kb/rules/e-acc-bank-3/#e-acc-bank-277). The reply holds `status`, `total_records` and, only for groups that exist, `success` and `failed`. The counts are numbers of `Data Import Log` rows whose `data_import` equals the requested name, not numbers of bank transactions. Permission is checked on the named import only; the log rows are read without further permission filtering.

**Refused when**

- A user without read permission on the named import is refused.

**Evidence** [bank_statement_import.py L403–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L403-L428) `get_import_status`

---

<a id="e-acc-bank-412"></a>

### E-ACC-BANK-412 · Import log reading ignores record access

`permission` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.get_import_logs, client` · applies to Bank Statement Import, Data Import Log · confidence high

This adds to [E-ACC-BANK-278](/kb/rules/e-acc-bank-3/#e-acc-bank-278). Unlike the status lookup, the log reader does not check access to the particular import that was named: permission on the Bank Statement Import type is enough to read the logs of any name passed. Rows beyond the first 5000 in log index order are dropped without notice.

**Refused when**

- A user without permission on the Bank Statement Import type is refused.

**Porting notes**

- Because the name is only a filter value, logs of another import tool with the same identifier field can be read by passing its name.

**Evidence** [bank_statement_import.py L431–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L431-L441) `get_import_logs`

---

<a id="e-acc-bank-413"></a>

### E-ACC-BANK-413 · Draft import opened from reconciliation tool

`integration` · trigger `api:erpnext.accounts.doctype.bank_statement_import.bank_statement_import.upload_bank_statement, client` · applies to Bank Statement Import, Bank Reconciliation Tool · confidence high

This adds to [E-ACC-BANK-279](/kb/rules/e-acc-bank-3/#e-acc-bank-279). The Bank Reconciliation Tool form calls this method to open a new statement import. Only the `company` and `bank_account` arguments are used; any other argument is ignored, the two values are not checked against each other or for existence here, and nothing is stored.

**Refused when**

- A user without create permission on Bank Statement Import is refused.

**Evidence** [bank_statement_import.py L445–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import/bank_statement_import.py#L445-L462) `upload_bank_statement`; [bank_reconciliation_tool.js L44–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.js#L44-L62) `<module>`

---

<a id="e-acc-bank-414"></a>

### E-ACC-BANK-414 · Supplied PDF tables are not checked

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.update_pdf_tables` · applies to Bank Statement Import Log · confidence high

This adds to [E-ACC-BANK-335](/kb/rules/e-acc-bank-3/#e-acc-bank-335). The supplied list replaces all stored tables, so a table left out of the request is removed from the log. The content of the tables is not validated or compared with the PDF. Write permission is tested first and the Completed status second.

**Refused when**

- A user without write permission on the log is refused.
- A log with status Completed is refused because the statement was already imported.

**Evidence** [bank_statement_import_log.py L1262–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1262-L1273) `update_pdf_tables`; [bank_statement_import_log.py L484–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L484-L486) `BankStatementImportLog.apply_pdf_tables`

---

<a id="e-acc-bank-415"></a>

### E-ACC-BANK-415 · Re-extraction keeps page image

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.reextract_pdf_table` · applies to Bank Statement Import Log · confidence high

This adds to [E-ACC-BANK-336](/kb/rules/e-acc-bank-3/#e-acc-bank-336). After the permission and status checks the region is read from the PDF before the stored table is looked up. In the matched table only the rows, the bounding box, possibly the header index and column mapping, and the date and amount formats change; the page image, render scale, page size and inclusion flag stay as they were. The new region may yield no rows, which leaves the table with no transactions.

**Refused when**

- A user without write permission on the log is refused.
- A log with status Completed is refused because the statement was already imported.

**Evidence** [bank_statement_import_log.py L1283–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1283-L1319) `reextract_pdf_table`

---

<a id="e-acc-bank-416"></a>

### E-ACC-BANK-416 · PDF header change saves the log

`state` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.set_pdf_table_header` · applies to Bank Statement Import Log · confidence high

This adds to [E-ACC-BANK-338](/kb/rules/e-acc-bank-3/#e-acc-bank-338). A table that is given no header row (an index of -1 or one outside its rows) keeps its earlier column mapping; no mapping is guessed again from the content, and every row, including the former header, is then read as data. The change only takes effect through a save of the log, which requires write permission and runs the log validation again. The inclusion flag of the table is not changed.

**Refused when**

- A user without write permission on the log is refused.
- A log with status Completed is refused as already imported.

**Evidence** [bank_statement_import_log.py L1335–1364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1335-L1364) `set_pdf_table_header`; [bank_statement_import_log.py L484–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L484-L486) `BankStatementImportLog.apply_pdf_tables`; [bank_statement_import_log.py L758–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L758-L771) `extract_transaction_rows`

---

<a id="e-acc-bank-417"></a>

### E-ACC-BANK-417 · Grid mapping edit: permission and scope

`permission` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.update_column_mapping, client` · applies to Bank Statement Import Log · confidence high

This adds to [E-ACC-BANK-339](/kb/rules/e-acc-bank-3/#e-acc-bank-339). The method itself checks no permission, but it saves the log at the end, and that save requires write permission and runs the log validation again. It reads the file as a grid, so a PDF log is refused at the file type check.

**Refused when**

- A log with status Completed is refused as already imported.
- A user without write permission on the log is refused at the save.
- A PDF statement is refused as an unsupported file type.

**Evidence** [bank_statement_import_log.py L1370–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1370-L1381) `update_column_mapping`; [bank_statement_import_log.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L253-L254) `BankStatementImportLog.apply_column_mapping`; [bank_statement_import_log.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L204-L208) `BankStatementImportLog.get_data`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`

---

<a id="e-acc-bank-418"></a>

### E-ACC-BANK-418 · Grid header edit: permission and scope

`permission` · trigger `api:erpnext.accounts.doctype.bank_statement_import_log.bank_statement_import_log.set_header_index, client` · applies to Bank Statement Import Log · confidence high

This adds to [E-ACC-BANK-340](/kb/rules/e-acc-bank-3/#e-acc-bank-340). The method itself checks no permission, but the save at the end requires write permission and runs the log validation again. It reads the file as a grid, so it cannot be used for a PDF log. An index of -1 or past the last row means no header: the mapping is kept and every row is treated as data.

**Refused when**

- A log with status Completed is refused as already imported.
- A user without write permission on the log is refused at the save.
- A PDF statement is refused as an unsupported file type.

**Evidence** [bank_statement_import_log.py L1389–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L1389-L1397) `set_header_index`; [bank_statement_import_log.py L264–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L264-L274) `BankStatementImportLog.apply_header_index`; [bank_statement_import_log.py L204–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L204-L208) `BankStatementImportLog.get_data`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`

---

<a id="e-acc-bank-419"></a>

### E-ACC-BANK-419 · Other applications add voucher types

`integration` · trigger `called-by:BankTransaction.clear_linked_payment_entry, api:erpnext.accounts.doctype.bank_transaction.bank_transaction.get_doctypes_for_bank_reconciliation` · applies to Bank Transaction, Expense Claim, Loan Repayment, Loan Disbursement · confidence high

This adds to [E-ACC-BANK-159](/kb/rules/e-acc-bank-2/#e-acc-bank-159). The voucher types that can be reconciled are collected from the `bank_reconciliation_doctypes` hook of every installed application. The HR application adds Expense Claim and the lending application adds Loan Repayment and Loan Disbursement. A payment row of a type that is not in the collected list gets no clearance date written or cleared.

**Conditions**

- The extra types apply only when the application that declares them is installed.

**Evidence** [bank_transaction.py L371–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L371-L373) `get_doctypes_for_bank_reconciliation`; [bank_transaction.py L267–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L267-L268) `BankTransaction.clear_linked_payment_entry`; [hooks.py L302–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L302-L302) `<module>`; [hooks.py L264–267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L264-L267) `<module>`

---

<a id="e-acc-bank-420"></a>

### E-ACC-BANK-420 · Full undo: order and permissions

`permission` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction.unreconcile_transaction, client` · applies to Bank Transaction, Payment Entry, Journal Entry · confidence high

This adds to [E-ACC-BANK-160](/kb/rules/e-acc-bank-2/#e-acc-bank-160). No explicit permission check is made on entry, but the save that removes the rows requires write permission on the bank transaction and each voucher cancellation is a normal cancel of that voucher. Cancelling a created voucher also removes it from any other bank transaction that still allocates part of it ([E-ACC-BANK-162](/kb/rules/e-acc-bank-2/#e-acc-bank-162)).

**Refused when**

- A user who may not save the bank transaction is refused.
- Any refusal to cancel a created voucher stops the request.

**Porting notes**

- The row removal and the cancellations belong to one request; the code adds no commit or savepoint between them.

**Evidence** [bank_transaction.py L377–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L377-L402) `unreconcile_transaction`; [bank_transaction.py L245–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L245-L249) `BankTransaction.remove_payment_entries`; [bank_transaction.py L579–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L579-L592) `remove_from_bank_transaction`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`

---

<a id="e-acc-bank-421"></a>

### E-ACC-BANK-421 · Single undo: how rows disappear

`state` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction.unreconcile_transaction_entry, client` · applies to Bank Transaction · confidence high

This adds to [E-ACC-BANK-161](/kb/rules/e-acc-bank-2/#e-acc-bank-161). For a created voucher the handler only cancels the voucher; the row is removed by the voucher's own cancellation through the common accounts controller, from this and every other bank transaction. For a matched voucher the row is disconnected and removed and the transaction is saved, which requires write permission. The reply always reports success, also when nothing matched.

**Refused when**

- Cancellation of a created voucher can be refused by the voucher's own rules or permissions.
- Saving the bank transaction is refused without write permission.

**Evidence** [bank_transaction.py L406–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L406-L422) `unreconcile_transaction_entry`; [bank_transaction.py L579–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L579-L592) `remove_from_bank_transaction`; [accounts_controller.py L2410–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2420) `AccountsController.on_cancel`; [document.py L836–836](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L836-L836) `Document._save`

---

<a id="e-acc-bank-422"></a>

### E-ACC-BANK-422 · Direct upload preview parsing

`integration` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction_upload.upload_bank_statement` · applies to Bank Transaction · confidence high

This adds to [E-ACC-BANK-171](/kb/rules/e-acc-bank-2/#e-acc-bank-171). The suffix test looks only for names ending in `csv` or `xlsx`, without requiring a dot, after lower-casing. CSV values are trimmed and empty values become null; an XLSX file is read from its active sheet with stored formula results. The preview creates no document.

**Refused when**

- A user without create permission on Bank Transaction is refused.

**Evidence** [bank_transaction_upload.py L16–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_upload.py#L16-L39) `upload_bank_statement`; [csvutils.py L122–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/csvutils.py#L122-L128) `read_csv_content`; [xlsxutils.py L674–677](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/xlsxutils.py#L674-L677) `read_xlsx_file_from_attached_file`

---

<a id="e-acc-bank-423"></a>

### E-ACC-BANK-423 · Direct upload dates and failed rows

`defaulting` · trigger `api:erpnext.accounts.doctype.bank_transaction.bank_transaction_upload.create_bank_entries` · applies to Bank Transaction · confidence medium

This adds to [E-ACC-BANK-173](/kb/rules/e-acc-bank-2/#e-acc-bank-173). The date text of each row has anything after the first space cut off, is tried first in the configured date format and then in each other known format, sorted by name (in reverse order when the configured format does not start with dd); a date that fits none, or is missing, fails that row. A row whose insert succeeds but whose submit fails is counted as an error, and the code does not remove or roll back the inserted draft. Any mapped field is copied onto the Bank Transaction before the bank account is overwritten with the selected one.

**Conditions**

- The row is not made only of nulls; a row of empty strings is processed.

**Refused when**

- A row that fails inside the handler is logged and counted, not raised.
- A mapped column position outside the row raises and ends the whole request.

**Open questions**

- That the inserted draft is committed at the end of the request follows from framework transaction handling and was not run.

**Evidence** [bank_transaction_upload.py L53–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction_upload.py#L53-L72) `create_bank_entries`; [dateutils.py L54–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L54-L75) `parse_date`; [dateutils.py L23–34](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L23-L34) `<module>`

---

<a id="e-acc-bank-424"></a>

### E-ACC-BANK-424 · Who requests rule evaluation

`automation` · trigger `called-by:BankStatementImportLog.insert_transactions, client` · applies to Bank Transaction Rule, Bank Transaction, Bank Statement Import Log · confidence high

This adds to [E-ACC-BANK-189](/kb/rules/e-acc-bank-2/#e-acc-bank-189). Besides the hourly job, evaluation is requested in the background when a statement log import completes (unforced) and from the rule list of the banking screen, which offers a run for new transactions and a forced run for all unreconciled ones. The automatic-rules setting is not consulted on either route, and the request returns before the evaluation has run.

**Porting notes**

- The banking screen reports an unforced run as completed although it is only queued.

**Evidence** [bank_transaction_rule.py L259–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L259-L272) `run_rule_evaluation`; [bank_statement_import_log.py L567–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_statement_import_log/bank_statement_import_log.py#L567-L569) `BankStatementImportLog.insert_transactions`; [RuleList.tsx L51–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/Settings/Rules/RuleList.tsx#L51-L55) `<module>`

---

<a id="e-acc-bank-425"></a>

### E-ACC-BANK-425 · Drag reordering of rule priority

`state` · trigger `client` · applies to Bank Transaction Rule · confidence high

In the banking screen rule list, dragging a rule renumbers the listed rules from 1 in their new order and writes `priority` for each rule whose number changed, as separate requests. The list loads at most 100 rules ordered by priority and is not filtered by company, so rules of all companies are numbered in one sequence, while appending and compaction after deletion number each company separately ([E-ACC-BANK-174](/kb/rules/e-acc-bank-2/#e-acc-bank-174), [E-ACC-BANK-184](/kb/rules/e-acc-bank-2/#e-acc-bank-184)).

**Edge cases**

- Rules beyond the first 100 keep their old numbers, which can then duplicate the new ones.
- The writes are independent, so a failure can leave a partial order.

**Evidence** [RuleList.tsx L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/Settings/Rules/RuleList.tsx#L34-L43) `<module>`; [RuleList.tsx L154–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/components/features/Settings/Rules/RuleList.tsx#L154-L172) `<module>`; [bank_transaction_rule.py L91–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L91-L101) `BankTransactionRule.before_insert`; [bank_transaction_rule.py L173–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction_rule/bank_transaction_rule.py#L173-L179) `BankTransactionRule.after_delete`

---

<a id="e-acc-bank-426"></a>

### E-ACC-BANK-426 · Preset for the Frankfurter version two endpoint

`defaulting` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

When `service_provider` is frankfurter.dev - v2, both child tables are emptied and `api_endpoint` is taken from `get_api_endpoint` using the `use_http` choice. The result path is the single key `rate`. The only request parameter is `date` with the placeholder `{transaction_date}`; the two currencies are not sent as parameters because this provider carries them in the endpoint path ([E-ACC-BANK-356](/kb/rules/e-acc-bank-3/#e-acc-bank-356)).

**Conditions**

- `service_provider` equals frankfurter.dev - v2.

**Settings**

- Currency Exchange Settings `use_http` switches the preset endpoint to plain HTTP.

**Edge cases**

- This is the provider selected when the application is first set up ([E-SETUP-473](/kb/rules/e-setup-4/#e-setup-473)).

**Evidence** [currency_exchange_settings.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L82-L88) `CurrencyExchangeSettings.set_parameters_and_result`; [install.py L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L90-L96) `setup_currency_exchange`

---

<a id="e-acc-bank-427"></a>

### E-ACC-BANK-427 · Which callers rebuild the preset and which values are left alone

`automation` · trigger `validate, and the data patches that call set_parameters_and_result` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

The preset is applied by `set_parameters_and_result`, which runs first on every validation of the settings, before any live check. It acts only on the recognised provider values; for Custom, an empty provider or any other value it leaves `api_endpoint`, `req_params` and `result_key` exactly as entered, and `use_http` has no effect on them. The `disabled` flag is not read here. The newer data patch also calls the method after changing a stored frankfurter.app provider to frankfurter.dev, and then saves with `ignore_validate`, so no live check runs. An older patch delegates to that one, and only if it cannot be imported applies the method itself to a frankfurter.app setting and saves the same way.

**Conditions**

- The newer patch acts only when frankfurter.dev is among the options of `service_provider` and the stored provider is frankfurter.app.

**Evidence** [currency_exchange_settings.py L38–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L38-L39) `CurrencyExchangeSettings.validate`; [currency_exchange_settings.py L53–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L53-L88) `CurrencyExchangeSettings.set_parameters_and_result`; [update_currency_exchange_settings_for_frankfurter.py L4–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/update_currency_exchange_settings_for_frankfurter.py#L4-L17) `execute`; [update_currency_exchange_settings_for_frankfurter.py L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_currency_exchange_settings_for_frankfurter.py#L4-L10) `execute`; [update_currency_exchange_settings_for_frankfurter.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_currency_exchange_settings_for_frankfurter.py#L13-L20) `update_frankfurter_app_parameter_and_result`

---

<a id="e-acc-bank-428"></a>

### E-ACC-BANK-428 · Unhandled failures of the settings test request

`validation` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence high

Only failures raised by the request call itself are turned into a readable refusal. An HTTP error status or a body that is not valid JSON raises an error that this code does not handle, and the save fails with it. Filling the templates happens before the protected call and before the framework checks mandatory fields, so a missing (null) `api_endpoint` or parameter `value`, or a placeholder other than the three known names also fails with an unhandled error instead of a field message. The initial setup of the provider swallows only framework validation errors, so these other failures are not caught by it.

**Conditions**

- The live check runs, which means tests, installation and the setup wizard are not in progress.

**Refused when**

- An error status returned by the provider stops the save with the HTTP library error.
- A response body that cannot be decoded as JSON stops the save with the decoding error.

**Edge cases**

- An unknown placeholder or an unmatched brace in a parameter value or in the endpoint stops the save before any request is sent.

**Porting notes**

- Validate the templates and required fields before calling the provider, and report status and decoding failures as refusals.

**Evidence** [currency_exchange_settings.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L38-L43) `CurrencyExchangeSettings.validate`; [currency_exchange_settings.py L93–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L93-L109) `CurrencyExchangeSettings.validate_parameters`; [document.py L846–849](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L846-L849) `Document._save`; [document.py L1087–1088](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1087-L1088) `Document._validate`; [install.py L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L90-L96) `setup_currency_exchange`

---

<a id="e-acc-bank-429"></a>

### E-ACC-BANK-429 · Example address saved after a passing test

`state` · trigger `validate` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence medium

Only after the path and the rate check both pass, the settings write the final request address of the sample response into the read-only field `url`. Nothing is written when a check fails, and nothing is written when the live check is skipped, so `url` can then describe an earlier configuration. System Manager is the role that can write the settings, and Accounts User can read them, including this address.

**Conditions**

- The live check ran and passed.

**Porting notes**

- The HTTP library reports the address including the query parameters, so for exchangerate.host the stored `url` is expected to contain the access key. Mask or omit credentials in any stored example address.

**Open questions**

- The presence of the access key in the stored address follows from HTTP library behaviour and was not run.

**Evidence** [currency_exchange_settings.py L124–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L124-L124) `CurrencyExchangeSettings.validate_result`; [currency_exchange_settings.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L38-L43) `CurrencyExchangeSettings.validate`; [currency_exchange_settings.json L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L37-L42) `<module>`; [currency_exchange_settings.json L114–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L114-L135) `<module>`

---

<a id="e-acc-bank-430"></a>

### E-ACC-BANK-430 · Who can ask for a provider endpoint and how the arguments are read

`permission` · trigger `api:erpnext.accounts.doctype.currency_exchange_settings.currency_exchange_settings.get_api_endpoint, and called-by:CurrencyExchangeSettings.set_parameters_and_result` · applies to Currency Exchange Settings, Currency Exchange Settings Details, Currency Exchange Settings Result · confidence medium

This adds to [E-ACC-BANK-356](/kb/rules/e-acc-bank-3/#e-acc-bank-356). `get_api_endpoint` is open to any signed-in caller: guests are refused by the framework, and the method itself checks no role or document permission and reads no stored setting. Both arguments are optional; `service_provider` defaults to none and `use_http` to false. The provider name must match exactly, including frankfurter.app, which the settings form does not offer. In a web request the framework converts a `use_http` value sent as text, such as 0, to a number or boolean before the method tests whether it is true.

**Conditions**

- The method is exposed to web requests without guest access.

**Refused when**

- A guest calling the method is refused as not permitted to access the resource.

**Open questions**

- The exact conversion of text values by the argument checking library was not run.

**Evidence** [currency_exchange_settings.py L127–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L127-L149) `get_api_endpoint`; [__init__.py L496–504](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L496-L504) `is_whitelisted`; [typing_validations.py L14–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/typing_validations.py#L14-L16) `<module>`; [typing_validations.py L152–182](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/typing_validations.py#L152-L182) `transform_parameter_types`; [currency_exchange_settings.py L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.py#L65-L65) `CurrencyExchangeSettings.set_parameters_and_result`

---
