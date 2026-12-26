---
title: "E-ACC-GL: rules 241 to 360"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-241"></a>

### E-ACC-GL-241 · Fiscal series variables

`naming` · trigger `called-by:parse_naming_series_variable` · applies to all transactions · confidence high

For FY and TFY use posting date then transaction date then today, passing the document company when present. Without a document use today without company. Return the fiscal year name and request truncation only for TFY.

**Conditions**

- The variable is FY or TFY.

**Evidence** [utils.py L1734–1742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1734-L1742) `parse_naming_series_variable`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`

---

<a id="e-acc-gl-242"></a>

### E-ACC-GL-242 · Company series variable

`naming` · trigger `called-by:parse_naming_series_variable` · applies to all transactions · confidence high

For ABBR use the document company or the default company when the document or company is absent. Return its stored abbreviation or empty text when no company is available.

**Conditions**

- The requested variable is ABBR.

**Evidence** [utils.py L1744–1750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1744-L1750) `parse_naming_series_variable`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`

---

<a id="e-acc-gl-243"></a>

### E-ACC-GL-243 · Date series variables

`naming` · trigger `called-by:parse_naming_series_variable` · applies to all transactions · confidence high

For calendar variables follow a complete reference from Batch or Serial No first. When document dating is enabled use posting date, transaction date then posting timestamp, falling back to current time. Otherwise use current time. Emit padded two- or four-digit year for YY or YYYY, two-digit month or day for MM or DD and three-digit year day for JJJ. WW and unknown tokens use ISO week, mapping January weeks at least 52 to 00 and December weeks at most 1 to 53.

**Conditions**

- The token is neither fiscal nor abbreviation. Document dates require a document and enabled preference. Reference traversal requires both reference fields.

**Settings**

- Global Defaults `use_posting_datetime_for_naming_documents` selects document dates.

**Evidence** [utils.py L1752–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1752-L1766) `parse_naming_series_variable`; [naming.py L398–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L398-L408) `determine_consecutive_week_number`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`

---

<a id="e-acc-gl-244"></a>

### E-ACC-GL-244 · Chart preview

`report` · trigger `api:erpnext.accounts.utils.get_coa` · applies to Account · confidence high

Choose the requested chart or the request's remembered chart and store the choice back for expansion. Translate the all-accounts root selection to a null parent. Build the chart tree from its definition and return only rows with the chosen parent. The document type and root flag do not change this filter. The two standard choices load the plain or numbered chart directly. Otherwise use the first matching JSON chart name in directory order, searching verified charts first and unverified only when allowed. Walk children in definition order with a null initial parent. Skip name, number, type, category, root, group, tax rate and currency metadata. Prefix names having a truthy number with its trimmed text and a spaced hyphen. Use that display value as parent for recursion and mark rows expandable for a truthy group flag or any nonmetadata child.

**Conditions**

- A falsy chart reuses the request flag. Only exact `parent_account` matches survive.
- The tree builder receives a template without an existing company. A missing definition yields no iterable tree.

**Settings**

- The request flag `allow_unverified_charts` enables the second directory.

**Porting notes**

- A falsy chart definition returns null to an unguarded iteration.

**Evidence** [utils.py L1769–1785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1769-L1785) `get_coa`; [chart_of_accounts.py L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L90-L98) `identify_is_group`; [chart_of_accounts.py L109–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L109-L134) `get_chart`; [chart_of_accounts.py L251–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L251-L282) `build_tree_from_json`; [chart_of_accounts.py L285–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L285-L295) `get_chart_metadata_fields`

---

<a id="e-acc-gl-245"></a>

### E-ACC-GL-245 · Future stock voucher selection

`report` · trigger `called-by:update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

Combine posting date and time, then lock and select distinct type and number pairs for live stock ledger rows at or after that instant. Apply any item, warehouse, company and inclusive upper datetime restrictions. Order by posting timestamp then creation. The update wrapper forwards the resulting pairs, start date, company and warehouse mapping for reposting. Parse date and time strings first. For a duration use the time component after adding it to the minimum datetime.

**Conditions**

- Rows are uncancelled and meet the inclusive bounds and any supplied scope filters.

**Porting notes**

- Selection requests database row locks.

**Evidence** [utils.py L1788–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1788-L1797) `update_gl_entries_after`; [utils.py L1919–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1919-L1951) `get_future_stock_vouchers`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

---

<a id="e-acc-gl-246"></a>

### E-ACC-GL-246 · Repost order

`report` · trigger `called-by:get_stock_vouchers_to_repost_gl` · applies to Stock Ledger Entry, GL Entry · confidence high

Look up live stock rows by voucher numbers with an optional company constraint. Group by actual type and number and order by posting timestamp then creation. Append missing input pairs as a set difference. This can include additional types sharing a requested number.

**Conditions**

- The stock number is requested, the row is live and any company matches. Only unknown pairs are appended.

**Porting notes**

- Set iteration and unaggregated grouped timestamps leave some order unspecified.

**Evidence** [utils.py L1891–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1891-L1916) `sort_stock_vouchers_by_posting_date`

---

<a id="e-acc-gl-247"></a>

### E-ACC-GL-247 · Persisted repost list

`data-model` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

Reuse a nonempty saved voucher list immediately. Otherwise sort the input and save the sorted list only when a repost document exists and the list exceeds 100 vouchers. Return the sorted list even for smaller batches. Without a document or file pointer there is nothing to restore. Otherwise match one File by URL and repost field, decode its gzip JSON and restore voucher pairs from `gl_reposting_vouchers`, treating an absent list as empty.

**Conditions**

- Saving requires no restored list, a repost document and more than `GL_REPOSTING_CHUNK` vouchers.
- A stored file reference requires readable checkpoint data.

**Refused when**

- An unmatched file reference stops resumption and requests a fresh repost.
- If decompression or JSON decoding fails, resumption stops and the user must regenerate the checkpoint.

**Evidence** [utils.py L1855–1865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1855-L1865) `get_stock_vouchers_to_repost_gl`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [stock_ledger.py L812–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L812-L817) `get_saved_gl_reposting_vouchers`; [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`

---

<a id="e-acc-gl-248"></a>

### E-ACC-GL-248 · Resume stock repost

`automation` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

Empty input exits. Resolve a missing warehouse map, load the ordered voucher list and skip the stored integer progress count when present. Process chunks of 100 at GL debit precision or two places if falsy. Advance the stored index by the whole chunk size even for skipped vouchers. Commit each chunk outside tests. The initial warehouse map is resolved when missing but is not passed into voucher regeneration.

**Conditions**

- A nonempty voucher list is required. Restoring and saving progress require a repost document. Commits exclude tests.

**Steps**

1. Reconstruct the ordered list and apply the saved index.
2. Process each chunk in order.
3. Persist the processed count before the non-test commit.

**Porting notes**

- Expected entries later use the voucher's own inventory map. A later failure does not roll back earlier chunks.

**Evidence** [utils.py L1800–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1800-L1828) `repost_gle_for_stock_vouchers`; [utils.py L1844–1852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1844-L1852) `repost_gle_for_stock_vouchers`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [utils.py L1823–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1823-L1842) `repost_gle_for_stock_vouchers`

---

<a id="e-acc-gl-249"></a>

### E-ACC-GL-249 · Existing stock postings

`report` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

For nonempty voucher input fetch all uncancelled GL rows from the inclusive posting date with matching numbers. Retain name, account, credit, debit, center, project and both source identifiers. Group by type and number. Empty input returns an empty mapping. The lookup has no company, input type or result count restriction. Group each match under its actual voucher type.

**Conditions**

- The number matches and the entry is live on or after the supplied date.

**Evidence** [utils.py L1954–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1954-L1979) `get_voucherwise_gl_entries`

---

<a id="e-acc-gl-250"></a>

### E-ACC-GL-250 · Repost comparison

`validation` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

Unequal counts fail immediately. Every expected account must occur somewhere among the existing rows. Fail if any same-account pair with matching centers or either center blank has different rounded company debit or credit at the supplied precision. Different populated centers bypass amount comparison. No project or currency comparison occurs. Each compared side uses the numeric conversion and rounding rules in [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) through [E-ACC-GL-302](/kb/rules/e-acc-gl-3/#e-acc-gl-302).

**Conditions**

- Counts must agree, each account must exist and every center-compatible pair must agree after rounding.

**Edge cases**

- A same-account row with a different populated center still satisfies existence. Matching is not one-to-one.

**Evidence** [utils.py L1982–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1982-L2005) `compare_existing_and_expected_gle`

**Audit** round 2: faithful

---

<a id="e-acc-gl-251"></a>

### E-ACC-GL-251 · Replace stock accounting

`posting` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence medium

Skip vouchers outside submitted status. Obtain the voucher inventory map, regenerate expected entries and normalize signs. If expected rows exist and current rows are absent or differ, delete all GL and ordinary payment rows for this type and number, then repost in repost mode. Matching rows remain. Empty expected output deletes both sets without replacement. Advance payment deletion is a separate helper outside this combined delete.

**Conditions**

- The voucher has docstatus equal to 1. Replacement requires a nonempty changed expectation. Empty expectation requires deletion only.

**Open questions**

- Inventory account choices and valuation amounts depend on each stock voucher controller.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expected voucher debit roles | expected voucher credit roles | rebuilt normalized voucher amounts | Physical replacement removes prior rows including cancelled rows. |
| payment | eligible rebuilt debits | eligible rebuilt credits | derived from regenerated GL | Existing ordinary rows are deleted before replacement. |

**Evidence** [utils.py L1823–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1823-L1842) `repost_gle_for_stock_vouchers`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L1878–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1878-L1880) `_delete_gl_entries`; [utils.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1883-L1888) `_delete_accounting_ledger_entries`

---

<a id="e-acc-gl-252"></a>

### E-ACC-GL-252 · Stock account scope

`report` · trigger `called-by:get_stock_accounts` · applies to Stock Ledger Entry, GL Entry · confidence high

Start with company leaf accounts classified Stock. A nonempty supplied row list restricts by its account names. Otherwise a complete voucher pair restricts by journal account children for Journal Entry or GL rows for other types. Return deduplicated names without a status filter on source rows. Set conversion leaves output order unspecified.

**Conditions**

- Explicit rows take precedence over a complete voucher identity. Without either, retain all eligible accounts.

**Evidence** [utils.py L2008–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2008-L2042) `get_stock_accounts`

---

<a id="e-acc-gl-253"></a>

### E-ACC-GL-253 · Stock and GL comparison

`calculation` · trigger `called-by:get_stock_and_account_balance` · applies to Stock Ledger Entry, GL Entry · confidence high

Default date to today and fetch company-currency account balance with account permission bypass and no company argument to that lookup. Only if the company has more than one leaf Stock account select nongroup warehouses mapped to this account. Sum uncancelled stock value differences through the date, defaulting an empty sum to zero. Only a truthy company or nonempty warehouse list adds its respective restriction. Omitting both allows values across companies. The stock helper can expand groups or filter an item, but this call passes only leaves and no item. Round each total at journal account debit-in-account-currency precision and return both with the warehouse list. The ledger query itself sums database-rounded company debits less separately rounded credits at currency precision before the final conversion under [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299).

**Conditions**

- Warehouse selection requires more than one stock leaf. An empty list leaves stock unrestricted by warehouse.
- Only a supplied company limits the stock sum by company. The GL lookup disables the account check and leaves row permissions off.

**Formula**

Stock value = rounded sum of `stock_value_difference`, default zero. Ledger value = rounded company balance.

**Evidence** [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`; [utils.py L200–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L214) `get_balance_on`; [utils.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L270) `get_balance_on`; [utils.py L325–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L325-L343) `get_balance_on`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-254"></a>

### E-ACC-GL-254 · Stock adjustment proposal

`posting` · trigger `called-by:get_journal_entry` · applies to Stock Ledger Entry, GL Entry · confidence high

Return two account currency journal lines without saving. For a negative amount credit the warehouse account and debit the adjustment account. Otherwise debit the warehouse and credit the adjustment account, including for zero. Both lines use absolute magnitude.

**Conditions**

- The sign selects both sides. Zero follows the nonnegative path.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | warehouse for nonnegative amount or adjustment for negative | adjustment for nonnegative amount or warehouse for negative | absolute amount in account currency | This helper only prepares lines. |

**Evidence** [utils.py L2082–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2082-L2093) `get_journal_entry`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-255"></a>

### E-ACC-GL-255 · Report icon cleanup

`state` · trigger `called-by:check_and_delete_linked_reports` · applies to Desktop Icon · confidence medium

Find Desktop Icon rows pointing to the supplied report. Invoke document deletion for each returned result, doing nothing if there are no matches.

**Conditions**

- At least one matching icon exists.

**Porting notes**

- The delete call receives each result object rather than extracting its name.

**Open questions**

- Does the framework accept this result shape as a deletion identifier?

**Evidence** [utils.py L2096–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2096-L2101) `check_and_delete_linked_reports`

---

<a id="e-acc-gl-256"></a>

### E-ACC-GL-256 · Daily revaluation queue

`automation` · trigger `scheduler:daily_maintenance` · applies to Exchange Rate Revaluation · confidence high

During daily maintenance enqueue one long-queue revaluation task for each company with automatic revaluation enabled and frequency Daily. Pass company name and journal submission preference. Empty selections enqueue nothing. Automatic revaluation and automatic journal submission both default off.

**Conditions**

- Company `auto_exchange_rate_revaluation` equals 1 and `auto_err_frequency` is Daily.

**Settings**

- Company `auto_exchange_rate_revaluation` and `auto_err_frequency` select the run.

**Evidence** [utils.py L2122–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2122-L2139) `_auto_create_exchange_rate_revaluation_for`; [utils.py L2142–2146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2142-L2146) `auto_create_exchange_rate_revaluation_daily`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L590–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L590-L590) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-257"></a>

### E-ACC-GL-257 · Weekly revaluation queue

`automation` · trigger `scheduler:weekly` · applies to Exchange Rate Revaluation · confidence high

The weekly job enqueues the revaluation worker on the long queue once per eligible company. Pass name and submission preference. Companies configured for another frequency are skipped. Automatic revaluation and automatic journal submission both default off.

**Conditions**

- Company `auto_exchange_rate_revaluation` equals 1 and `auto_err_frequency` is Weekly.

**Settings**

- Company `auto_err_frequency` selects Weekly.

**Evidence** [utils.py L2122–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2122-L2139) `_auto_create_exchange_rate_revaluation_for`; [utils.py L2149–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2149-L2153) `auto_create_exchange_rate_revaluation_weekly`; [hooks.py L600–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L600-L601) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`

---

<a id="e-acc-gl-258"></a>

### E-ACC-GL-258 · Monthly revaluation queue

`automation` · trigger `scheduler:monthly_long` · applies to Exchange Rate Revaluation · confidence high

The long monthly schedule enqueues a long-queue worker with name and submission preference for every automatically revalued company configured as Monthly. All other companies are skipped. Automatic revaluation and automatic journal submission both default off.

**Conditions**

- Company `auto_exchange_rate_revaluation` equals 1 and `auto_err_frequency` is Monthly.

**Settings**

- Company `auto_err_frequency` selects Monthly.

**Evidence** [utils.py L2122–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2122-L2139) `_auto_create_exchange_rate_revaluation_for`; [utils.py L2156–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2156-L2160) `auto_create_exchange_rate_revaluation_monthly`; [hooks.py L604–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L604-L606) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`

---

<a id="e-acc-gl-259"></a>

### E-ACC-GL-259 · Run revaluation

`automation` · trigger `called-by:create_err_and_its_journals` · applies to Exchange Rate Revaluation · confidence high

Create a company revaluation dated today with zero rounding loss allowance and fetch calculated account data. With no accounts do nothing further. Otherwise save and submit the revaluation and generate journals. Only when enabled, submit the returned revaluation journal then the zero-balance journal, skipping missing identifiers. Automatic revaluation and automatic journal submission both default off. Journal preparation saves the zero-balance journal first. Submission reverses that order.

**Conditions**

- Saving requires populated accounts. Automatic journal submission requires `submit_err_jv` and an identifier for the respective journal.

**Steps**

1. Calculate the revaluation account data.
2. Save and submit only when the account collection is nonempty.
3. Generate journals and submit each returned identifier when the preference is active.

**Settings**

- Company `submit_err_jv` controls automatic submission.

**Porting notes**

- Journal creation and validation are detailed in [E-ACC-GL-363](/kb/rules/e-acc-gl-4/#e-acc-gl-363) through [E-ACC-GL-367](/kb/rules/e-acc-gl-4/#e-acc-gl-367).

**Evidence** [utils.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2119) `create_err_and_its_journals`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`; [exchange_rate_revaluation.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L369-L384) `ExchangeRateRevaluation.make_jv_entries`

---

<a id="e-acc-gl-260"></a>

### E-ACC-GL-260 · Settlement account eligibility

`defaulting` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, GL Entry · confidence high

An empty GL input yields no rows. Fetch all Receivable and Payable accounts across the companies present. For each GL row with a matching account name use the first matching account classification. Other accounts generate neither payment nor advance rows. Begin with zero net and no classification before the loop. Eligible rows replace both from the matching account before projection.

**Conditions**

- The GL batch is nonempty and the account is in the retrieved set.

**Porting notes**

- The lookup scans the account collection per row without a group or disabled predicate.

**Evidence** [utils.py L2163–2179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2179) `get_payment_ledger_entries`; [utils.py L2181–2184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2181-L2184) `get_payment_ledger_entries.get_account_type`; [utils.py L2189–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2189-L2192) `get_payment_ledger_entries`; [utils.py L2186–2197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2186-L2197) `get_payment_ledger_entries`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

---

<a id="e-acc-gl-261"></a>

### E-ACC-GL-261 · Settlement signs

`calculation` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, GL Entry · confidence high

For a Receivable take debit less credit. For a Payable take credit less debit. Apply the calculation independently in company and account currencies without rounding here. Negate both on cancellation and initialize the exclusion flag from the cancellation argument.

**Conditions**

- The row is eligible for the payment ledger. Cancellation reverses both signs.

**Formula**

Receivable amount = debit − credit. Payable amount = credit − debit. Cancellation multiplies each result by −1.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | receivable debit increases exposure and payable debit reduces it | payable credit increases exposure and receivable credit reduces it | signed net per currency | Negate both amounts. |

**Evidence** [utils.py L2189–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2189-L2201) `get_payment_ledger_entries`; [utils.py L2225–2229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2225-L2229) `get_payment_ledger_entries`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_cr_note_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`, `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-262"></a>

### E-ACC-GL-262 · Payment row references

`defaulting` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, GL Entry · confidence high

Resolve opposing type and number independently, using the source type or number when its opposite is empty. Carry posting and due dates, company, account and type, party pair, project, center, book, source identity and detail, account currency, signed amounts, cancellation indicator and remarks. Copy enabled dimension values directly from the GL row without applying defaults. Append the resulting payment row.

**Conditions**

- A missing opposing component falls back independently. Dimension copying iterates the returned enabled fields.

**Evidence** [utils.py L2203–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2203-L2235) `get_payment_ledger_entries`; [utils.py L2256–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2256-L2258) `get_payment_ledger_entries`; [accounting_dimension.py L349–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L365) `get_dimensions`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_cr_note_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

---

<a id="e-acc-gl-263"></a>

### E-ACC-GL-263 · Advance payment projection

`posting` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, GL Entry · confidence high

When an advance voucher number is present append an advance row before the ordinary payment row. Use company, source type, number and detail, targeting the advance voucher pair. Use event Submit only if both resolved ordinary opposing fields equal the source, otherwise Adjustment. Store the signed account amount and currency and cancellation indicator. Employee Advance additionally supplies signed company amount and transaction rate when non-null.

**Conditions**

- The row has `advance_voucher_no`. Extra base and rate fields require Employee Advance and non-null inputs.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | advance debit contribution | advance credit contribution | signed account amount and optional employee base | Carry the cancellation flag and signed reversal. |

**Evidence** [utils.py L2237–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2237-L2256) `get_payment_ledger_entries`; [utils.py L2261–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2261-L2287) `get_advance_ledger_entry`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

---

<a id="e-acc-gl-264"></a>

### E-ACC-GL-264 · Submit payment rows

`posting` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

For each projected row create a document, bypass permissions, pass advance adjustment, repost and outstanding flags unchanged and submit. Outstanding updates default to Yes. In mutable cancellation delink matching originals before submitting the excluded reversal. In immutable cancellation retain originals, force the new row linked and use the explicit posting date or today. Empty source batches do nothing. Immutable ledger mode defaults off.

**Conditions**

- The GL input is nonempty. Cancellation chooses the original-row treatment using immutable mode.

**Steps**

1. Create documents from the projected rows in order.
2. On cancellation apply the mutable or immutable treatment before submission.
3. Set execution flags and submit.

**Settings**

- Accounts Settings `enable_immutable_ledger` keeps original and reversing payment entries linked.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | signed debit contribution | signed credit contribution | projected company and account amounts | Mutable mode excludes both rows and immutable mode offsets linked amounts. |

**Evidence** [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`, `TestPaymentLedgerEntry.test_immutable_ledger_reversal_ignores_request_posting_date`

---

<a id="e-acc-gl-265"></a>

### E-ACC-GL-265 · Cancel advance event

`state` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

For a supplied advance payment row in mutable cancellation, find originals matching both source and opposing voucher pairs and the incoming event. Mark them delinked, change the event to Cancel and stamp current time and user. Neither detail number nor company limits this update. A missing row stops processing.

**Conditions**

- Cancellation is mutable, a row exists and its type is Advance Payment Ledger Entry.

**Evidence** [utils.py L2305–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2305-L2309) `create_payment_ledger_entry`; [utils.py L2424–2443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2443) `delink_original_entry`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

---

<a id="e-acc-gl-266"></a>

### E-ACC-GL-266 · Delink original settlements

`state` · trigger `called-by:create_payment_ledger_entry` · applies to Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

For ordinary mutable cancellation mark matching rows delinked and record time and user. Match company, account type and name, both party fields and both voucher pairs. Require matching detail only for partial cancellation. No previous delinking state is required.

**Conditions**

- A nonadvance row exists and cancellation is mutable. Only `partial_cancel` adds `voucher_detail_no`.

**Evidence** [utils.py L2305–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2305-L2309) `create_payment_ledger_entry`; [utils.py L2424–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2429) `delink_original_entry`; [utils.py L2445–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2445-L2468) `delink_original_entry`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-267"></a>

### E-ACC-GL-267 · Advance document registry

`defaulting` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees, Sales Order, Purchase Order, Leave Encashment, Gratuity, Employee Advance · confidence high

When given a payment side return its advance hook list or an empty list. Otherwise concatenate receivable then payable registrations without deduplication. ERPNext supplies Sales Order and Purchase Order respectively. Installed HRMS adds Leave Encashment, Gratuity and Employee Advance on the payable side.

**Conditions**

- A truthy `payment_type` limits the lookup to the corresponding side.

**Settings**

- The `advance_payment_receivable_doctypes` and `advance_payment_payable_doctypes` hooks define recognized advance targets.

**Evidence** [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-268"></a>

### E-ACC-GL-268 · Route outstanding refresh

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees, Sales Order, Purchase Order, Leave Encashment, Gratuity, Employee Advance · confidence high

Stop if either target identifier is absent. For registered advance types load the target lazily, recompute its total advance paid and exit without requiring a party. An advance ledger update requests this only when outstanding updates equal Yes and depreciation is not being reversed. Other targets require Sales Invoice, Purchase Invoice or Fees with both party fields. The standard order calculations are in [E-ACC-GL-369](/kb/rules/e-acc-gl-4/#e-acc-gl-369) and [E-ACC-GL-370](/kb/rules/e-acc-gl-4/#e-acc-gl-370). The installed HRMS handlers follow [E-ACC-GL-378](/kb/rules/e-acc-gl-4/#e-acc-gl-378) through [E-ACC-GL-381](/kb/rules/e-acc-gl-4/#e-acc-gl-381).

**Conditions**

- The target pair is populated. For advance ledger events the target must be registered, `update_outstanding` must be Yes and `is_reverse_depr_entry` false.

**Evidence** [utils.py L2319–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2333) `update_voucher_outstanding`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-269"></a>

### E-ACC-GL-269 · Persist payment residual

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

For a supported nonadvance target and complete party pair query the one voucher using both party fields and an exact account only when supplied. With no results leave the document untouched, including after cancellation. Otherwise take the first row, retain the old outstanding and assign the rounded account currency result in memory and directly in storage. The request has neither a sign selection nor a limit. It takes the first returned group without a final sort.

**Conditions**

- The type is in `OUTSTANDING_DOCTYPES` and both party fields exist. Writing requires a nonempty query result.
- Both voucher identifiers and party fields are present for a supported nonadvance voucher. Registered advances, including sales and purchase orders, exit separately.

**Formula**

New `outstanding_amount` = round(first `outstanding_in_account_currency`, target outstanding field precision).

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L2643–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2643-L2682) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2684–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2684-L2721) `QueryPaymentLedger.get_voucher_outstandings`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

---

<a id="e-acc-gl-270"></a>

### E-ACC-GL-270 · Propagate payment residual

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees · confidence medium

Stop if either the type or number is missing. A registered advance target recalculates its advance paid and exits. For Sales Invoice, Purchase Invoice or Fees require both party fields and request this voucher for the party, restricting to the exact account when supplied. No result ends processing. Otherwise retain the old balance, round the first account-currency residual at the outstanding field precision and write it both in memory and to the database even if unchanged. Synchronize terms only on request (off by default), call dunning review with the prior amount, persist status and notify listeners.

**Conditions**

- The query returned a row. Schedule synchronization additionally needs `update_payment_schedule`.
- Both voucher identifiers and party fields are present for a supported nonadvance voucher. Registered advances, including sales and purchase orders, exit separately.

**Steps**

1. Retain the prior outstanding before assigning and storing the rounded residual.
2. Run optional term updates, then review dunnings.
3. Refresh status and notify listeners.

**Open questions**

- How do Fees and any extension-defined outstanding documents update their own status?

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-gl-271"></a>

### E-ACC-GL-271 · Schedule synchronization target

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

Load the target unless already supplied. Skip nonsubmitted records, returns and empty schedules. Use conversion rate or one. If party account and document currencies differ, divide invoice outstanding by the rate to express it in schedule currency. Round the sum of current term outstandings less that target at invoice outstanding precision. The outstanding updater requests this only after writing a result and only with schedule synchronization enabled. Convert missing numeric amounts to zero and use one for a falsy numeric rate. Sort by due date then row index, both ascending for zero or positive differences and descending for negative ones. A missing date uses today.

**Conditions**

- The target has docstatus equal to 1, `is_return` is false and `payment_schedule` is nonempty.
- Both voucher identifiers and party fields are present for a supported nonadvance voucher. Registered advances, including sales and purchase orders, exit separately.
- The updater has a result and an explicit synchronization request. The target is submitted, has terms and is not a return.

**Formula**

Amount to apply = round(sum of term balances − converted invoice outstanding, invoice outstanding precision).

**Evidence** [utils.py L2375–2395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2395) `sync_payment_schedule_outstanding`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L2396–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2396-L2421) `sync_payment_schedule_outstanding`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-gl-272"></a>

### E-ACC-GL-272 · Term allocation order

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

For a positive difference sort by due date then index ascending and apply up to each term's outstanding to paid amount. For a negative difference reverse both sort keys and consume paid amounts across all terms before reversing discounts across the same order. Skip zero changes and stop each pass once the difference is zero. The outstanding updater requests this only after writing a result and only with schedule synchronization enabled. Missing due dates use today. Missing amounts convert to zero. A zero difference makes no changes.

**Conditions**

- A positive amount uses `paid_amount` only. A negative amount uses `paid_amount` then `discounted_amount`.
- Both voucher identifiers and party fields are present for a supported nonadvance voucher. Registered advances, including sales and purchase orders, exit separately.
- The updater has a result and an explicit synchronization request. The target is submitted, has terms and is not a return.

**Steps**

1. Order terms by date and index, reversing for restoration.
2. Consume paid capacity before any discount capacity.
3. Stop moving amounts when the difference reaches zero.

**Formula**

Positive change = min(remaining difference, term outstanding). Negative change = max(remaining difference, −current field value).

**Evidence** [utils.py L2393–2409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2393-L2409) `sync_payment_schedule_outstanding`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L2375–2395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2395) `sync_payment_schedule_outstanding`; [utils.py L2396–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2396-L2421) `sync_payment_schedule_outstanding`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-273"></a>

### E-ACC-GL-273 · Persist term movements

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

For each nonzero change decrease term outstanding and increase the selected paid or discounted field by that signed amount. Decrease base outstanding by the converted rounded change. Increase base paid by that base change only for paid amount movements. Save directly without changing modification time and round the remaining difference again. The outstanding updater requests this only after writing a result and only with schedule synchronization enabled. Use zero for missing amounts. Positive movements consume earliest outstanding first. Negative movements restore paid amounts latest first before discounts in the same order. Equal dates use index in the same direction. Discount movements leave base paid unchanged.

**Conditions**

- The change is nonzero. Updating `base_paid_amount` requires the selected field to be `paid_amount`.
- Both voucher identifiers and party fields are present for a supported nonadvance voucher. Registered advances, including sales and purchase orders, exit separately.
- The updater has a result and an explicit synchronization request. The target is submitted, has terms and is not a return.

**Steps**

1. Convert and round the signed movement.
2. Persist term balances without changing the modification timestamp.
3. Round the remaining difference before processing another term.

**Edge cases**

- There is no error here if term capacities leave a residual.

**Formula**

Base change = round(change × rate, term `base_outstanding` precision). Remaining difference = round(previous difference − change, invoice precision).

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L2375–2395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2395) `sync_payment_schedule_outstanding`; [utils.py L2396–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2396-L2421) `sync_payment_schedule_outstanding`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-gl-274"></a>

### E-ACC-GL-274 · Outstanding query state

`state` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Initialize empty voucher, common filter, date and result lists with null limits, bounds and search number. Before each call clear previous vouchers, common filters and results in place and null the bounds and limit. Assign the supplied voucher list directly, default missing common, dimension and date criteria to empty lists, set bounds, invoice and payment modes, limit and number, run and return the stored results.

**Conditions**

- A query call resets the preceding state before accepting new filters.

**Porting notes**

- Reusing the object can clear caller lists or previous results. After a null voucher assignment the next reset can attempt to clear null.

**Evidence** [utils.py L2476–2488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2476-L2488) `QueryPaymentLedger.__init__`; [utils.py L2490–2497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2490-L2497) `QueryPaymentLedger.reset`; [utils.py L2684–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2684-L2721) `QueryPaymentLedger.get_voucher_outstandings`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-275"></a>

### E-ACC-GL-275 · Voucher search predicates

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Build separate source and target predicates. A supplied voucher list restricts type and number by independent sets on each side. A supplied number also adds substring pattern matching to each respective number. No list or search text leaves that restriction absent.

**Conditions**

- Each nonempty selector contributes its own filter.

**Edge cases**

- Independent membership allows combinations absent from the requested pairs. Search text retains database wildcard behavior.

**Evidence** [utils.py L2499–2521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2499-L2521) `QueryPaymentLedger.query_for_outstanding`

---

<a id="e-acc-gl-276"></a>

### E-ACC-GL-276 · Signed outstanding limits

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Apply each truthy bound to account currency outstanding. Positive minimum is a lower bound and negative minimum an upper bound. Positive maximum is an upper bound and negative maximum a lower bound. All comparisons include equality. Zero disables that bound.

**Conditions**

- The corresponding `min_outstanding` or `max_outstanding` value must be truthy.

**Evidence** [utils.py L2523–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2523-L2542) `QueryPaymentLedger.query_for_outstanding`

---

<a id="e-acc-gl-277"></a>

### E-ACC-GL-277 · Limited invoice shortlist

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Only in limited invoice mode, group linked entries by opposing pair and party pair under opposing, common, dimension and posting criteria. Keep positive summed account balances. Order by the maximum self-referenced posting date then voucher number and take the limit. If results exist constrain both source and target number predicates to the returned numbers. Empty results add no restriction.

**Conditions**

- Both limit and `get_invoices` are truthy. A date contributes only on a full self-reference. Shortlist restriction requires results.

**Porting notes**

- The grouping omits account and the shortlist keeps only numbers.

**Evidence** [utils.py L2544–2575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2544-L2575) `QueryPaymentLedger.query_for_outstanding`

---

<a id="e-acc-gl-278"></a>

### E-ACC-GL-278 · Voucher amount aggregate

`calculation` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Sum linked company and account amounts grouped by originating type and number and both party fields. Apply source number and type predicates, common filters, dimension filters and voucher posting criteria. Select account, dates, currency, center and remarks alongside totals.

**Conditions**

- The row has delinked equal to 0 and all four filter families pass.

**Porting notes**

- Account and descriptive columns are not grouping keys.

**Formula**

Invoice amounts = sums of amount and `amount_in_account_currency` per originating voucher and party.

**Evidence** [utils.py L2577–2600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2577-L2600) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-279"></a>

### E-ACC-GL-279 · Outstanding aggregate

`calculation` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Sum linked amounts by opposing voucher type and number and party pair, using opposing voucher and common predicates only. Dimension and posting criteria from the originating side are absent here. Later settlements may therefore affect an earlier voucher selection.

**Conditions**

- The row has delinked equal to 0 and passes opposing and common predicates.

**Porting notes**

- Account is selected but not grouped.

**Formula**

Outstanding amounts = sums of amount and `amount_in_account_currency` per opposing voucher and party.

**Evidence** [utils.py L2602–2621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2602-L2621) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

---

<a id="e-acc-gl-280"></a>

### E-ACC-GL-280 · Combine invoice and outstanding

`calculation` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Left join the two aggregates on account, voucher type and number, party type and party. Return source identity, party, dates, currency, center and remarks with invoice, outstanding and paid values in both currencies. Apply the signed outstanding bounds. With no matching aggregate outstanding and computed paid values can remain null.

**Conditions**

- All join keys must match for a populated outstanding. Any amount predicates act after joining.

**Formula**

Paid amount in each currency = originating sum − opposing sum.

**Evidence** [utils.py L2623–2658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2623-L2658) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

---

<a id="e-acc-gl-281"></a>

### E-ACC-GL-281 · Invoice and payment result modes

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings` · applies to Payment Ledger Entry · confidence high

Invoice mode requires strictly positive account currency outstanding. Otherwise payment mode requires strictly negative outstanding. When neither is requested retain all signs, including zero. Apply any truthy final limit and return mapping rows without explicit final ordering.

**Conditions**

- Invoice selection takes precedence when both flags are true. A truthy limit restricts final row count.

**Evidence** [utils.py L2660–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2660-L2682) `QueryPaymentLedger.query_for_outstanding`

---

<a id="e-acc-gl-282"></a>

### E-ACC-GL-282 · Exchange journal setup

`defaulting` · trigger `called-by:create_gain_loss_journal` · applies to Journal Entry · confidence high

Create a system-generated multi-currency Exchange Gain Or Loss journal in the given company using the requested posting date or today. Read the party account currency and require a gain or loss account before proceeding.

**Conditions**

- A missing date uses today. An empty `gain_loss_account` prevents posting.

**Refused when**

- An absent offset account stops creation and requests the company's exchange difference account.

**Evidence** [utils.py L2724–2756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2756) `create_gain_loss_journal`

---

<a id="e-acc-gl-283"></a>

### E-ACC-GL-283 · Exchange offset currency

`validation` · trigger `called-by:create_gain_loss_journal` · applies to Journal Entry · confidence high

Resolve the gain or loss account currency, falling back to its company's default. It must equal the journal company's default currency. A foreign offset is not converted.

**Conditions**

- The resolved offset currency differs from company currency.

**Refused when**

- A mismatch prevents journal creation and identifies the offset account and required currency.

**Evidence** [utils.py L2755–2759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2755-L2759) `create_gain_loss_journal`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-gl-284"></a>

### E-ACC-GL-284 · Exchange difference legs

`posting` · trigger `called-by:create_gain_loss_journal` · applies to Journal Entry · confidence high

Append the party account with party pair, first reference and detail, stored account currency and zero rate. Append the offset account with second reference and detail and rate one. Assign the absolute exchange difference to the caller's selected company side and reverse side respectively and explicitly initialize the corresponding account currency fields to zero. Both lines use the supplied center or company default and project, then overlay supplied dimensions. Save, submit and return the journal name. The company amount conversion pass explicitly skips this multicurrency Exchange Gain Or Loss journal.

**Conditions**

- Each missing center defaults independently. Dimension overlay occurs only when dimensions are supplied.

**Steps**

1. Append the party line with its reference.
2. Append the offset line with the other reference and opposite direction.
3. Save, submit and return the journal identifier.

**Settings**

- Company `cost_center` supplies the fallback.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | party if the first side is debit or otherwise offset | offset if reverse side is credit or otherwise party | absolute exchange difference in company currency with account sides initialized to zero | Linked generated journals are eligible for cancellation under E-ACC-GL-206. |

**Evidence** [utils.py L2724–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2751) `create_gain_loss_journal`; [utils.py L2761–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2761-L2801) `create_gain_loss_journal`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`

---

<a id="e-acc-gl-285"></a>

### E-ACC-GL-285 · Eligible party types

`report` · trigger `called-by:get_party_types_from_account_type` · applies to Journal Entry · confidence high

Return the names of all Party Type records whose configured account classification equals the argument. The lookup adds no company or activity filter.

**Evidence** [utils.py L2804–2805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2804-L2805) `get_party_types_from_account_type`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-286"></a>

### E-ACC-GL-286 · Imbalance monitor

`automation` · trigger `scheduler:daily_maintenance` · applies to Ledger Health Monitor, Ledger Health · confidence high

Exit if monitoring is disabled. Otherwise take today's date as the end, subtract the absolute configured number of days for the start and collect configured company names and a shared run timestamp. When debit-credit checks are enabled run Voucher-wise Balance with `from_date` and `to_date` and update health for that check. Monitoring and both mismatch switches default off. The lookback defaults to 60 days.

**Conditions**

- Ledger Health Monitor `enable_health_monitor` and `debit_credit_mismatch` are both enabled for this report.

**Settings**

- Ledger Health Monitor `monitor_for_last_x_days` controls the window and companies controls scope.

**Evidence** [utils.py L2821–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2836) `run_ledger_health_checks`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L591–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L591-L591) `<module>`; [ledger_health_monitor.json L16–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L16-L47) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-287"></a>

### E-ACC-GL-287 · Cross-ledger monitor

`automation` · trigger `scheduler:daily_maintenance` · applies to Ledger Health Monitor, Ledger Health · confidence high

Independently of the debit-credit check, run General and Payment Ledger Comparison for the configured companies from today minus the absolute lookback through today. Supply `period_start_date` and `period_end_date` and send reported vouchers, timestamp and scan scope to health maintenance. Monitoring and both mismatch switches default off. The lookback defaults to 60 days.

**Conditions**

- Ledger Health Monitor `enable_health_monitor` and `general_and_payment_ledger_mismatch` are both enabled.

**Settings**

- Ledger Health Monitor `general_and_payment_ledger_mismatch` enables comparison.

**Evidence** [utils.py L2821–2830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2830) `run_ledger_health_checks`; [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L591–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L591-L591) `<module>`; [ledger_health_monitor.json L16–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L16-L47) `<module>`

---

<a id="e-acc-gl-288"></a>

### E-ACC-GL-288 · Collect health exceptions

`report` · trigger `called-by:run_ledger_health_checks` · applies to Ledger Health Monitor, Ledger Health · confidence high

Load the named Report once. Execute its script separately for each company with the supplied filters, reading the second result component. Union voucher type and number pairs across companies, losing repeated occurrences and company identity. No companies yields an empty set. A company key in the supplied filters overrides the loop company.

**Conditions**

- A report invocation requires a configured company.

**Evidence** [utils.py L2847–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2847-L2854) `get_vouchers_reported_by`

---

<a id="e-acc-gl-289"></a>

### E-ACC-GL-289 · Maintain health findings

`state` · trigger `called-by:run_ledger_health_checks` · applies to Ledger Health Monitor, Ledger Health · confidence high

For each enabled check keep the first existing record in name order per still-reported pair. Treat other copies as stale only for reported pairs or pairs found in GL for scanned companies and inclusive dates, including cancelled GL rows. Delete stale copies, refresh timestamps on retained records and create a flagged finding per newly reported pair. Preserve unscanned records.

**Conditions**

- The check is enabled. Stale removal requires current reporting or evidence in the scan. Without companies no extra pairs qualify.

**Steps**

1. Partition existing records for the check by voucher pair.
2. Delete stale records, update retained timestamps and save new findings.

**Evidence** [utils.py L2832–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2832-L2844) `run_ledger_health_checks`; [ledger_health.py L28–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L28-L43) `update_ledger_health`; [ledger_health.py L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L46-L59) `get_kept_and_stale_ledger_health`; [ledger_health.py L62–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L62-L77) `get_vouchers_in_scan`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-290"></a>

### E-ACC-GL-290 · Voucher balance exceptions

`report` · trigger `report:Voucher-wise Balance` · applies to Ledger Health Monitor, Ledger Health · confidence high

Validate the date range and require company access. Group live GL rows by voucher type and number for that company. Apply any exact voucher type and inclusive posting bounds. Output type, number, total debit and total credit only where the two company totals differ, with no tolerance. Reject a start datetime strictly later than the end when both exist. Equal endpoints are valid. Require Company select permission and membership in any nonempty list of allowed companies applicable to Company itself. Do not check its linked records.

**Conditions**

- The company matches, `is_cancelled` equals 0, optional filters pass and total debit differs from total credit.
- Comparison requires both endpoints. A nonempty company permission list restricts selection.

**Refused when**

- Omitting the company stops the report and requests one.
- Company permission validation can deny access to the requested company.
- A reversed date range is refused and the user must correct the start and end dates.

**Evidence** [utils.py L2832–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2832-L2836) `run_ledger_health_checks`; [voucher_wise_balance.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L12-L21) `execute`; [voucher_wise_balance.py L24–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L24-L54) `get_columns`; [voucher_wise_balance.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L57-L71) `get_data`; [voucher_wise_balance.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L74-L82) `apply_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`

---

<a id="e-acc-gl-291"></a>

### E-ACC-GL-291 · Comparison report totals

`report` · trigger `report:General and Payment Ledger Comparison` · applies to Ledger Health Monitor, Ledger Health · confidence high

Separate company Receivable and Payable accounts. Explicit account selection replaces both lists, classifying every selected nonreceivable as payable. Restrict live GL and linked payment rows by company and accounts plus optional source number, inclusive posting dates and party fields. Group by company, account, originating pair, party pair and opposing pair, defaulting blank GL opposing components to source. Sum debit less credit for receivables and the inverse for payables in both currencies. Compare with summed signed payment amounts. Reject a reversed period only when both dates exist. The account lookups bypass list permissions, with no leaf or disabled test and no company filter on the explicit name lookup.

**Conditions**

- Each side is queried only with accounts. GL rows must be live and payment rows linked.
- The period start may equal the end.

**Refused when**

- When the start datetime exceeds the end the user must correct the range before comparison.

**Evidence** [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [general_and_payment_ledger_comparison.py L25–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L25-L46) `General_Payment_Ledger_Comparison.get_accounts`; [general_and_payment_ledger_comparison.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L61-L128) `General_Payment_Ledger_Comparison.get_gle`; [general_and_payment_ledger_comparison.py L130–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L130-L182) `General_Payment_Ledger_Comparison.get_ple`; [general_and_payment_ledger_comparison.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L48-L59) `General_Payment_Ledger_Comparison.generate_filters`; [general_and_payment_ledger_comparison.py L419–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L419-L427) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-292"></a>

### E-ACC-GL-292 · Comparison exceptions and access

`report` · trigger `report:General and Payment Ledger Comparison` · applies to Ledger Health Monitor, Ledger Health · confidence high

When a payment key is absent from GL but its self-referenced equivalent exists there, fold the amounts under that equivalent. Round each subsequent addition to 9 places. Compare full tuples as sets and combine unmatched balances by the eight identity fields. Keep only readable party types and list-visible party names. Return the identity, account currency and both ledgers' company and account balances. Payment-only keys start with zero GL amounts and GL-only keys may lack payment amounts.

**Conditions**

- Folding requires an absent exact key and present self key. Exact matches disappear and restricted parties are removed.

**Evidence** [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [general_and_payment_ledger_comparison.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L12-L12) `<module>`; [general_and_payment_ledger_comparison.py L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L184-L208) `General_Payment_Ledger_Comparison.compare`; [general_and_payment_ledger_comparison.py L210–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L210-L227) `General_Payment_Ledger_Comparison.fold_reconciled_allocations`; [general_and_payment_ledger_comparison.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L229-L233) `General_Payment_Ledger_Comparison.remove_restricted_parties`; [general_and_payment_ledger_comparison.py L248–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L248-L258) `General_Payment_Ledger_Comparison.get_account_currencies`; [general_and_payment_ledger_comparison.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L406-L416) `General_Payment_Ledger_Comparison.run`; [general_and_payment_ledger_comparison.py L284–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L284-L404) `General_Payment_Ledger_Comparison.get_columns`; [general_and_payment_ledger_comparison.py L235–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L235-L246) `General_Payment_Ledger_Comparison.get_permitted_parties`; [general_and_payment_ledger_comparison.py L260–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L260-L282) `General_Payment_Ledger_Comparison.generate_data`

---

<a id="e-acc-gl-293"></a>

### E-ACC-GL-293 · Register reconciliation schedule

`automation` · trigger `called-by:AccountsSettings.validate_and_sync_auto_reconcile_config` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

On settings validation check a changed interval as an integer strictly above zero and below 60 minutes. Synchronize only if automatic reconciliation is enabled. The helper's omitted argument defaults to 15, while a falsy argument tries the setting then 15. Lock the Scheduler Event document type record and reuse or insert the event matching Process Payment Reconciliation and its queued-document trigger, bypassing permissions. Automatic reconciliation defaults off. Its configured interval defaults to 15 minutes.

**Conditions**

- The validation range applies only to changed intervals. The settings caller requires `auto_reconcile_payments`. Insert only if the event is missing.

**Settings**

- Accounts Settings `auto_reconciliation_job_trigger` controls minute spacing.

**Refused when**

- An out-of-range changed interval is refused with the valid minute interval.

**Porting notes**

- The type lock serializes concurrent registrations.

**Evidence** [utils.py L2857–2874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2874) `sync_auto_reconcile_config`; [accounts_settings.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L188-L194) `AccountsSettings.validate_and_sync_auto_reconcile_config`; [accounts_settings.json L415–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L415-L420) `<module>`; [accounts_settings.json L517–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L517-L523) `<module>`

---

<a id="e-acc-gl-294"></a>

### E-ACC-GL-294 · Upsert reconciliation job

`automation` · trigger `called-by:AccountsSettings.validate_and_sync_auto_reconcile_config` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

Find a Scheduled Job Type by the queued reconciliation method. Update the existing job or insert one linked to the scheduler event, using Cron frequency with minutes starting at zero and stepping by the interval every hour, every day. Enable logging and clear the stopped flag. Both paths bypass permissions. The scheduled method checks the switch again before selecting queued work under [E-ACC-GL-373](/kb/rules/e-acc-gl-4/#e-acc-gl-373).

**Conditions**

- A matching method selects update. No matching method selects insertion.

**Edge cases**

- This routine does not stop a job when automation is disabled.

**Evidence** [utils.py L2863–2865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2863-L2865) `sync_auto_reconcile_config`; [utils.py L2875–2900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2875-L2900) `sync_auto_reconcile_config`; [process_payment_reconciliation.py L194–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L207) `trigger_reconciliation_for_queued_docs`

---

<a id="e-acc-gl-295"></a>

### E-ACC-GL-295 · Permission-bearing links

`data-model` · trigger `called-by:build_qb_match_conditions` · applies to all transactions · confidence high

Group metadata field names by linked type in metadata order. Include only Link fields with populated options that do not ignore user permissions. Dynamic links and skipped fields contribute nothing.

**Conditions**

- The field is Link, has options and `ignore_user_permissions` is false.

**Evidence** [utils.py L2903–2911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2903-L2911) `get_link_fields_grouped_by_option`

---

<a id="e-acc-gl-296"></a>

### E-ACC-GL-296 · Query permission criteria

`permission` · trigger `called-by:build_qb_match_conditions` · applies to all transactions · confidence high

Request structured match filters for the type and user. For each linked type and allowed list, start with name membership if it is the queried type. Replace that condition for every mapped field with field membership, allowing null or blank as well only outside strict mode. Append only the final condition for each option. Missing filters yield an empty list. Strict mode defaults off. In structured mode ignored or missing user permissions give no filters. Consider the type’s own name first, then eligible links. Include permissions with no applicability restriction or matching the queried type. For the name field with a reference type, test restricted permissions against that reference instead. Retain only populated allowed lists by linked type.

**Conditions**

- Each option needs a same-type name or at least one qualifying link field. Blank acceptance requires strict permissions off.
- The query engine returns structured lists only when it honors user permissions.

**Settings**

- System Settings `apply_strict_user_permissions` disables the blank link exception.

**Edge cases**

- A later field overwrites earlier fields and any same-type name condition.

**Evidence** [utils.py L2914–2941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2941) `build_qb_match_conditions`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`; [query.py L1650–1657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1650-L1657) `Engine.get_doctype_link_fields`; [query.py L1851–1888](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1851-L1888) `Engine.build_match_conditions`; [system_settings.json L262–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L262-L268) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-297"></a>

### E-ACC-GL-297 · Refresh a linked subscription

`state` · trigger `called-by:update_subscription_on_invoice_update` · applies to Subscription, Sales Invoice, Purchase Invoice · confidence high

If the supplied invoice carries a subscription identifier, load that subscription, invoke its status recalculation and save with permissions bypassed. Without an identifier leave subscriptions unchanged. The optional method argument is unused.

**Conditions**

- The invoice has a populated subscription link.

**Porting notes**

- The payment-to-invoice call sequence is recorded in [E-ACC-GL-315](/kb/rules/e-acc-gl-3/#e-acc-gl-315) and the subscription decision order in [E-ACC-GL-326](/kb/rules/e-acc-gl-3/#e-acc-gl-326).

**Evidence** [utils.py L2948–2950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2948-L2950) `update_subscription_on_invoice_update`; [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`

---

<a id="e-acc-gl-298"></a>

### E-ACC-GL-298 · Monetary field precision

`defaulting` · trigger `called-by:get_field_precision` · applies to GL Entry, Payment Ledger Entry · confidence high

Honor a truthy field precision first. Otherwise for currency fields use configured currency precision including zero, then decimal places from the number format. Use a currency-specific format only if enabled and available for the supplied or resolved field currency. Other fields default to integer float precision or three places when falsy.

**Conditions**

- Format lookup requires no explicit field or currency precision. Currency-specific formatting must be enabled and a format must exist.

**Settings**

- System Settings `use_number_format_from_currency` enables the currency override. Defaults `currency_precision` and `float_precision` control the earlier choices.

**Evidence** [utils.py L1820–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1820-L1820) `repost_gle_for_stock_vouchers`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`

---

<a id="e-acc-gl-299"></a>

### E-ACC-GL-299 · Float conversion and rounding mode

`calculation` · trigger `called-by:flt` · applies to GL Entry, all transactions · confidence high

Return zero immediately for null, even with an invalid rounding method. For other inputs start with the supplied value and remove commas from text before converting to floating point. Only a non-null precision triggers rounding, including precision zero. Prefer an explicit rounding method, then the system setting and finally legacy banker's rounding. Conversion errors yield zero. An invalid rounding method propagates as an error. Before selecting a method, convert precision to an integer, retrying through a float and defaulting to zero if both attempts fail.

**Conditions**

- Null input exits immediately. Only a non-null precision triggers rounding. Without an explicit or configured method use legacy mode.

**Settings**

- System Settings `rounding_method` selects legacy banker's, banker's or commercial rounding.

**Refused when**

- An unrecognized method stops conversion with the unknown method identified.

**Formula**

Converted value = float of cleaned input, rounded at the requested precision when supplied.

**Evidence** [general_ledger.py L549–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L549-L551) `get_debit_credit_difference`; [data.py L1148–1162](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1162) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-300"></a>

### E-ACC-GL-300 · Legacy rounding ties

`calculation` · trigger `called-by:flt` · applies to GL Entry, all transactions · confidence high

For legacy banker's rounding scale by ten to the requested precision and round that intermediate value to eight decimals. At exact halves use ties to even when precision is zero, otherwise choose the floor plus one even for negative numbers. Round other values to nearest integer and undo scaling.

**Conditions**

- Legacy banker's rounding was selected.

**Formula**

Scale = 10^precision. Result = selected integer / scale.

**Evidence** [general_ledger.py L549–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L549-L551) `get_debit_credit_difference`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-301"></a>

### E-ACC-GL-301 · Banker's rounding ties

`calculation` · trigger `called-by:flt` · applies to GL Entry, all transactions · confidence high

For standard banker's rounding return zero for a zero input or scaled magnitude. Round scaled absolute magnitude to 12 decimals. If epsilon is below half and distance of the fractional part from half is strictly below epsilon, choose the even adjacent integer. Otherwise round to nearest integer. Restore sign and scale.

**Conditions**

- Standard banker's rounding was selected and the scaled magnitude is nonzero.

**Formula**

Magnitude = round(abs(input) × 10^precision, 12). Epsilon = 2^(log base 2 of magnitude − 52).

**Evidence** [general_ledger.py L549–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L549-L551) `get_debit_credit_difference`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-302"></a>

### E-ACC-GL-302 · Commercial rounding

`calculation` · trigger `called-by:flt` · applies to GL Entry, all transactions · confidence high

Commercial rounding returns zero for zero. Use one floating point unit in the last place at the absolute input as the correction. For a finite number whose correction reaches one quarter of the rounding step, quantize the exact float as a decimal with half ties away from zero and convert back. Otherwise add the correction with the input sign and round to the requested places.

**Conditions**

- Commercial mode is selected. The exact decimal branch requires a finite value and correction at least a quarter step.

**Formula**

Step = 10^−precision. Normal result = round(input + signed correction, precision).

**Evidence** [general_ledger.py L549–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L549-L551) `get_debit_credit_difference`; [data.py L1282–1284](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1284) `_round_away_from_zero`; [data.py L1304–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1304-L1313) `_round_away_from_zero`

---

<a id="e-acc-gl-303"></a>

### E-ACC-GL-303 · Cross-party mapping exclusions

`integration` · trigger `called-by:get_mapped_doc` · applies to Sales Order, Sales Invoice, Delivery Note · confidence high

For the submitted sales order to purchase order mapping and the cited intercompany mappings, exclude the source tax category, tax ID, withholding category, taxes and charges, address display, contact display, mobile, email and person, shipping and dispatch addresses, payment terms template and language from automatic copying. The delivery mapping additionally excludes `set_warehouse`. The invoice mapping excludes that field and `cost_center`.

**Conditions**

- The mapper uses `CROSS_PARTY_FIELD_NO_MAP` and the source must have docstatus equal to 1.

**Evidence** [party.py L56–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L56-L70) `<module>`; [sales_order.py L2103–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2103-L2112) `make_purchase_order`; [sales_invoice.py L3440–3455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3440-L3455) `make_inter_company_transaction`; [delivery_note.py L2070–2077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2070-L2077) `make_inter_company_transaction`

---

<a id="e-acc-gl-304"></a>

### E-ACC-GL-304 · Default billing selection and display

`permission` · trigger `called-by:set_address_details` · applies to all transactions · confidence high

Where no party billing address is supplied, choose one enabled linked address ordered by primary flag descending. With no match there is no display. When rendering a named address, load it from cache and check permission unless the internal caller bypasses checks. Dictionary inputs skip the named document lookup.

**Conditions**

- The link matches both party type and name and disabled equals 0. A nonempty nondictionary address and enabled permission checks trigger access validation.

**Refused when**

- Rendering an inaccessible named address is denied when permission checking is active.

**Evidence** [party.py L259–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L259-L267) `set_address_details`; [party.py L1239–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1239-L1241) `render_address`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`

**Tests cited** `PartyTestCase.test_billing_address_outside_the_company_needs_address_read`

---

<a id="e-acc-gl-305"></a>

### E-ACC-GL-305 · Reporting exchange inputs

`validation` · trigger `validate` · applies to GL Entry · confidence high

For reporting conversion return no rate if either currency is absent. Both populated currencies must be strings naming existing currencies. Equal validated currencies give a unit rate without a date lookup. Otherwise normalize the transaction date before selecting a rate. When both dates are absent the date helper supplies today.

**Conditions**

- The company has a reporting currency.
- Both currencies are populated for registry checks. Unequal currencies require a date.

**Refused when**

- A nonstring or unknown currency blocks conversion and identifies the invalid input.
- A missing date after normalization stops rate selection and reports an invalid transaction date.

**Evidence** [utils.py L101–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L115) `get_exchange_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-306"></a>

### E-ACC-GL-306 · Historical exchange priority

`defaulting` · trigger `validate` · applies to GL Entry · confidence high

For reporting, search direct Currency Exchange records no later than the key date with no buying or selling filter. Unless stale rates are enabled also require a date strictly later than the key date minus the configured days. Choose the latest date then descending name. Return a non-null direct rate even when zero. Only on absence try the reciprocal of a truthy reverse rate under the same date bounds. Stale rates are allowed by default. The configured age defaults to one day when that allowance is disabled.

**Conditions**

- The company has a reporting currency.
- Currencies differ. Reverse lookup requires no direct result.

**Settings**

- Accounts Settings `allow_stale` removes the lower bound determined by `stale_days`.

**Evidence** [utils.py L117–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L134) `get_exchange_rate`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [accounts_settings.json L202–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L202-L215) `<module>`

---

<a id="e-acc-gl-307"></a>

### E-ACC-GL-307 · Pegged exchange fallback

`calculation` · trigger `validate` · applies to GL Entry · confidence high

After stored rates fail, disabled exchange settings return zero. Otherwise when pegging is enabled map each source to its peg and ratio. For two pegged currencies use the shared base or recursively resolve their different bases. With only a direct source peg to destination return the source ratio, and with the reverse relationship return the reciprocal destination ratio. A missing base rate or no peg match lets provider lookup continue. Pegging defaults off. Read all Pegged Currency Details under Pegged Currencies, keeping the last returned ratio per source as a float. There is no zero divisor guard here.

**Conditions**

- The company has a reporting currency.
- Stored rates are unavailable, exchange is enabled and the pegging option is true. A truthy peg result ends lookup.

**Settings**

- Currency Exchange Settings disabled stops fallback and Accounts Settings `allow_pegged_currencies_exchange_rates` enables pegs.

**Formula**

Two-peg rate = destination ratio × base rate / source ratio, with unit base rate for a common peg.

**Evidence** [utils.py L136–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L144) `get_exchange_rate`; [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [accounts_settings.json L601–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L601-L607) `<module>`

---

<a id="e-acc-gl-308"></a>

### E-ACC-GL-308 · Provider and exchange cache

`integration` · trigger `validate` · applies to GL Entry · confidence medium

For a company with reporting currency, convert default currency to reporting currency on transaction date or else posting date. After stored lookups, disabled exchange settings return zero. Try enabled pegging first under [E-ACC-GL-307](/kb/rules/e-acc-gl-3/#e-acc-gl-307), then check the directed pair and date cache. On a falsy miss require a system user and substitute any peg bases and the date into the configured request parameters, URL-encoded endpoint substitutions and successive JSON result keys. Use `currency_exchange_request_timeout` or 10 seconds and require HTTP success. Reject boolean responses and require a positive finite float before caching for 21600 seconds. Recheck the positive finite float on retrieval, then for enabled pegs multiply by the destination ratio and divide by the source ratio. Propagate permission errors. Other errors in this provider path log, prompt for manual entry and yield zero. Store the returned rate on the GL row. A falsy rate blocks validation, otherwise multiply each company side by that rate and convert to float without explicit rounding.

**Conditions**

- The company has a reporting currency.
- Stored and peg lookups have not returned a rate. Only a cache miss invokes the external provider.
- The cache path requires enabled exchange settings and no earlier rate. A falsy final rate prevents posting.

**Settings**

- Currency Exchange Settings defines the endpoint, parameter list and response path.
- Currency Exchange Settings disabled stops fallback and Accounts Settings `allow_pegged_currencies_exchange_rates` enables pegs.
- The site setting `currency_exchange_request_timeout` overrides the default timeout.

**Refused when**

- A nonsystem user on a cache miss receives an access refusal to retrieve an external rate.
- A boolean provider value fails validation and leads to a manual rate request.
- A nonpositive or nonfinite fetched value fails before caching and leads to a manual rate request.
- An invalid cached or retrieved float fails the final check and results in a manual rate request.
- A missing or zero rate blocks posting and requests a manual exchange record for the currency pair and date.

**Open questions**

- The provider response and precision are external inputs.

**Evidence** [utils.py L146–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L146-L210) `get_exchange_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [utils.py L124–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L124-L144) `get_exchange_rate`; [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`; [gl_entry.py L307–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L307-L316) `GLEntry.set_amount_in_reporting_currency`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-309"></a>

### E-ACC-GL-309 · Invoice metadata on recognition

`defaulting` · trigger `called-by:make_gl_entries` · applies to Sales Invoice, Purchase Invoice · confidence high

Use the supplied posting date or invoice posting date to resolve the company's fiscal year. Seed company, fiscal year, source type and name, remarks or alternate remark, zero monetary sides, opening flag default No, empty party pair, project, netting flag, detail and subtype. Apply regional then application fields. For each dimension prefer a populated item value to the invoice value and skip lists or mappings. Overlay the explicit recognition line last.

**Conditions**

- Direct deferred entries are being built. Item overrides require truthy values.

**Refused when**

- Multiple returned fiscal years prevent line construction and request company-specific year configuration.

**Evidence** [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries.post`; [accounts_controller.py L1688–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1741) `AccountsController.get_gl_dict`

---

<a id="e-acc-gl-310"></a>

### E-ACC-GL-310 · Direct recognition currency

`validation` · trigger `called-by:make_gl_entries` · applies to Sales Invoice, Purchase Invoice · confidence high

Resolve a missing account currency from the account. Sales invoices check it against company and populated invoice currencies, while purchase invoices skip that particular validation. Both require a conversion rate for foreign accounts. Keep supplied nonzero account sides. For a nonzero base side missing its account amount, copy base in company currency or divide by the rate and round to two decimal places. Neither invoice type obtains transaction currency fields in this shared builder branch.

**Conditions**

- An account is present. Foreign conversion requires a truthy rate and fallback calculation requires a nonzero base side and falsy corresponding account side.

**Refused when**

- A sales account currency outside the permitted set is rejected with the account and allowed currencies.
- A foreign account without a conversion rate is refused with its identity and currency.

**Evidence** [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries.post`; [accounts_controller.py L1743–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1790) `AccountsController.get_gl_dict`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-311"></a>

### E-ACC-GL-311 · Cancellation unlink gate

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry · confidence high

On cancellation of these invoices, payments and journals, cancel generated notes, then exchange journals and any applicable common party journal. Only then invoke payment unlinking if enabled. Turning off unlinking does not skip the preceding cleanup. The invoice unlink switch defaults on. Bank transaction removal is called before these type-specific operations.

**Conditions**

- The transaction is Sales Invoice, Purchase Invoice, Payment Entry or Journal Entry. Unlinking requires `unlink_payment_on_cancellation_of_invoice`.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` enables automatic reference removal.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [accounts_controller.py L2422–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2430) `AccountsController.on_cancel`; [accounts_settings.json L153–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L153-L159) `<module>`; [accounts_controller.py L2410–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2421) `AccountsController.on_cancel`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-312"></a>

### E-ACC-GL-312 · Order cancellation unlink gate

`state` · trigger `on_cancel` · applies to Sales Order, Purchase Order · confidence high

When order advance unlinking is enabled, canceling a sales or purchase order removes its payment references and recalculates total advances paid. Sales orders additionally invoke purchase order reference cleanup even if the advance option is off. The order unlink switch defaults on. For a Sales Order find purchase items below cancelled status referencing both the order and its item names. If any match, clear both links, write each affected sales item’s ordered quantity from remaining submitted purchase stock quantity sums or zero, and announce sorted distinct purchase orders.

**Conditions**

- The document is a sales or purchase order. Advance cleanup requires `unlink_advance_payment_on_cancelation_of_order`.

**Settings**

- Accounts Settings `unlink_advance_payment_on_cancelation_of_order` enables advance release.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`; [accounts_settings.json L160–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L160-L166) `<module>`; [accounts_controller.py L2440–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2440-L2458) `AccountsController.unlink_ref_doc_from_po`; [accounts_controller.py L2460–2478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2460-L2478) `AccountsController.update_ordered_qty_in_items`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

---

<a id="e-acc-gl-313"></a>

### E-ACC-GL-313 · Immutable transaction deletion

`validation` · trigger `on_trash` · applies to all accounting transactions · confidence high

Reject deletion of a cancelled transaction when immutable mode is enabled. Otherwise remove repost and unreconciliation references and clean serial and batch bundles before any optional linked ledger removal.

**Conditions**

- The transaction has docstatus equal to 2 and immutable mode is enabled for refusal.

**Settings**

- Accounts Settings `enable_immutable_ledger` protects cancelled transactions.

**Refused when**

- A cancelled transaction cannot be deleted under immutable accounting and the user is told which setting blocks removal.

**Evidence** [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_controller.py L604–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L620) `AccountsController.on_trash`

---

<a id="e-acc-gl-314"></a>

### E-ACC-GL-314 · Delete linked accounting history

`state` · trigger `on_trash` · applies to all accounting transactions · confidence medium

When linked ledger deletion is enabled, request deletion of cancelled exchange journals. Delete ordinary payment rows sourced from the transaction. For opposing references, the deletion predicate compares the conjunction of both identity matches and the delinking field to one. Remove GL and stock entries sourced from it. Remove advance entries sourced from it and, for advance document types, entries targeting it too. Without this switch the linked cleanup block is skipped. The switch defaults off. Only system-generated Exchange Gain Or Loss journals with both a cancelled matching reference child and cancelled parent qualify under [E-ACC-GL-207](/kb/rules/e-acc-gl-2/#e-acc-gl-207).

**Conditions**

- The transaction passed deletion checks and `delete_linked_ledger_entries` is enabled. Opposing payment deletion requires delinked equal to 1. Opposing advance deletion requires an advance target.

**Steps**

1. Request deletion of linked cancelled exchange journals.
2. Delete matching payment rows before GL and stock rows.
3. Remove source advance entries and eligible target advances.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` enables linked record deletion.

**Porting notes**

- The opposing payment predicate combines a bitwise conjunction and equality without explicit grouping of the final comparison. Verify the resulting predicate in the target query builder.

**Open questions**

- How does the query builder resolve the comparison attached to the combined opposing-voucher and delinking criterion?

**Evidence** [utils.py L897–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L907) `delete_exchange_gain_loss_journal`; [accounts_controller.py L617–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L617-L641) `AccountsController.on_trash`; [accounts_controller.py L595–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L602) `AccountsController._remove_advance_payment_ledger_entries`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [accounts_settings.json L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L269-L274) `<module>`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

---

<a id="e-acc-gl-315"></a>

### E-ACC-GL-315 · Subscription propagation on payment

`automation` · trigger `called-by:PaymentEntry.trigger_invoice_update_for_subscriptions` · applies to Payment Entry, Subscription · confidence high

After payment submission or cancellation status work, gather distinct referenced invoice names separately for sales and purchases. Fetch only invoices carrying a subscription. Each invoice with a link refreshes the subscription status and saves without permission checks. Log each invoice failure and continue to the next.

**Conditions**

- Only referenced sales or purchase invoices with a subscription are processed. Missing references skip that type.

**Porting notes**

- The payment-to-invoice call sequence is recorded in [E-ACC-GL-315](/kb/rules/e-acc-gl-3/#e-acc-gl-315) and the subscription decision order in [E-ACC-GL-326](/kb/rules/e-acc-gl-3/#e-acc-gl-326).

**Evidence** [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [payment_entry.py L270–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L270-L276) `PaymentEntry.on_submit`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`; [payment_entry.py L606–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L606-L620) `PaymentEntry.trigger_invoice_update_for_subscriptions`; [sales_invoice.py L962–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L962-L964) `SalesInvoice.refresh_subscription_status`; [purchase_invoice.py L1044–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1044-L1046) `PurchaseInvoice.refresh_subscription_status`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-316"></a>

### E-ACC-GL-316 · Normalize tree input

`defaulting` · trigger `called-by:make_tree_args` · applies to Account, Cost Center · confidence high

Discard the command attribute. Convert the literal lowercase true and false strings on the root flag to booleans. Derive the type-specific parent field from the normalized document type and prefer the generic parent to that field. Assign the result to the type-specific field unless the parent equals the document type itself. The callers overwrite any supplied document type with Account or Cost Center before normalization. The helper indexes `is_root` directly, so omission fails. After normalization a Cost Center parent equal to the company receives a spaced hyphen and the company abbreviation.

**Conditions**

- Only the two recognized strings change `is_root`. The type name acts as the root sentinel.
- The root key must exist. Company suffixing requires Cost Center and exact parent equality with company.

**Refused when**

- An absent root key stops processing with a missing-key error.

**Evidence** [utils.py L449–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L449-L455) `add_ac`; [utils.py L478–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L478-L484) `add_cc`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`; [utils.py L484–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L484-L487) `add_cc`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-317"></a>

### E-ACC-GL-317 · Address metadata projection

`defaulting` · trigger `called-by:set_address_details` · applies to all transactions · confidence high

For the triggering transaction link, find target fields with configured fetch mappings. Use the portion after the first dot in each `fetch_from` as its source field. Initialize every mapped target to null. A truthy linked value triggers one lookup for distinct source fields on the type indicated by the link. Populate mapped targets when found, otherwise retain nulls.

**Conditions**

- There must be mapped fields and a populated link to query. No mappings produce an empty update.

**Evidence** [party.py L259–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L259-L263) `set_address_details`; [party.py L289–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L289-L292) `set_address_details`; [party.py L300–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L300-L334) `set_address_details`; [__init__.py L95–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L95-L137) `get_fetch_values`

---

<a id="e-acc-gl-318"></a>

### E-ACC-GL-318 · Select separate advance lines

`integration` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Set payment transaction currency and rate, then build entries only under separate advance accounting. A supplied child restricts selection by child name. Only Sales Invoice, Purchase Invoice, Journal Entry and Payment Entry targets qualify. Use the reference's reconciliation effect date or compute it under [E-ACC-GL-204](/kb/rules/e-acc-gl-2/#e-acc-gl-204) and persist it. Pass the batch to ordinary posting or partial reversal on cancellation. Begin with company currency and unit rate. A foreign source currency selects its source rate first, otherwise a foreign destination selects its target rate.

**Conditions**

- Separate accounting is enabled, the reference has a supported type and any specified child matches. Date persistence requires a missing `reconcile_effect_on`.

**Edge cases**

- An empty cancellation batch still reaches the reversal helper.

**Evidence** [utils.py L559–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L559-L561) `reconcile_against_document`; [utils.py L1242–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1242-L1247) `remove_ref_doc_link_from_pe`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1722–1740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1740) `PaymentEntry.add_advance_gl_for_reference`; [payment_entry.py L1494–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1494-L1504) `PaymentEntry.set_transaction_currency_and_rate`

---

<a id="e-acc-gl-319"></a>

### E-ACC-GL-319 · Separate advance conversion

`calculation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Multiply reference allocation by the payment source rate for Receive, target rate for Pay or one otherwise. Round at base paid amount precision. For a nonadvance reference default only a null reference rate to one and calculate exchange gain or loss from separately rounded conversions. Use the allocation in transaction currency when party account and transaction currencies match, otherwise divide the base by the transaction rate. The advance registry combines receivable and payable hooks, including Sales Order and Purchase Order.

**Conditions**

- A selected reference is being posted. Only nonadvance targets set `exchange_gain_loss`. Transaction conversion is needed for different currencies.

**Formula**

Base = round(allocation × payment rate, `base_paid_amount` precision). Difference = base − round(allocation × reference rate, same precision). Transaction amount = allocation or base / `transaction_exchange_rate`.

**Evidence** [utils.py L559–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L559-L561) `reconcile_against_document`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1742–1751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1742-L1751) `PaymentEntry.add_advance_gl_for_reference`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-acc-gl-320"></a>

### E-ACC-GL-320 · Separate advance account directions

`posting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Credit the reference account for a sale and debit it for a purchase. For a journal credit that account only for Customer and Receive together, otherwise debit it. For another payment use the party account, credit only for a Receivable reference marked Pay, otherwise debit. Post the opposite side on the party account against the payment itself. Both rows carry the same party, detail, cost center, effective date and advance reference. Use the child’s `reconcile_effect_on`, computing and persisting it if absent. Fall back to payment date for Advance Payment Date or an unknown option, today for Reconciliation Date and the later of target and payment posting dates for Oldest Of Invoice Or Advance. Round allocation times source rate for Receive, target rate for Pay or one otherwise at base paid precision. Outside the advance registry set a null child exchange rate to one and write the difference from the separately rounded allocation at that rate. Use allocation as the account amount and also the transaction amount for matching party and transaction currencies, otherwise divide base by the transaction rate without further rounding here. Clear the prior base and account sides on the second line while retaining its transaction side. Unlink requests partial reversal for the removed child. The company field defaults to Oldest Of Invoice Or Advance. A missing target date is compared as today but can remain missing if it is not replaced.

**Conditions**

- A qualifying separately booked advance is being applied. The target type, party and payment directions determine the first side.
- The payment uses separate advances and the selected child references a sales or purchase invoice, journal or payment. Only a missing effective date is persisted. Exchange differences apply outside the advance registry.

**Settings**

- Company `reconciliation_takes_effect_on` chooses the effective date.

**Edge cases**

- The reused arguments zero the original base and account sides but do not explicitly zero its transaction currency side before adding the opposite one.

**Formula**

Base = round(allocation × payment rate, `base_paid_amount` precision). Difference = base − round(allocation × reference rate, same precision). Transaction amount = allocation or base / `transaction_exchange_rate`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | party account for a first credit or the selected reference side otherwise | party account for a first debit or the selected reference side otherwise | base and account allocation with transaction conversion per E-ACC-GL-319 | Partial reversal for the removed child. |

**Evidence** [utils.py L559–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L559-L561) `reconcile_against_document`; [utils.py L1242–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1242-L1247) `remove_ref_doc_link_from_pe`; [payment_entry.py L1702–1720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1702-L1720) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1722–1791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1791) `PaymentEntry.add_advance_gl_for_reference`; [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [company.json L971–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L971-L977) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-321"></a>

### E-ACC-GL-321 · Invoice overdue threshold

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice · confidence high

Use grand total when rounded totals are disabled, otherwise rounded total, taking the base equivalent when party and invoice currencies differ. Round at the selected field precision. Nonpositive rounded outstanding never qualifies as overdue. For POS or missing schedules compare invoice due date strictly before today. Otherwise sum term amounts strictly past due using base amounts when currencies differ. Compare that rounded sum against the rounded paid portion. A missing due date resolves to today and is not past due.

**Conditions**

- Outstanding rounded at invoice precision is positive. Schedule-based testing requires non-POS and populated terms.

**Formula**

Overdue when round(total − outstanding, outstanding precision) &lt; round(sum of past-due term amounts, outstanding precision) for scheduled invoices.

**Evidence** [utils.py L2351–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2351-L2372) `update_voucher_outstanding`; [sales_invoice.py L2896–2901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2901) `get_total_in_party_account_currency`; [sales_invoice.py L2904–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2904-L2927) `is_overdue`; [purchase_invoice.py L31–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L31-L32) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-322"></a>

### E-ACC-GL-322 · Invoice status precedence

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice, Purchase Invoice · confidence high

New invoices return immediately, assigning Draft only for an amendment. For a submitted invoice choose the first applicable status in order. An internal party representing the billing company gives Internal Transfer, overdue gives Overdue, positive rounded outstanding below total gives Partly Paid and a remaining positive balance due today or later gives Unpaid. Then a nonreturn with a submitted linked return gets Credit Note Issued for sales or Debit Note Issued for purchases. Next use Return for a return, Paid for nonpositive outstanding, otherwise Submitted. Round outstanding at its own precision. Compare with the rounded total, or grand total when rounding is disabled, using the corresponding base field for a different party currency and the selected field’s precision. Overdue requires positive outstanding and a past invoice due date for POS or missing schedules, otherwise rounded paid value below rounded past-due terms as in [E-ACC-GL-321](/kb/rules/e-acc-gl-3/#e-acc-gl-321). Before writing, append the suffix “and Discounted” only to Unpaid, Partly Paid or Overdue on a discounted sale with a submitted linked Disbursed discounting. Persist the document status field when update is requested.

**Conditions**

- The refresh requests an update without a status override. Submitted records use the ordered tests. Other existing noncancelled records become Draft.
- Only a submitted sale with an eligible status, discount flag and Disbursed match gets the suffix. A missing due date counts as today.

**Edge cases**

- For document status 2 the branch assigns Cancelled to a local variable but writes the existing record status attribute.

**Evidence** [utils.py L2367–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2367-L2372) `update_voucher_outstanding`; [gl_entry.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L408-L415) `update_outstanding_amt`; [sales_invoice.py L2838–2870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2838-L2870) `SalesInvoice.set_status`; [sales_invoice.py L2878–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2878-L2882) `SalesInvoice.set_status`; [purchase_invoice.py L2318–2354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2318-L2354) `PurchaseInvoice.set_status`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [sales_invoice.py L2871–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2871-L2876) `SalesInvoice.set_status`; [sales_invoice.py L2896–2901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2901) `get_total_in_party_account_currency`; [sales_invoice.py L2904–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2904-L2927) `is_overdue`; [sales_invoice.py L2930–2951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2930-L2951) `get_discounting_status`; [purchase_invoice.py L31–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L31-L32) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-323"></a>

### E-ACC-GL-323 · Sales discounting status

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

For an unpaid, partly paid or overdue Sales Invoice flagged as discounted, search submitted discounting parents linked through invoice children. Among Disbursed and Settled results stop on Disbursed. Append the discount qualifier only when a Disbursed record is found. Otherwise preserve the basic status. The suffix is “and Discounted”. A Settled match alone leaves the status unchanged.

**Conditions**

- The basic status is Unpaid, Partly Paid or Overdue, `is_discounted` is truthy and a submitted linked discount is Disbursed.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [sales_invoice.py L2871–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2871-L2882) `SalesInvoice.set_status`; [sales_invoice.py L2930–2951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2930-L2951) `get_discounting_status`

---

<a id="e-acc-gl-324"></a>

### E-ACC-GL-324 · Select dunnings for refresh

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

Only a changed nonreturn Sales Invoice balance triggers review. Find parents of submitted Overdue Payment rows referencing the invoice and stop if none. Collect schedule identifiers from all submitted Overdue Payment rows of those parents and union the original parents with parents of submitted rows sharing those identifiers. There is no separate submission check on Payment Schedule. Recheck submitted Unresolved dunnings on a decrease or submitted Resolved ones on an increase. Pass each current unpaid-overdue result with manual resolution respected. Preserve an unsuperseded resolution without overdue payments, otherwise consider uncovered charges and settling successors and save changed status and successor together with notification.

**Conditions**

- The voucher is Sales Invoice, `is_return` is false and outstanding differs from the previous amount. Linked submitted rows and the direction-specific status must exist.
- Manual resolution is preserved when the dunning is Resolved, lacks a successor and has no unpaid overdue rows.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L535–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L562) `update_linked_dunnings`; [dunning.py L724–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L724-L736) `get_related_dunnings`; [utils.py L2351–2365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2351-L2365) `update_voucher_outstanding`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-325"></a>

### E-ACC-GL-325 · Recalculate dunning resolution

`state` · trigger `called-by:update_voucher_outstanding` · applies to Sales Invoice · confidence high

Preserve a resolved dunning without successor when no overdue payments remain and manual resolution is respected. Otherwise check whether unpaid base charges ignoring successors exceed zero. Seek a settled successor only for positive charges without overdue payments. Use Unresolved for overdue payments or uncovered positive charges, otherwise Resolved. Update status and successor with notification only if either changes. Where no successor search is warranted or none qualifies, the new successor is empty. See [E-ACC-GL-375](/kb/rules/e-acc-gl-4/#e-acc-gl-375) through [E-ACC-GL-377](/kb/rules/e-acc-gl-4/#e-acc-gl-377).

**Conditions**

- The invoice refresh requests respect for manual resolution. The amount test ignores successors and the lookup requires no outstanding payment.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L558–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L558-L562) `update_linked_dunnings`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [dunning.py L535–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L557) `update_linked_dunnings`

---

<a id="e-acc-gl-326"></a>

### E-ACC-GL-326 · Subscription state after ledger updates

`state` · trigger `called-by:refresh_subscription_status` · applies to Subscription · confidence high

A cancelled subscription retains its state. Otherwise first choose Trialing through the trial end inclusive, then Completed after an existing end date if no submitted invoice is unpaid. For the most recent noncancelled invoice by descending period end, an unpaid invoice past its due date gives Grace Period until the configured grace days have elapsed. Strictly after that boundary select Cancelled with today's cancellation date if configured, otherwise Unpaid and clear that date. If none applies, choose Active only with no submitted unpaid invoices, otherwise retain the existing state.

**Conditions**

- The subscription is not Cancelled for recalculation. Customer uses Sales Invoice and other parties Purchase Invoice. Unpaid means status differs from Paid. Past due requires a current unpaid invoice with a due date.

**Steps**

1. Preserve cancellation and evaluate trial or completion first.
2. Evaluate the current invoice against the due date and grace boundary.
3. Apply the active fallback only if no submitted invoice remains unpaid.

**Settings**

- Subscription Settings `grace_period` sets the extension in days and `cancel_after_grace` chooses cancellation after expiry.

**Edge cases**

- A missing trial end skips trial treatment. The latest invoice query includes drafts while the unpaid count uses submitted invoices.

**Porting notes**

- The payment-to-invoice call sequence is recorded in [E-ACC-GL-315](/kb/rules/e-acc-gl-3/#e-acc-gl-315) and the subscription decision order in [E-ACC-GL-326](/kb/rules/e-acc-gl-3/#e-acc-gl-326).

**Evidence** [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [subscription.py L253–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L274) `Subscription.set_subscription_status`; [subscription.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L280) `Subscription.is_trialling`; [subscription.py L282–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L282-L293) `Subscription.period_has_passed`; [subscription.py L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L295-L302) `Subscription.get_status_for_past_grace_period`; [subscription.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L304-L312) `Subscription.is_past_grace_period`; [subscription.py L314–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L314-L324) `Subscription.current_invoice_is_past_due`; [subscription.py L326–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L326-L328) `Subscription.invoice_document_type`; [subscription.py L707–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L707-L720) `Subscription.get_current_invoice`; [subscription.py L737–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L737-L748) `Subscription.has_outstanding_invoice`; [subscription.py L730–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L730-L735) `Subscription.is_paid`

---

<a id="e-acc-gl-327"></a>

### E-ACC-GL-327 · Start each recognition interval

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

For each enabled invoice item begin without a prior cursor. Resolve start, end and the final-period indicator together on every pass using the requested cutoff or yesterday. Follow [E-ACC-GL-097](/kb/rules/e-acc-gl-1/#e-acc-gl-097) and [E-ACC-GL-098](/kb/rules/e-acc-gl-1/#e-acc-gl-098) for history and caps. A recursive pass supplies its prior cursor when retained.

**Conditions**

- Revenue deferral must be enabled on sales items or expense deferral on purchase items.

**Evidence** [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L442–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L442-L453) `book_deferred_income_or_expense`; [deferred_revenue.py L549–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L549-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L135–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L139) `get_booking_dates`; [deferred_revenue.py L528–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L528-L535) `book_deferred_income_or_expense`

---

<a id="e-acc-gl-328"></a>

### E-ACC-GL-328 · Stop on an empty interval

`validation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

When either boundary is missing, end recognition for that invoice item before looking up its currency, calculating an amount or posting. The outer loop can still process other enabled items.

**Conditions**

- The interval lookup has returned a falsy start or end.

**Evidence** [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L442–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L442-L453) `book_deferred_income_or_expense`; [deferred_revenue.py L549–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L549-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L192–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L192-L195) `get_booking_dates`; [deferred_revenue.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L455) `book_deferred_income_or_expense`

---

<a id="e-acc-gl-329"></a>

### E-ACC-GL-329 · Choose one recognition currency

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Use the expense account even on sales when populated, otherwise use the income account. An absent account yields no currency. Cache by account and fall back from a missing account currency to its company default. Pass the same result to either calculator and both posting routes.

**Conditions**

- Both booking dates exist.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-gl-330"></a>

### E-ACC-GL-330 · Direct customer reference

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice · confidence high

Use the customer of the Sales Invoice as opposing text on both direct recognition lines. The journal route receives no opposing text argument.

**Conditions**

- Both period boundaries exist for the Sales Invoice. The text is passed only for direct posting.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`

---

<a id="e-acc-gl-331"></a>

### E-ACC-GL-331 · Recognition project for Sales Invoice

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice · confidence high

Pass the invoice project to both sides of direct and journal recognition for this Sales Invoice. There is no fallback in this selection when that project is empty.

**Conditions**

- Both period boundaries exist for the Sales Invoice.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-332"></a>

### E-ACC-GL-332 · Recognition accounts for Sales Invoice

`posting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice · confidence high

For a Sales Invoice credit the item income account and debit its deferred revenue account on either recognition route. Supply the calculated base and account amounts on the corresponding sides before any sign normalization.

**Conditions**

- Both period boundaries exist for the Sales Invoice. The account amount and base at ledger precision must be nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | deferred revenue | income | Period share in base and account currency. | Process cancellation requests reversal of matching direct entries. See E-ACC-GL-112 for journals. |

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense`; [deferred_revenue.py L633–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L668) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`; [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`

---

<a id="e-acc-gl-333"></a>

### E-ACC-GL-333 · Direct supplier reference

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Purchase Invoice · confidence high

Use the supplier of the Purchase Invoice as opposing text on both direct recognition lines. The journal route receives no opposing text argument.

**Conditions**

- Both period boundaries exist for the Purchase Invoice. The text is passed only for direct posting.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`

---

<a id="e-acc-gl-334"></a>

### E-ACC-GL-334 · Recognition project for Purchase Invoice

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Purchase Invoice · confidence high

Pass the item project to both sides of direct and journal recognition for this Purchase Invoice. There is no fallback in this selection when that project is empty.

**Conditions**

- Both period boundaries exist for the Purchase Invoice.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-335"></a>

### E-ACC-GL-335 · Recognition accounts for Purchase Invoice

`posting` · trigger `called-by:book_deferred_income_or_expense` · applies to Purchase Invoice · confidence high

For a Purchase Invoice credit the item deferred expense account and debit its expense account on either recognition route. Supply the calculated base and account amounts on the corresponding sides before any sign normalization.

**Conditions**

- Both period boundaries exist for the Purchase Invoice. The account amount and base at ledger precision must be nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expense | deferred expense | Period share in base and account currency. | Process cancellation requests reversal of matching direct entries. See E-ACC-GL-112 for journals. |

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense`; [deferred_revenue.py L633–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L668) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`; [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`

---

<a id="e-acc-gl-336"></a>

### E-ACC-GL-336 · Dispatch final recognition balances

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Pass the final marker from the period lookup to both calculators. Months uses the monthly calculator and every other basis uses daily calculation. A final period replaces normal proration with rounded residuals in either path, including when the cutoff shortened that period. Use [E-ACC-GL-099](/kb/rules/e-acc-gl-1/#e-acc-gl-099) and [E-ACC-GL-100](/kb/rules/e-acc-gl-1/#e-acc-gl-100) for prior bookings and [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) for rounding.

**Conditions**

- Both dates exist and the period is marked final.

**Formula**

Base equals base net less prior base rounded at base net precision. Reuse it in company currency, otherwise round invoice net less prior account bookings at invoice net precision.

**Evidence** [deferred_revenue.py L449–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L455) `book_deferred_income_or_expense`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense`; [deferred_revenue.py L181–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L181-L195) `get_booking_dates`; [deferred_revenue.py L238–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L238-L250) `calculate_monthly_amount`; [deferred_revenue.py L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L263-L276) `calculate_amount`; [deferred_revenue.py L541–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L541-L543) `book_deferred_income_or_expense`

---

<a id="e-acc-gl-337"></a>

### E-ACC-GL-337 · Adjust the capped monthly allocation

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

When the Months calculator receives a nonfinal period missing either full month boundary, multiply both capped shares by the elapsed fraction rounded to one decimal under [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299). Use date differences without adding a day. Do not round either product again here. A full month keeps its shares.

**Conditions**

- The basis is Months, the period is nonfinal and start is not month start or end is not month end.

**Formula**

Each adjusted share equals its capped share times round((end − start) / (last day of end month − first day of start month), 1).

**Evidence** [deferred_revenue.py L466–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L476) `book_deferred_income_or_expense`; [deferred_revenue.py L203–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L203-L237) `calculate_monthly_amount`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-338"></a>

### E-ACC-GL-338 · Carry the recognition source through posting

`integration` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Pass the working invoice item and process identifier through either posting call. Direct entries store the item name as voucher detail and the process type and name as opposing voucher. The journal stores the process on its header and the invoice type, number and item reference on each child. Only the direct call receives opposing party text.

**Conditions**

- The amount is truthy and base is nonzero at ledger precision. Journal mode selects the journal call, otherwise use direct posting.

**Evidence** [deferred_revenue.py L482–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L549–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L549-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`; [deferred_revenue.py L700–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L700-L728) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-339"></a>

### E-ACC-GL-339 · Compare the original recognition cutoff

`state` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Following a skipped zero or a successful posting, recurse only for a nonfinal interval ending strictly before the original cutoff converted to a date. A missing cutoff compares against today even though the interval helper defaults to yesterday. A failed posting ends work on this item.

**Conditions**

- The current interval has dates and posting has not failed. Continuation requires an earlier end and a false final marker.

**Evidence** [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L135–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L137) `get_booking_dates`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense`; [deferred_revenue.py L524–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L524-L535) `book_deferred_income_or_expense`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-340"></a>

### E-ACC-GL-340 · Write every normalized currency pair

`state` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

Write both sides back for each company, account and transaction currency pair even when neither sign correction nor netting applies. Numeric conversion materializes missing sides as zero. Return the original batch with its rows mutated.

**Conditions**

- Every row reaching normalization participates regardless of the merge or netting flags.

**Evidence** [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-acc-gl-341"></a>

### E-ACC-GL-341 · Match budgets to expense increases

`validation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Resolve fiscal year from the first posting date without passing company. Fetch all submitted budgets for the first company covering that date inclusively. Key each by normalized dimension field, value and account, expanding tree groups to all inclusive descendants. Later results replace duplicate keys without a specified query order. Group GL rows by each populated accounting dimension, project and cost center with account, including dimensions without a disabled filter. Keep overlapping keys only if the sum of debit less credit is positive after rounding at budget amount precision.

**Conditions**

- The original batch is nonempty, not cancelled, nonclosing and legacy budget mode is off. Only positive rounded increases with matching budget keys proceed.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [budget_controller.py L19–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L41) `BudgetValidation.__init__`; [budget_controller.py L43–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L45) `BudgetValidation.validate`; [budget_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L82-L83) `BudgetValidation.overlap`; [budget_controller.py L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L85-L91) `BudgetValidation.build_to_validate_map`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L116-L120) `BudgetValidation.get_child_nodes`; [budget_controller.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L123-L124) `BudgetValidation.budget_keys`; [budget_controller.py L126–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L126-L143) `BudgetValidation.build_budget_keys`; [budget_controller.py L149–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L149-L166) `BudgetValidation.build_item_keys`; [budget_controller.py L168–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L168-L177) `BudgetValidation.get_dimensions`; [budget_controller.py L179–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L179-L223) `BudgetValidation.get_budget_records`

---

<a id="e-acc-gl-342"></a>

### E-ACC-GL-342 · Reserve budget versions

`state` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For matched batch budgets with Stop in an applicable category, or row budgets with a selected Stop action, read unique names and commitment versions in name order, then repeat under update locks. If any snapshot version differs from the locked result, abort. Otherwise increment every locked version without updating modification timestamps. An empty selection does nothing.

**Conditions**

- At least one qualifying Stop budget exists on the relevant validation path.

**Refused when**

- A concurrent commitment change blocks the check and asks for a retry with the affected budgets identified.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [general_ledger.py L232–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L232-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget_controller.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L46) `BudgetValidation.validate`; [budget.py L529–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L531) `validate_budget_records`; [budget.py L570–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L570-L591) `claim_budgets`; [budget.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L594-L598) `has_stop_action`

---

<a id="e-acc-gl-343"></a>

### E-ACC-GL-343 · Compute budget commitments

`calculation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For each increasing key in [E-ACC-GL-341](/kb/rules/e-acc-gl-3/#e-acc-gl-341) use submitted documents of that company within the fiscal year by transaction date and exact item dimension and expense account. Take nonclosed purchase orders with amount above billed and nonstopped Purchase material requests with stock quantity above ordered quantity. Sum live GL debits less credits matching fiscal year, date range, company, dimension and account without an extra submission filter. Null totals become zero. The monthly limit sums distributions for that budget starting by the posting date, default zero.

**Conditions**

- The original batch is nonempty, not cancelled, nonclosing and legacy budget mode is off. Only keys passing [E-ACC-GL-341](/kb/rules/e-acc-gl-3/#e-acc-gl-341) participate.

**Formula**

Ordered = sum((amount − billed) × conversion rate). Requested = sum((stock quantity − ordered quantity) × rate / conversion factor). Null terms become zero except a null order conversion rate becomes one. There is no conversion factor guard.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [budget_controller.py L53–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L53-L78) `BudgetValidation.initialize_dict`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L225–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L225-L253) `BudgetValidation.get_ordered_amount`; [budget_controller.py L255–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L255-L286) `BudgetValidation.get_requested_amount`; [budget_controller.py L288–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L288-L305) `BudgetValidation.get_actual_expense`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

---

<a id="e-acc-gl-344"></a>

### E-ACC-GL-344 · Apply batch spending limits

`validation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Check commitments before loading actual and current expense, initially both zero, then check again with existing expense and the unrounded proposed debit less credit. In order, test enabled purchase order, material request and actual categories against annual then accumulated monthly limits. If cumulative checks apply, test monthly then annual using all three amounts together. Act only on excess rounded positive at budget amount precision. An exception approver role holder gets a warning regardless of action, otherwise Warn warns and Stop blocks. Other actions then do nothing.

**Conditions**

- The original batch is nonempty, not cancelled, nonclosing and legacy budget mode is off. Checks require a matched increasing key and the relevant applicability flag.

**Refused when**

- Stop without an approver exemption blocks the transaction with the account, dimension, budget and excess in company currency.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [budget_controller.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L33-L41) `BudgetValidation.__init__`; [budget_controller.py L53–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L53-L72) `BudgetValidation.initialize_dict`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L307–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L307-L308) `BudgetValidation.stop`; [budget_controller.py L310–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L310-L311) `BudgetValidation.warn`; [budget_controller.py L313–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L313-L324) `BudgetValidation.execute_action`; [budget_controller.py L326–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L326-L355) `BudgetValidation.handle_individual_doctype_action`; [budget_controller.py L357–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L357-L372) `BudgetValidation.handle_purchase_order_overlimit`; [budget_controller.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L374-L389) `BudgetValidation.handle_material_request_overlimit`; [budget_controller.py L391–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L391-L406) `BudgetValidation.handle_actual_expense_overlimit`; [budget_controller.py L408–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L408-L413) `BudgetValidation.handle_actions`; [budget_controller.py L415–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L415-L418) `BudgetValidation.handle_cumulative_overlimit`; [budget_controller.py L435–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L435-L462) `BudgetValidation.handle_cumulative_overlimit_for_monthly`; [budget_controller.py L464–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L464-L488) `BudgetValidation.handle_cumulative_overlimit_for_annual`

---

<a id="e-acc-gl-345"></a>

### E-ACC-GL-345 · Choose row budgets before allocation and after submission

`validation` · trigger `called-by:validate_expense_against_budget` · applies to GL Entry · confidence high

Skip when no budgets exist or credit exceeds debit. Resolve missing fiscal year and require at least one submitted company budget whose fiscal years overlap the posting fiscal year. Fill account from expense account or vice versa. For a coded item missing account or cost center, resolve both from company-specific item defaults, filling gaps from item group then company. Require an Expense root account. For each populated project, cost center and enabled dimension, match all submitted company budgets on account covering the posting date and matching that value or an inclusive tree ancestor.

**Conditions**

- The preallocation call requires allocated children outside reposts. The post-submit call requires a nonrepost nonclosing row that is live or a journal. Neither call depends on the legacy switch.

**Evidence** [general_ledger.py L228–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L228-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget.py L411–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L459) `validate_expense_against_budget`; [budget.py L460–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L460-L526) `validate_expense_against_budget`; [budget.py L896–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L896-L924) `get_item_details`; [budget.py L927–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L927-L937) `get_expense_cost_center`; [budget.py L940–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L940-L947) `get_fiscal_year_date_range`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

---

<a id="e-acc-gl-346"></a>

### E-ACC-GL-346 · Check actual row spending

`validation` · trigger `called-by:validate_expense_against_budget` · applies to GL Entry · confidence high

Claim Stop budgets under [E-ACC-GL-342](/kb/rules/e-acc-gl-3/#e-acc-gl-342). For each nonzero budget use ordinary annual then monthly actions for GL rows, testing only Stop and Warn. Sum submitted live company GL debit less credit on the account within budget dates for the row dimension or its inclusive subtree. A month-end cutoff also applies once set by the monthly check and remains on the working parameters. Compare with the full limit or accumulated distribution through posting date. Add the supplied expense before splitting, and no increment after submission. An exception approver gets warnings only.

**Conditions**

- A budget matches [E-ACC-GL-345](/kb/rules/e-acc-gl-3/#e-acc-gl-345) and has a nonzero amount and a Warn or Stop action.

**Refused when**

- Stop blocks an unexempted excess, reporting the existing overrun if already above budget or the projected overrun otherwise.

**Formula**

Excess = round(actual + supplied expense − limit, budget amount precision). Only a positive excess triggers action.

**Evidence** [general_ledger.py L232–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L232-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget.py L529–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L567) `validate_budget_records`; [budget.py L601–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L601-L645) `compare_expense_with_budget`; [budget.py L733–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L733-L745) `get_actions`; [budget.py L827–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L827-L874) `get_actual_expense`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

---

<a id="e-acc-gl-347"></a>

### E-ACC-GL-347 · Refresh the Indian place of supply

`defaulting` · trigger `called-by:get_regional_address_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

For Overseas sales use 96-Other Countries unless a named shipping address is in India with a GST state number, then use its state number and state. For other sales use the customer address, switching to the named shipping address and trying its GSTIN first when Shipping Address is configured. Fall back to billing GSTIN. If neither is available try the selected address state number and state together, then company GSTIN. Purchases use company GSTIN or else supplier GSTIN. For a GSTIN use its first two characters and the first matching state name after padding the lookup code to two digits. Join code and state with a hyphen. Missing or unrecognized inputs can clear the place.

**Conditions**

- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.

**Settings**

- Accounts Settings `determine_address_tax_category_from` defaults to Billing Address.

**Evidence** [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L353-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [transaction.py L885–890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L885-L890) `get_gst_details`; [__init__.py L668–735](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L668-L735) `get_place_of_supply`; [__init__.py L738–760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L738-L760) `get_overseas_place_of_supply`; [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `get_state`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`

---

<a id="e-acc-gl-348"></a>

### E-ACC-GL-348 · Choose source state for Indian tax defaults

`calculation` · trigger `called-by:get_regional_address_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

Sales use the first two company GSTIN characters. Purchases use 96 for Overseas, the supplier address GST state number for Unregistered with a supplier address, otherwise the first two characters of supplier GSTIN or failing that company GSTIN. SEZ always counts as interstate. For other categories an absent place yields false in the helper, otherwise compare its prefix with this source.

**Conditions**

- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered. Default matching requires no category winner and populated place and company GSTIN.

**Formula**

Interstate is true for SEZ or a populated place whose first two characters differ from the source state code.

**Evidence** [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L353-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [transaction.py L646–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L646-L676) `get_source_state_code`; [transaction.py L943–972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L943-L972) `get_gst_details`

---

<a id="e-acc-gl-349"></a>

### E-ACC-GL-349 · Force the account tree type

`defaulting` · trigger `api:erpnext.accounts.utils.add_ac` · applies to Account · confidence high

After removing any permission bypass and checking create access, overwrite the supplied type with Account before deriving the parent field. A different type in the request cannot direct insertion into another tree.

**Conditions**

- Account create access must succeed and the tree arguments must include the root flag.

**Refused when**

- Missing Account create permission blocks insertion.
- An absent root key fails during tree argument normalization.

**Evidence** [utils.py L444–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L444-L460) `add_ac`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`

---

<a id="e-acc-gl-350"></a>

### E-ACC-GL-350 · Rebuild payment defaults

`defaulting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Remove zero, empty and null allocation rows from memory and delete stored zero rows for existing payments. Reset party account fields and take source for Receive or destination for Pay. Internal Transfer clears party, allocation totals, unallocated and all references. Otherwise take the party name from Shareholder title or the type-specific name field, falling back to record name if the column is absent. For a party, clear employee contact or fill a missing default, complete contact details and resolve an absent account under [E-ACC-GL-139](/kb/rules/e-acc-gl-2/#e-acc-gl-139). For each populated side missing currency or type, reload both, then use source currency for Receive or destination otherwise.

**Conditions**

- Reference update has prepared the new row. Only existing payments delete stored zeros.

**Refused when**

- Outside internal transfers, missing party type blocks defaulting and requires a type.
- Outside internal transfers, missing party blocks defaulting and requires an identity.

**Evidence** [utils.py L793–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L793-L797) `update_reference_in_payment_entry`; [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`; [payment_entry.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L163-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L622–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L622-L673) `PaymentEntry.set_missing_values`

---

<a id="e-acc-gl-351"></a>

### E-ACC-GL-351 · Read ordinary reference amounts

`defaulting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Require read permission on the target. For targets other than Dunning, journals or payments, when party account currency equals company currency take the first truthy base rounded, rounded, base grand or grand total and rate one. Otherwise prefer rounded over grand and use conversion rate or the party-to-company rate at reference posting. Invoices supply stored outstanding and sales debit or purchase credit account. Other ordinary targets use total less advance paid. Sales and purchase orders additionally resolve the customer or supplier account respectively. Dunning uses its dunning amount twice at rate one. A payment supplies its direction, Party Type classification and source rate for Receive or target otherwise, falling back to one. Return due date, bill number, float totals, outstanding and rate with missing numbers zero and include account only if present. Prefer the reference’s company currency field to the company lookup. The reverse payment search indexes the first exact name match without a status filter and leaves numeric amounts at zero.

**Conditions**

- Reference refresh is enabled and a matching allocated row exists. Journal lookup follows [E-ACC-GL-352](/kb/rules/e-acc-gl-3/#e-acc-gl-352).

**Refused when**

- Missing read permission on the referenced document stops the detail lookup.

**Evidence** [utils.py L797–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L797-L811) `update_reference_in_payment_entry`; [payment_entry.py L675–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L675-L706) `PaymentEntry.set_missing_ref_details`; [payment_entry.py L3076–3092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3092) `get_reference_details`; [payment_entry.py L3102–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3102-L3170) `get_reference_details`

---

<a id="e-acc-gl-352"></a>

### E-ACC-GL-352 · Read journal reference amounts

`calculation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

For a submitted journal sum linked payment ledger account amounts for this party pair by opposing number for outstanding and by source number for total. These sums do not constrain voucher type, account or company. Use unit rate unless multicurrency. Then take journal children matching parent, party pair, currency and any supplied account with unset or advance reference type. A nonsubmitted journal instead uses a posting-date currency lookup with empty amounts. The explicit journal rate override in [E-ACC-GL-203](/kb/rules/e-acc-gl-2/#e-acc-gl-203) follows lookup. An empty amount converts to zero. Multicurrency lookup checks journal read permission again and does not restrict child submission status. The eligible advance types are identified in [E-ACC-GL-267](/kb/rules/e-acc-gl-3/#e-acc-gl-267).

**Conditions**

- A matching allocated Journal Entry is refreshed with read access.

**Refused when**

- Missing read permission on the referenced document stops the detail lookup.
- If journal read access fails on the multicurrency lookup the rate calculation is denied.

**Formula**

Multicurrency rate = sum of base debit less credit divided by sum of account debit less credit, or one for a zero denominator.

**Evidence** [utils.py L797–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L797-L811) `update_reference_in_payment_entry`; [payment_entry.py L3018–3040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3018-L3040) `get_journal_entry_exchange_rate`; [payment_entry.py L3043–3072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3072) `get_outstanding_on_journal_entry`; [payment_entry.py L3076–3101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3101) `get_reference_details`; [payment_entry.py L3153–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3153-L3170) `get_reference_details`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

---

<a id="e-acc-gl-353"></a>

### E-ACC-GL-353 · Recalculate payment allocation totals

`calculation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

When account currencies agree outside Internal Transfer, set received equal to paid. Reset both base amounts and difference to zero and convert populated amounts independently. Except on internal transfers, sum truthy allocations and their individually converted bases under [E-ACC-GL-319](/kb/rules/e-acc-gl-3/#e-acc-gl-319). Store the absolute value of each sum rounded at its own total field precision.

**Conditions**

- Reconciliation or unlink recalculates the payment. Internal transfers skip allocation totals.

**Formula**

Base paid = round(paid × source rate, base paid precision). Base received = round(received × target rate, base received precision).

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1194–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1194-L1200) `PaymentEntry.set_received_amount`; [payment_entry.py L1224–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1224-L1235) `PaymentEntry.set_amounts_in_company_currency`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1278–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1278-L1293) `PaymentEntry.set_total_allocated_amount`

---

<a id="e-acc-gl-354"></a>

### E-ACC-GL-354 · Recalculate available payment

`calculation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Without a party or for Internal Transfer the available base is zero. Otherwise use base paid plus nonexchange deductions for receipts or base received less those deductions otherwise. Subtract base allocated total and included taxes. Count included base taxes positively for Add and negatively otherwise. Floor available base at zero before conversion and round the result to unallocated precision for the party account currency.

**Conditions**

- Reconciliation or unlink recalculates the payment. Only taxes included in paid amount participate.

**Formula**

Unallocated = round(max(available base, 0) / (source rate for Receive or target rate otherwise), unallocated precision).

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [payment_entry.py L1303–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1303-L1313) `PaymentEntry.get_base_unallocated_amount`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

---

<a id="e-acc-gl-355"></a>

### E-ACC-GL-355 · Rebuild the exchange deduction

`state` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Keep only the first exchange deduction, removing it too if base paid less base received rounds to zero at deduction amount precision. Otherwise write that rounded difference, creating a flagged deduction from company exchange account and cost center when absent. A missing default warns and exits this step on a nonsubmitted payment.

**Conditions**

- Recalculation has set the base amounts. Creation needs a nonzero difference and no existing exchange row.

**Refused when**

- On submitted payments missing either required company default blocks creation and identifies the missing field.

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1330–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1376) `PaymentEntry.set_exchange_gain_loss`

---

<a id="e-acc-gl-356"></a>

### E-ACC-GL-356 · Recompute payment difference

`calculation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Use base allocations plus unallocated times payment rate as the party amount. Start from party amount less base received plus included taxes for Receive, base paid less party amount less included taxes for Pay, or base paid less base received less included taxes otherwise. Deduct all deductions, add the rounding adjustment and round at difference precision.

**Conditions**

- Reconciliation or unlink recalculates the payment. Suppress a negative base remainder when total allocations exceed the rounded payment balance.

**Formula**

Remainder = available base from [E-ACC-GL-354](/kb/rules/e-acc-gl-3/#e-acc-gl-354) − unallocated × payment rate. Compare allocated with (base allocated + available base) / payment rate rounded at unallocated precision. Unless suppressed, round remainder at difference precision after negating for Pay only.

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1315–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1315-L1328) `PaymentEntry.get_unallocated_amount_rounding`; [payment_entry.py L1378–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1378-L1400) `PaymentEntry.set_difference_amount`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

---

<a id="e-acc-gl-357"></a>

### E-ACC-GL-357 · Prevent duplicate payment exchange journals

`posting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Only submitted payments process exchange differences. For any candidate, find submitted journal children referencing this payment and collect reference type, name and detail from all children of their submitted Exchange Gain or Loss parents. Skip a zero difference or an already present target pair and stringified row index. For separate advances use the child account, otherwise source for Receive or destination for Pay. Positive difference selects debit and negative credit, inverted for purchase invoices and for journal or payment references on a Payable account. Use company exchange account unless a supplied override matches this index. Pass the supplied difference date, index on both references, payment cost center, dimensions and project to creation and announce the journal. Only run the duplicate lookup when some child difference compares unequal to zero. A missing difference date in the reconciliation arguments reaches the journal builder, which defaults it to today.

**Conditions**

- The payment is submitted and the child has an unbooked truthy difference.

**Porting notes**

- The payment duplicate query uses a lowercase “or” in the journal subtype while the creator uses an uppercase “Or”. Matching may depend on database collation.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for a positive difference before inversion, exchange account otherwise. | Exchange account for a positive difference before inversion, party otherwise. | Absolute exchange difference in company currency under E-ACC-GL-284. | Generated journal cleanup follows E-ACC-GL-206. |

**Evidence** [utils.py L813–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L813-L822) `update_reference_in_payment_entry`; [accounts_controller.py L2163–2169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2169) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2314) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`; [utils.py L2744–2749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2744-L2749) `create_gain_loss_journal`

---

<a id="e-acc-gl-358"></a>

### E-ACC-GL-358 · Restore Payment Request status

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Load the distinct named requests without a status restriction. Use their grand total unless request and party currencies differ, party currency equals company currency, a complete reference resolves and its rounded or grand total is truthy. Then convert the request grand total proportionally using base rounded or base grand total, rounding at request outstanding precision. With a positive requested total and restored outstanding at least that total after rounding both at reference allocation precision, set Initiated for Outward and Requested otherwise. In remaining cases set Paid for nonpositive outstanding or Partially Paid for a positive balance.

**Conditions**

- Only nontransferred rows naming a payment request participate in unlink restoration.

**Formula**

Converted request = round(request grand total / reference total × reference base total, request outstanding precision).

**Evidence** [utils.py L1221–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1221-L1224) `remove_ref_doc_link_from_pe`; [payment_request.py L1202–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1202-L1233) `get_requested_amount_in_party_account_currency`; [payment_request.py L1236–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1266) `update_payment_requests_as_per_pe_references`; [payment_request.py L1276–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1276-L1286) `update_payment_requests_as_per_pe_references`; [payment_request.py L1289–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1289-L1308) `get_payment_requests_with_total_requested`; [payment_request.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1311-L1315) `get_payment_request_status`

---

<a id="e-acc-gl-359"></a>

### E-ACC-GL-359 · Stock account lookup visibility

`permission` · trigger `called-by:get_stock_accounts` · applies to Stock Ledger Entry, GL Entry · confidence high

Obtain the company Stock leaves without applying user list permissions. The Journal Entry Account search by parent and the alternative GL Entry search by voucher pair use the same unrestricted access. None of these lookups has a row cap.

**Conditions**

- Only when explicit rows are falsy and both voucher identifiers exist does the second lookup run. The voucher type selects the journal or GL route.

**Evidence** [utils.py L2008–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2008-L2042) `get_stock_accounts`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-gl-360"></a>

### E-ACC-GL-360 · Visibility of the GL repost baseline

`permission` · trigger `called-by:repost_gle_for_stock_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

For nonempty stock vouchers the baseline lookup bypasses list permissions and requests every live GL match for the selected numbers from the cutoff inclusive. It can include entries the current user cannot list.

**Conditions**

- An empty batch avoids the lookup entirely.

**Evidence** [utils.py L1954–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1954-L1979) `get_voucherwise_gl_entries`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---
