---
title: "E-ACC-BANK: rules 361 to 387"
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

For a bank leaf ledger take uncancelled company entries through the requested date with empty or null finance book. Require account read rights unless bypassed. The balance service can inherit party filters from request context, requiring party read access if both keys exist. Without a fiscal year at or before today return zero. For an uncovered future date check today’s fiscal year while retaining the requested posting cutoff. Use zero for an empty aggregate.

**Conditions**

- The tool supplies the bank ledger, cutoff and company and leaves account-currency mode enabled.
- The ledger is a leaf and no finance book is requested.

**Settings**

- A nonempty `currency_precision` default is taken as an integer, including zero. Otherwise precision follows `number_format` with a two-place fallback.

**Refused when**

- Without a permission bypass an unreadable ledger prevents calculation.
- An unreadable supplied party blocks a party-filtered balance.

**Formula**

Balance = sum of individually rounded account-currency debits − sum of individually rounded account-currency credits.

**Evidence** [bank_reconciliation_tool.py L120–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L120-L122) `get_account_balance`; [utils.py L200–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L248) `get_balance_on`; [utils.py L268–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L287) `get_balance_on`; [utils.py L303–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L343) `get_balance_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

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

The common validation hook exempts Bank Transaction. For other nonexempt documents outside metadata creation with a populated Company link named `company`, collect direct and dynamic Item, Customer and Supplier references on the document and child rows. A restricted master must allow the selected company. Match dynamic links only for the corresponding type.

**Conditions**

- The type is not exempt, metadata is not being created and a populated Company link exists.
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

**Formula**

Company allocation = round(allocation × party-side rate, base paid precision). Reference difference = company allocation − round(allocation × reference rate, same precision). Transaction amount = party allocation in matching currency, otherwise company allocation ÷ transaction rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for ordinary Pay or reversed Receive | Party for ordinary Receive or reversed Pay | Signed reference allocation and its base equivalent before sign normalization | Full cancellation of the accounting voucher exchanges debit and credit in each currency under E-ACC-BANK-386. Unlinking alone does not reverse GL rows. |

**Evidence** [bank_reconciliation_tool.py L1022–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L1022-L1030) `create_payment_entry_and_reconcile`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1546–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1557) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1570–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1570-L1636) `PaymentEntry.add_party_gl_entries`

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

**Evidence** [bank_transaction.py L397–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L397-L402) `unreconcile_transaction`; [general_ledger.py L770–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L770-L775) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`

---
