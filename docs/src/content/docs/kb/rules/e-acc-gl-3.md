---
title: "E-ACC-GL: rules 244 to 365"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-244"></a>

### E-ACC-GL-244 · Preview the children of a chart node

`report` · trigger `api:erpnext.accounts.utils.get_coa` · applies to Account · confidence high

The chart preview uses the supplied chart or the remembered request choice when that input is empty. It stores the choice in the request for later expansion. The translated all-accounts root label selects a null parent. After building the full tree, the endpoint returns only rows whose `parent_account` matches that parent exactly, preserving traversal order. Neither the requested document type nor `is_root` affects the selection.

**Conditions**

- A falsy chart reuses the request flag. The preview supplies neither an existing company nor an explicit chart data object.
- Only a nonempty definition produces a tree. A row qualifies only for its exact parent value.

**Steps**

1. Load Standard or Standard with Numbers directly. Otherwise read JSON files in directory order, taking the tree from the first nonempty file whose chart name matches. Search verified files first and unverified files only when enabled.
2. Traverse each definition in its stored order, starting with a null parent. Skip the metadata keys `account_name`, `account_number`, `account_type`, `account_category`, `root_type`, `is_group`, `tax_rate` and `account_currency`.
3. For each remaining key, build the display value from that key, prefixing a truthy account number as trimmed text followed by a spaced hyphen. Mark the node expandable if its group flag is truthy or any child key lies outside the metadata set.
4. Append the parent, display value and expandable flag before descending into children with the display value as their parent. Then filter the complete list by parent.

**Settings**

- The request flag `allow_unverified_charts` enables the second directory.

**Refused when**

- A missing or empty definition leaves no iterable tree and the preview fails while filtering it.

**Edge cases**

- A valid tree with no matching parent yields an empty list. A false group flag does not override the presence of child keys.

**Porting notes**

- A falsy chart definition returns null to an unguarded iteration.

**Evidence** [utils.py L1769–1785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1769-L1785) `get_coa`; [chart_of_accounts.py L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L90-L98) `identify_is_group`; [chart_of_accounts.py L109–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L109-L134) `get_chart`; [chart_of_accounts.py L251–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L251-L282) `build_tree_from_json`; [chart_of_accounts.py L285–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L285-L295) `get_chart_metadata_fields`

---

<a id="e-acc-gl-245"></a>

### E-ACC-GL-245 · Future stock voucher selection

`report` · trigger `called-by:update_gl_entries_after in the stock repair patch and repost_item_valuation._get_directly_dependent_vouchers` · applies to Stock Ledger Entry, GL Entry · confidence high

Combine posting date and time, then lock and select distinct type and number pairs for live stock ledger rows at or after that instant. Apply any item, warehouse, company and inclusive upper datetime restrictions. Order by posting timestamp then creation. The update wrapper forwards the resulting pairs, start date, company and warehouse mapping for reposting. Parse date and time strings first. For a duration use the time component after adding it to the minimum datetime. Empty scope lists impose no restriction. Item and warehouse membership are independent, allowing combinations beyond the original pairs. The repair patch supplies only company and the Repost Item Valuation table creation date and time, after processing live stock entries created later and only for affected perpetual-inventory companies.

**Conditions**

- Rows are uncancelled and meet the inclusive bounds and any supplied scope filters.

**Edge cases**

- Time strings are parsed as ISO times first. A general parser follows, with a duration fallback for certain day or hour errors. Other parse failures propagate.

**Porting notes**

- Selection requests database row locks.

**Evidence** [utils.py L1788–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1788-L1797) `update_gl_entries_after`; [utils.py L1919–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1919-L1951) `get_future_stock_vouchers`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`; [item_reposting_for_incorrect_sl_and_gl.py L26–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v13_0/item_reposting_for_incorrect_sl_and_gl.py#L26-L86) `execute`; [item_reposting_for_incorrect_sl_and_gl.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v13_0/item_reposting_for_incorrect_sl_and_gl.py#L89-L94) `get_creation_time`; [data.py L642–665](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L642-L665) `get_time`

**Tests cited** `TestUtils.test_get_voucher_wise_gl_entry`

---

<a id="e-acc-gl-246"></a>

### E-ACC-GL-246 · Repost order

`report` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

Look up live stock rows by voucher numbers with an optional company constraint. Group by actual type and number and order by posting timestamp then creation. Append missing input pairs as a set difference. This can include additional types sharing a requested number. The query selects posting date, time and creation with the pair, with no date cutoff. Repeated input pairs collapse. A company filter restricts only the ledger lookup, so unmatched input pairs still reach the end of the result.

**Conditions**

- The stock number is requested, the row is live and any company matches. Only unknown pairs are appended.

**Porting notes**

- Set iteration and unaggregated grouped timestamps leave some order unspecified.

**Evidence** [utils.py L1891–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1891-L1916) `sort_stock_vouchers_by_posting_date`

**Tests cited** `TestUtils.test_stock_voucher_sorting`

---

<a id="e-acc-gl-247"></a>

### E-ACC-GL-247 · Persisted repost list

`data-model` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

Reuse a nonempty saved voucher list immediately. Otherwise sort the input and save the sorted list only when a repost document exists and the list exceeds 100 vouchers. Return the sorted list even for smaller batches. Without a document or file pointer there is nothing to restore. Otherwise match one File by URL and repost field, decode its gzip JSON and restore voucher pairs from `gl_reposting_vouchers`, treating an absent list as empty. A restored list replaces the input without an intersection or re-sort. The read matches URL and attachment field alone. It converts text content to bytes before decompressing and decoding UTF-8. A missing or falsy list falls back to sorting, whereas an unresolved file blocks that fallback.

**Conditions**

- Saving requires no restored list, a repost document and more than `GL_REPOSTING_CHUNK` vouchers.
- A stored file reference requires readable checkpoint data.

**Refused when**

- An unmatched file reference stops resumption and requests a fresh repost.
- If decompression or JSON decoding fails, resumption stops and the user must regenerate the checkpoint.

**Edge cases**

- File content retrieval occurs before the decoding exception handler. A failure reading content can propagate directly.

**Evidence** [utils.py L1855–1865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1855-L1865) `get_stock_vouchers_to_repost_gl`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [stock_ledger.py L812–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L812-L817) `get_saved_gl_reposting_vouchers`; [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`

**Tests cited** `TestRepostItemValuation.test_missing_or_corrupt_reposting_data_file_fails_loudly`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-248"></a>

### E-ACC-GL-248 · Resume stock repost

`automation` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

Empty input exits. Resolve a missing warehouse map, load the ordered voucher list and skip the stored integer progress count when present. Process chunks of 100 at GL debit precision or two places if falsy. Advance the stored index by the whole chunk size even for skipped vouchers. Commit each chunk outside tests. The initial warehouse map is resolved when missing but is not passed into voucher regeneration. The index is a slice offset. Invalid numeric text converts to zero, negative offsets start relative to the end and an offset at or beyond the list length leaves no work. Read one baseline per slice, including a shorter final slice. With no repost document the commit still runs outside tests.

**Conditions**

- A nonempty voucher list is required. Restoring and saving progress require a repost document. Commits exclude tests.
- The initial input must be truthy even when a saved list exists. Only a truthy index is used for slicing.

**Steps**

1. Reconstruct the ordered list and apply the saved index.
2. Process each chunk in order.
3. Persist the processed count before the non-test commit.

**Porting notes**

- Expected entries later use the voucher's own inventory map. A later failure does not roll back earlier chunks.

**Evidence** [utils.py L1800–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1800-L1828) `repost_gle_for_stock_vouchers`; [utils.py L1844–1852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1844-L1852) `repost_gle_for_stock_vouchers`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [utils.py L1823–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1823-L1842) `repost_gle_for_stock_vouchers`; [__init__.py L1036–1048](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L1036-L1048) `create_batch`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestRepostItemValuation.test_gl_repost_progress`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`

---

<a id="e-acc-gl-249"></a>

### E-ACC-GL-249 · Existing stock postings

`report` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

For nonempty voucher input fetch all uncancelled GL rows from the inclusive posting date with matching numbers. Retain name, account, credit, debit, center, project and both source identifiers. Group by type and number. Empty input returns an empty mapping. The lookup has no company, input type or result count restriction. Group each match under its actual voucher type. The read bypasses user list permissions under [E-ACC-GL-360](/kb/rules/e-acc-gl-3/#e-acc-gl-360). It preserves every returned row within each actual pair and imposes no explicit ordering.

**Conditions**

- The number matches and the entry is live on or after the supplied date.

**Evidence** [utils.py L1954–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1954-L1979) `get_voucherwise_gl_entries`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

**Tests cited** `TestUtils.test_get_voucher_wise_gl_entry`

---

<a id="e-acc-gl-250"></a>

### E-ACC-GL-250 · Repost comparison

`validation` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

Unequal counts fail immediately. Every expected account must occur somewhere among the existing rows. Fail if any same-account pair with matching centers or either center blank has different rounded company debit or credit at the supplied precision. Different populated centers bypass amount comparison. No project or currency comparison occurs. Each compared side uses the numeric conversion and rounding rules in [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) through [E-ACC-GL-302](/kb/rules/e-acc-gl-3/#e-acc-gl-302). The repost caller only compares two nonempty lists. Two empty inputs would compare equal in a direct call. Any incompatible amount remains a failure even if another row could supply an exact match.

**Conditions**

- Counts must agree, each account must exist and every center-compatible pair must agree after rounding.

**Edge cases**

- A same-account row with a different populated center still satisfies existence. Matching is not one-to-one.

**Evidence** [utils.py L1982–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1982-L2005) `compare_existing_and_expected_gle`; [utils.py L1833–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1833-L1842) `repost_gle_for_stock_vouchers`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-acc-gl-251"></a>

### E-ACC-GL-251 · Replace stock accounting

`posting` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence medium

Skip vouchers outside submitted status. Obtain the voucher inventory map, regenerate expected entries and normalize signs. If expected rows exist and current rows are absent or differ, delete all GL and ordinary payment rows for this type and number, then repost in repost mode. Matching rows remain. Empty expected output deletes both sets without replacement. Advance payment deletion is a separate helper outside this combined delete. Regeneration uses the submitted document’s own posting logic for returns and amendments too. Comparison uses the live rows in the date window, but replacement deletes by source identity alone, including older, cancelled and delinked rows. It passes the normalized list and `from_repost` to the voucher’s posting method.

**Conditions**

- The voucher has docstatus equal to 1. Replacement requires a nonempty changed expectation. Empty expectation requires deletion only.
- Repost Item Valuation reaches this routine only for a company with perpetual inventory ([E-ACC-GL-471](/kb/rules/e-acc-gl-4/#e-acc-gl-471)). Vouchers already counted by saved progress are skipped ([E-ACC-GL-248](/kb/rules/e-acc-gl-3/#e-acc-gl-248)).

**Open questions**

- Which voucher-specific or installed regional extensions change the regenerated posting amounts at a given site? The comparison runs on the resulting entries.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expected voucher debit roles | expected voucher credit roles | rebuilt normalized voucher amounts | Physical replacement removes prior rows including cancelled rows. |
| payment | eligible rebuilt debits | eligible rebuilt credits | derived from regenerated GL | Existing ordinary rows are deleted before replacement. |

**Evidence** [utils.py L1823–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1823-L1842) `repost_gle_for_stock_vouchers`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1878–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1878-L1880) `_delete_gl_entries`; [utils.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1883-L1888) `_delete_accounting_ledger_entries`; [utils.py L1963–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1963-L1979) `get_voucherwise_gl_entries`; [repost_item_valuation.py L788–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L788-L790) `repost_gl_entries`

**Tests cited** `TestRepostItemValuation.test_gl_repost_leaves_a_cancelled_voucher_alone`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`

---

<a id="e-acc-gl-252"></a>

### E-ACC-GL-252 · Stock account scope

`report` · trigger `validate via JournalEntry.validate_stock_accounts and report:Stock and Account Value Comparison via get_gl_data` · applies to Stock Ledger Entry, GL Entry · confidence high

Start with company leaf accounts classified Stock. A nonempty supplied row list restricts by its account names. Otherwise a complete voucher pair restricts by journal account children for Journal Entry or GL rows for other types. Return deduplicated names without a status filter on source rows. Set conversion leaves output order unspecified. The initial query does not exclude disabled accounts. An incomplete voucher identity and an empty explicit list leave all Stock leaves eligible. All reads follow [E-ACC-GL-359](/kb/rules/e-acc-gl-3/#e-acc-gl-359).

**Conditions**

- Explicit rows take precedence over a complete voucher identity. Without either, retain all eligible accounts.

**Evidence** [utils.py L2008–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2008-L2042) `get_stock_accounts`

**Tests cited** `TestJournalEntry.test_jv_against_stock_account`

---

<a id="e-acc-gl-253"></a>

### E-ACC-GL-253 · Stock and GL comparison

`calculation` · trigger `validate via JournalEntry.validate_stock_accounts, client via JournalEntry.get_balance_for_periodic_accounting and report:Incorrect Stock Value Report via get_unsync_date` · applies to Stock Ledger Entry, GL Entry · confidence high

Default date to today and fetch company-currency account balance with account permission bypass and no company argument to that lookup. Only if the company has more than one leaf Stock account select nongroup warehouses mapped to this account. Sum uncancelled stock value differences through the date, defaulting an empty sum to zero. Only a truthy company or nonempty warehouse list adds its respective restriction. Omitting both allows values across companies. The stock helper can expand groups or filter an item, but this call passes only leaves and no item. Round each total at journal account debit-in-account-currency precision and return both with the warehouse list. The ledger query itself sums database-rounded company debits less separately rounded credits at currency precision before the final conversion under [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299). The account count always compares company, even though the stock sum omits a falsy company filter. The GL query includes only blank and null finance books here and can inherit an account, party or cost center from the request under [E-ACC-GL-182](/kb/rules/e-acc-gl-2/#e-acc-gl-182) through [E-ACC-GL-186](/kb/rules/e-acc-gl-2/#e-acc-gl-186). Return the account total first, stock total second and warehouse list last.

**Conditions**

- Warehouse selection requires more than one stock leaf. An empty list leaves stock unrestricted by warehouse.
- Only a supplied company limits the stock sum by company. The GL lookup disables the account check and leaves row permissions off.

**Edge cases**

- An account with no mapped leaves in a company with multiple Stock accounts is compared with the whole company stock sum.

**Formula**

Stock value = rounded sum of `stock_value_difference`, default zero. Ledger value = rounded company balance.

**Evidence** [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`; [utils.py L200–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L214) `get_balance_on`; [utils.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L270) `get_balance_on`; [utils.py L325–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L325-L343) `get_balance_on`; [utils.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L215-L234) `get_balance_on`; [utils.py L309–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L309-L324) `get_balance_on`

**Tests cited** `TestJournalEntry.test_jv_against_stock_account`, `TestStockReconciliation.test_reco_for_fifo`, `TestStockReconciliation.test_reco_for_moving_average`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-254"></a>

### E-ACC-GL-254 · Stock adjustment proposal

`posting` · trigger `called-by:direct invocation of get_journal_entry` · applies to Stock Ledger Entry, GL Entry · confidence high

Return two account currency journal lines without saving. For a negative amount credit the warehouse account and debit the adjustment account. Otherwise debit the warehouse and credit the adjustment account, including for zero. Both lines use absolute magnitude. The warehouse row precedes the adjustment row in `accounts`. Each supplies only the account and selected side with no rate, conversion, rounding or opposite field. A missing amount has no default.

**Conditions**

- The sign selects both sides. Zero follows the nonnegative path.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | warehouse for nonnegative amount or adjustment for negative | adjustment for nonnegative amount or warehouse for negative | absolute amount in account currency | This helper only prepares lines. |

**Evidence** [utils.py L2082–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2082-L2093) `get_journal_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-255"></a>

### E-ACC-GL-255 · Report icon cleanup

`state` · trigger `called-by:delete_old_sales_reports.execute and delete_old_purchase_reports.execute` · applies to Desktop Icon · confidence medium

Find Desktop Icon rows pointing to the supplied report. Invoke document deletion for each returned result, doing nothing if there are no matches. The sales and purchase cleanup patches call this only for existing reports after earlier icon and automatic email cleanup, before forced report deletion. The second icon lookup fetches all name-only rows without list permissions. It passes each mapping as the name argument, without forcing deletion or bypassing permissions.

**Conditions**

- At least one matching icon exists.
- Each migration first tests report existence. Only surviving icon rows reach this deletion attempt.

**Porting notes**

- The delete call receives each result object rather than extracting its name.

**Open questions**

- Does a surviving icon get removed in practice when the delete call receives a mapping instead of the icon name? See the parser and mapping caveat in the chunk notes.

**Evidence** [utils.py L2096–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2096-L2101) `check_and_delete_linked_reports`; [delete_old_sales_reports.py L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v13_0/delete_old_sales_reports.py#L10-L19) `execute`; [delete_old_purchase_reports.py L10–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v13_0/delete_old_purchase_reports.py#L10-L24) `execute`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [qb_query.py L229–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L229-L234) `DatabaseQuery.execute`; [__init__.py L758–792](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L758-L792) `delete_doc`

---

<a id="e-acc-gl-256"></a>

### E-ACC-GL-256 · Daily revaluation queue

`automation` · trigger `scheduler:daily_maintenance` · applies to Exchange Rate Revaluation · confidence high

During daily maintenance enqueue one long-queue revaluation task for each company with automatic revaluation enabled and frequency Daily. Pass company name and journal submission preference. Empty selections enqueue nothing. Automatic revaluation and automatic journal submission both default off. The company lookup bypasses list permissions, requests all matches without explicit ordering and supplies the submission flag as a snapshot. There is no existing-revaluation or duplicate-job check here.

**Conditions**

- Company `auto_exchange_rate_revaluation` equals 1 and `auto_err_frequency` is Daily.

**Settings**

- Company `auto_exchange_rate_revaluation` and `auto_err_frequency` select the run.

**Evidence** [utils.py L2122–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2122-L2139) `_auto_create_exchange_rate_revaluation_for`; [utils.py L2142–2146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2142-L2146) `auto_create_exchange_rate_revaluation_daily`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L590–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L590-L590) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-257"></a>

### E-ACC-GL-257 · Weekly revaluation queue

`automation` · trigger `scheduler:weekly` · applies to Exchange Rate Revaluation · confidence high

The weekly job enqueues the revaluation worker on the long queue once per eligible company. Pass name and submission preference. Companies configured for another frequency are skipped. Automatic revaluation and automatic journal submission both default off. The company lookup bypasses list permissions, requests all matches without explicit ordering and supplies the submission flag as a snapshot. There is no existing-revaluation or duplicate-job check here.

**Conditions**

- Company `auto_exchange_rate_revaluation` equals 1 and `auto_err_frequency` is Weekly.

**Settings**

- Company `auto_err_frequency` selects Weekly.

**Evidence** [utils.py L2122–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2122-L2139) `_auto_create_exchange_rate_revaluation_for`; [utils.py L2149–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2149-L2153) `auto_create_exchange_rate_revaluation_weekly`; [hooks.py L600–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L600-L601) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-gl-258"></a>

### E-ACC-GL-258 · Monthly revaluation queue

`automation` · trigger `scheduler:monthly_long` · applies to Exchange Rate Revaluation · confidence high

The long monthly schedule enqueues a long-queue worker with name and submission preference for every automatically revalued company configured as Monthly. All other companies are skipped. Automatic revaluation and automatic journal submission both default off. The company lookup bypasses list permissions, requests all matches without explicit ordering and supplies the submission flag as a snapshot. There is no existing-revaluation or duplicate-job check here.

**Conditions**

- Company `auto_exchange_rate_revaluation` equals 1 and `auto_err_frequency` is Monthly.

**Settings**

- Company `auto_err_frequency` selects Monthly.

**Evidence** [utils.py L2122–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2122-L2139) `_auto_create_exchange_rate_revaluation_for`; [utils.py L2156–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2156-L2160) `auto_create_exchange_rate_revaluation_monthly`; [hooks.py L604–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L604-L606) `<module>`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-gl-259"></a>

### E-ACC-GL-259 · Run revaluation

`automation` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long` · applies to Exchange Rate Revaluation · confidence high

Create a company revaluation dated today with zero rounding loss allowance and fetch calculated account data. Without any retained gain or loss rows, leave the new document unsaved and create no journals. Otherwise save and submit the revaluation and generate journals. Only when enabled, submit the returned revaluation journal then the zero-balance journal, skipping missing identifiers. Automatic revaluation and automatic journal submission both default off. Journal preparation saves the zero-balance journal first. Submission reverses that order. Today is evaluated when the worker runs. The worker uses the queued company and submission flag without rechecking eligibility. When submission is off, created journals remain saved drafts. There is no per-journal exception handler, so a failure on the first submission prevents the second attempt.

**Conditions**

- Saving requires populated accounts. Automatic journal submission requires `submit_err_jv` and an identifier for the respective journal.

**Steps**

1. Calculate the revaluation account data.
2. Save and submit only when the account collection is nonempty.
3. Generate journals and submit each returned identifier when the preference is active.

**Settings**

- Company `submit_err_jv` controls automatic submission.

**Refused when**

- Journal creation requires Journal Entry write access. A caller without it is denied after the revaluation submission step.

**Porting notes**

- Journal creation and validation are detailed in [E-ACC-GL-363](/kb/rules/e-acc-gl-3/#e-acc-gl-363) through [E-ACC-GL-367](/kb/rules/e-acc-gl-4/#e-acc-gl-367).

**Evidence** [utils.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2119) `create_err_and_its_journals`; [company.json L854–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L854-L872) `<module>`; [exchange_rate_revaluation.py L369–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L369-L384) `ExchangeRateRevaluation.make_jv_entries`; [utils.py L2127–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2127-L2139) `_auto_create_exchange_rate_revaluation_for`

---

<a id="e-acc-gl-260"></a>

### E-ACC-GL-260 · Settlement account eligibility

`defaulting` · trigger `called-by:create_payment_ledger_entry, repost_advance_payment_ledger` · applies to GL Entry, Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

The payment ledger builder returns an empty list for an empty GL batch. Otherwise it selects account names and types for all Receivable and Payable accounts in the distinct batch companies, without filtering groups or disabled accounts, sorting or limiting the results. It starts with zero net and no type. In input order it skips every name outside that list and uses the first matching name’s type for each remaining row. It does not compare the individual row’s company again.

**Conditions**

- Both ordinary posting and advance-only rebuilding project rows. Only a matching account can generate either kind of entry.

**Porting notes**

- The lookup scans the account collection per row without a group or disabled predicate.

**Evidence** [utils.py L2163–2179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2179) `get_payment_ledger_entries`; [utils.py L2181–2184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2181-L2184) `get_payment_ledger_entries.get_account_type`; [utils.py L2189–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2189-L2192) `get_payment_ledger_entries`; [utils.py L2186–2197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2186-L2197) `get_payment_ledger_entries`; [utils.py L2290–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2303) `create_payment_ledger_entry`; [utils.py L1257–1258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1258) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`

---

<a id="e-acc-gl-261"></a>

### E-ACC-GL-261 · Settlement signs

`calculation` · trigger `called-by:create_payment_ledger_entry, repost_advance_payment_ledger` · applies to Payment Ledger Entry, GL Entry · confidence high

For each eligible GL row, subtract credit from debit for a receivable and debit from credit for a payable. Calculate the net independently in company currency and account currency. Negate both results when cancelling, and initialize `delinked` from `cancel`, which defaults to zero. There is no local rounding, missing-amount substitution, suppression of zero or negative results, or separate return or amendment sign rule.

**Conditions**

- The account name matched a receivable or payable under [E-ACC-GL-260](/kb/rules/e-acc-gl-3/#e-acc-gl-260). A truthy `cancel` reverses both amounts.

**Formula**

Receivable amount = debit − credit. Payable amount = credit − debit. Cancellation multiplies each result by −1.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | receivable debit increases exposure and payable debit reduces it | payable credit increases exposure and receivable credit reduces it | signed net per currency | Negate both amounts. |

**Evidence** [utils.py L2189–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2189-L2201) `get_payment_ledger_entries`; [utils.py L2225–2229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2225-L2229) `get_payment_ledger_entries`; [utils.py L2290–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2303) `create_payment_ledger_entry`; [utils.py L1257–1258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1258) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_cr_note_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`, `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-262"></a>

### E-ACC-GL-262 · Payment row references

`defaulting` · trigger `called-by:create_payment_ledger_entry, repost_advance_payment_ledger` · applies to Payment Ledger Entry, GL Entry · confidence high

For the Payment Ledger Entry resolve `against_voucher_type` and `against_voucher_no` separately. Use the GL opposing type and `against_voucher` respectively, falling back independently to the source type and number for each empty component. Copy the posting and due dates, company, account, party type and name, project, cost center, finance book, source type, number and detail, account currency and remarks. Include the selected account type, both signed amounts and the delinking flag. Append this row after any advance row. The advance-only rebuild discards this ordinary row.

**Conditions**

- The account qualified under [E-ACC-GL-260](/kb/rules/e-acc-gl-3/#e-acc-gl-260). Each missing opposing component triggers its own fallback.

**Steps**

1. For each eligible row, query enabled accounting dimensions for label, field name and linked type. Separately join dimension details to parents for company defaults.
2. Use only the enabled field list. Copy each corresponding GL value by field name, including missing values, without substituting company defaults. Cost center and project were copied separately.

**Evidence** [utils.py L2203–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2203-L2235) `get_payment_ledger_entries`; [utils.py L2256–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2256-L2258) `get_payment_ledger_entries`; [accounting_dimension.py L349–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L365) `get_dimensions`; [utils.py L2290–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2303) `create_payment_ledger_entry`; [utils.py L1257–1258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1258) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`; [utils.py L2189–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2189-L2192) `get_payment_ledger_entries`; [accounting_dimension.py L369–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L369-L382) `get_dimensions`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_cr_note_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

---

<a id="e-acc-gl-263"></a>

### E-ACC-GL-263 · Advance payment projection

`posting` · trigger `called-by:create_payment_ledger_entry, repost_advance_payment_ledger` · applies to GL Entry, Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

A GL row with an advance number contributes an Advance Payment Ledger Entry immediately before its ordinary row. Carry the company, source voucher type, number and detail, but target the advance type and number. Choose Submit when both resolved ordinary opposing components match the source, otherwise Adjustment, even for reversals. Set `amount` to the signed account-currency net, `currency` to the account currency and `delinked` to the cancellation argument. Only Employee Advance receives the signed company net as `base_amount` and the unmodified `transaction_exchange_rate` as `exchange_rate`.

**Conditions**

- The account qualifies and `advance_voucher_no` is truthy. No separate advance-type guard precedes construction.
- Each optional base or rate value is written independently if non-null, including zero.

**Porting notes**

- Insertion selects metadata fields. Without extensions, `voucher_detail_no` and the immutable reversal’s `posting_date` are transient on an Advance Payment Ledger Entry. Missing currency and float amounts serialize as numeric zero even when omitted from the projection.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | advance debit contribution | advance credit contribution | signed account amount and optional employee base | Carry the cancellation flag and signed reversal. |

**Evidence** [utils.py L2237–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2237-L2256) `get_payment_ledger_entries`; [utils.py L2261–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2261-L2287) `get_advance_ledger_entry`; [utils.py L2290–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2303) `create_payment_ledger_entry`; [utils.py L1257–1258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1258) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`; [utils.py L2189–2206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2189-L2206) `get_payment_ledger_entries`; [advance_payment_ledger_entry.json L8–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.json#L8-L100) `<module>`; [document.py L2898–2905](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2898-L2905) `Document.db_insert`; [document.py L2631–2640](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2631-L2640) `Document.get_valid_dict`; [meta.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L275-L276) `Meta.get_valid_fields`; [meta.py L278–289](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L278-L289) `Meta._valid_fields`; [document.py L2681–2682](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2681-L2682) `Document.get_valid_dict`; [__init__.py L45–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L45-L45) `<module>`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [utils.py L2305–2310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2305-L2310) `create_payment_ledger_entry`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_journal`

---

<a id="e-acc-gl-264"></a>

### E-ACC-GL-264 · Submit payment rows

`posting` · trigger `called-by:make_gl_entries, make_reverse_gl_entries, reconcile_against_document, repost_ple_for_voucher, India Compliance _get_gl_for_advance_gst_reversal` · applies to Payment Ledger Entry, Advance Payment Ledger Entry · confidence high

With GL input, build the whole projection and submit a new document for each resulting row in order, bypassing permissions. Forward `adv_adj`, `from_repost` and `update_outstanding` unchanged. Adjustment, repost, cancellation and partial cancellation default off, and outstanding updates default to Yes. On mutable cancellation delink originals before submitting the already delinked reversal. On immutable cancellation leave originals alone, clear `delinked` on the reversal and set its posting date to the explicit date or today. A date override has no effect in other cases.

**Conditions**

- Empty batches or projections submit nothing. Only cancellation tests immutable mode for each document.
- Forward GL posting requires more than one processed row and excludes Period Closing Voucher. Reversal accepts supplied rows or locks uncancelled rows by voucher pair.
- Reconciliation rebuilds directly except for Payment Entry using separate advance accounts. Reposting requires a type, number and GL map. The GST recovery path follows [E-ACC-GL-481](/kb/rules/e-acc-gl-4/#e-acc-gl-481).
- The repost worker has separate submission, permission and status checks under [E-ACC-GL-489](/kb/rules/e-acc-gl-5/#e-acc-gl-489).

**Steps**

1. Forward posting submits before GL storage. Reversal forwards the partial choice and date before period validation.
2. Direct reconciliation and voucher repost both delete the old payment and advance rows before rebuilding. Reconciliation checks the GL difference, sets adjustment on and outstanding updates to No, then refreshes newly linked targets separately. Voucher repost uses the ordinary defaults, including a false repost flag.
3. For each projected row apply cancellation treatment first, then set permission and processing flags and submit.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off. Enabling it keeps both sides linked on cancellation.

**Edge cases**

- Projection includes both advance and ordinary rows. The advance-only rebuild in [E-ACC-GL-217](/kb/rules/e-acc-gl-2/#e-acc-gl-217) instead submits only advance rows and does not set the outstanding flag.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | signed debit contribution | signed credit contribution | projected company and account amounts | Mutable mode excludes both rows and immutable mode offsets linked amounts. |

**Evidence** [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`; [general_ledger.py L47–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L61) `make_gl_entries`; [general_ledger.py L728–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L768) `make_reverse_gl_entries`; [utils.py L557–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L557-L581) `reconcile_against_document`; [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L2254–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2254-L2258) `get_payment_ledger_entries`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`; [utils.py L2254–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2254-L2258) `get_payment_ledger_entries`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`, `TestPaymentLedgerEntry.test_immutable_ledger_reversal_ignores_request_posting_date`

---

<a id="e-acc-gl-265"></a>

### E-ACC-GL-265 · Cancel advance event

`state` · trigger `called-by:create_payment_ledger_entry via make_reverse_gl_entries` · applies to Advance Payment Ledger Entry · confidence high

For a supplied advance payment row in mutable cancellation, find originals matching both source and opposing voucher pairs and the incoming event. Mark them delinked, change the event to Cancel and stamp current time and user. Neither detail number nor company limits this update. A missing row stops processing.

**Conditions**

- Cancellation is mutable, a row exists and its type is Advance Payment Ledger Entry.

**Edge cases**

- The bulk update ignores partial cancellation, previous delinking state and amounts. Only stored rows change event. The new reversal keeps its projected event.

**Evidence** [utils.py L2305–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2305-L2309) `create_payment_ledger_entry`; [utils.py L2424–2443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2443) `delink_original_entry`; [general_ledger.py L755–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L767) `make_reverse_gl_entries`; [utils.py L2290–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2298) `create_payment_ledger_entry`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_journal`

---

<a id="e-acc-gl-266"></a>

### E-ACC-GL-266 · Delink original settlements

`state` · trigger `called-by:create_payment_ledger_entry via make_reverse_gl_entries` · applies to Payment Ledger Entry · confidence high

For ordinary mutable cancellation mark matching rows delinked and record time and user. Match company, account type and name, both party fields and both voucher pairs. Require matching detail only for partial cancellation. No previous delinking state is required.

**Conditions**

- A nonadvance row exists and cancellation is mutable. Only `partial_cancel` adds `voucher_detail_no`.

**Edge cases**

- Missing input returns immediately. Full cancellation ignores detail. Both paths update all matches without an amount or date restriction.

**Evidence** [utils.py L2305–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2305-L2309) `create_payment_ledger_entry`; [utils.py L2424–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2429) `delink_original_entry`; [utils.py L2445–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2445-L2468) `delink_original_entry`; [general_ledger.py L755–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L767) `make_reverse_gl_entries`; [utils.py L2290–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2298) `create_payment_ledger_entry`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-267"></a>

### E-ACC-GL-267 · Advance document registry

`defaulting` · trigger `called-by:update_voucher_outstanding, AdvancePaymentLedgerEntry.on_update, update_reference_in_journal_entry, update_reference_in_payment_entry, AccountsController.get_advance_payment_doctypes during advance cleanup and status refresh, PaymentRequest.update_reference_advance_payment_status, PaymentEntry.calculate_base_allocated_amount_for_reference, PaymentEntry.add_party_gl_entries, get_journal_entry_exchange_rate, JournalEntry.build_gl_map, PaymentTaxWithholding._update_taxable_amounts, ReceivablePayableReport.set_defaults, create_advance_payment_ledger_records.execute, update_payment_ledger_entries_against_advance_doctypes.execute` · applies to Sales Order, Purchase Order, Leave Encashment, Gratuity, Employee Advance · confidence high

A truthy payment side selects the installed-app hook formed with that side as supplied, without normalization or validation. Return its registrations or an empty list. Without a side concatenate the receivable list followed by the payable list, substituting an empty list for either missing side and preserving duplicates. ERPNext registers Sales Order for receivables and Purchase Order for payables. HRMS adds Leave Encashment, Gratuity and Employee Advance to payables when installed.

**Conditions**

- A truthy `payment_type` selects one list. The order status check asks for receivables first and then payables when paid is zero. Other callers request the combined list.

**Settings**

- The `advance_payment_receivable_doctypes` and `advance_payment_payable_doctypes` hooks define recognized advance targets.

**Porting notes**

- Hook resolution is cached. The side-specific lookup constructs its key by inserting the supplied side between the advance payment prefix and the doctypes suffix.

**Evidence** [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [__init__.py L1016–1038](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1016-L1038) `get_hooks`; [__init__.py L1041–1059](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1041-L1059) `append_hook`; [utils.py L728–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L728-L730) `update_reference_in_journal_entry`; [utils.py L759–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L759-L760) `update_reference_in_payment_entry`; [utils.py L780–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L780-L783) `update_reference_in_payment_entry`; [utils.py L2324–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2330) `update_voucher_outstanding`; [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [accounts_controller.py L595–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L602) `AccountsController._remove_advance_payment_ledger_entries`; [accounts_controller.py L2862–2868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2862-L2868) `AccountsController.set_advance_payment_status`; [accounts_receivable.py L92–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L92-L99) `ReceivablePayableReport.set_defaults`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`; [payment_entry.py L1237–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1249) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1546–1551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1551) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1614–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1614-L1623) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L3029–3037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3029-L3037) `get_journal_entry_exchange_rate`; [journal_entry.py L1185–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1185-L1188) `JournalEntry.build_gl_map`; [journal_entry.py L1231–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1231-L1240) `JournalEntry.build_gl_map`; [tax_withholding_entry.py L1231–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1231-L1239) `PaymentTaxWithholding._update_taxable_amounts`; [create_advance_payment_ledger_records.py L28–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/create_advance_payment_ledger_records.py#L28-L40) `execute`; [update_payment_ledger_entries_against_advance_doctypes.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/update_payment_ledger_entries_against_advance_doctypes.py#L8-L24) `execute`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-268"></a>

### E-ACC-GL-268 · Route outstanding refresh

`state` · trigger `called-by:PaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, SalesInvoice.make_gl_entries, PurchaseInvoice.update_supplier_outstanding, update_outstanding_for_affected, AdvancePaymentLedgerEntry.on_update, remove_ref_doc_link_from_pe` · applies to Sales Invoice, Purchase Invoice, Fees, Sales Order, Purchase Order, Leave Encashment, Gratuity, Employee Advance · confidence high

The outstanding updater stops without both voucher type and number. A type registered under [E-ACC-GL-267](/kb/rules/e-acc-gl-3/#e-acc-gl-267) takes priority. Load that document lazily, recalculate advances and return without requiring account or party. This covers Sales Order and Purchase Order, plus Leave Encashment, Gratuity and Employee Advance with HRMS. Otherwise only Sales Invoice, Purchase Invoice and Fees with both party fields proceed. All other combinations leave balances unchanged.

**Conditions**

- Both ledger events require `update_outstanding` equal to Yes and a false `is_reverse_depr_entry`. Neither event requires a linked row or checks repost mode for dispatch.
- Advance Payment Ledger Entry sends only a registered opposing pair, leaving account and party arguments empty. Payment Ledger Entry sends an eligible ordinary opposing pair with its account, party type and party.
- Direct calls under [E-ACC-GL-482](/kb/rules/e-acc-gl-4/#e-acc-gl-482) and [E-ACC-GL-483](/kb/rules/e-acc-gl-4/#e-acc-gl-483) enter without the event flag checks.

**Porting notes**

- The lazy load requests neither a row lock nor a read permission check. See [E-ACC-GL-369](/kb/rules/e-acc-gl-4/#e-acc-gl-369), [E-ACC-GL-370](/kb/rules/e-acc-gl-4/#e-acc-gl-370) and [E-ACC-GL-378](/kb/rules/e-acc-gl-4/#e-acc-gl-378) through [E-ACC-GL-381](/kb/rules/e-acc-gl-4/#e-acc-gl-381) for the registered handlers.

**Evidence** [utils.py L2319–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2333) `update_voucher_outstanding`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [payment_ledger_entry.py L160–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L178) `PaymentLedgerEntry.on_update`; [utils.py L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L581) `reconcile_against_document`; [utils.py L1207–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1215) `remove_ref_doc_link_from_pe`; [utils.py L1271–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1271-L1272) `remove_ref_doc_link_from_pe`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [sales_invoice.py L1968–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2004) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [update_pos_return_ledger_entries.py L110–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_pos_return_ledger_entries.py#L110-L121) `update_outstanding_for_affected`; [update_pos_return_ledger_entries.py L124–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_pos_return_ledger_entries.py#L124-L127) `execute`; [document.py L392–402](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L392-L402) `get_lazy_doc`; [document.py L405–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L405-L418) `get_doc_permission_check`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-269"></a>

### E-ACC-GL-269 · Persist payment residual

`calculation` · trigger `called-by:PaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, SalesInvoice.make_gl_entries, PurchaseInvoice.update_supplier_outstanding, update_outstanding_for_affected` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

For one eligible ordinary voucher, filter linked payment entries by exact party type and party, and by exact account only when supplied. Request neither a sign filter nor a limit. An empty result, including on cancellation, ends the refresh without touching the document. Otherwise use only the first group without a final sort. Load the target lazily and retain its old `outstanding_amount`. Convert `outstanding_in_account_currency` using [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) at the document’s outstanding field precision and assign it both in memory and directly in storage, even when unchanged.

**Conditions**

- Both voucher identifiers and party fields are present for Sales Invoice, Purchase Invoice or Fees after advance routing. A write requires a result row.

**Edge cases**

- A missing or nonnumeric residual in an existing row becomes zero. A negative residual retains its sign. No company filter is supplied. The lookup itself has no document status or return test.

**Porting notes**

- The direct database write bypasses document events, invalidates the cached document and normally stamps the current time and session user. The database setter returns without writing for a nonsingle record whose name equals its type.

**Formula**

New `outstanding_amount` = round(first `outstanding_in_account_currency`, target outstanding field precision).

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L2643–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2643-L2682) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2684–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2684-L2721) `QueryPaymentLedger.get_voucher_outstandings`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [utils.py L2594–2620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2594-L2620) `QueryPaymentLedger.query_for_outstanding`; [database.py L958–985](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L958-L985) `Database.set_value`; [database.py L1004–1023](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1004-L1023) `Database.set_value`; [database.py L854–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L854-L865) `Database._get_update_dict`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`

---

<a id="e-acc-gl-270"></a>

### E-ACC-GL-270 · Propagate payment residual

`state` · trigger `called-by:PaymentLedgerEntry.on_update, reconcile_against_document, UnreconcilePayment.on_submit, SalesInvoice.make_gl_entries, PurchaseInvoice.update_supplier_outstanding, update_outstanding_for_affected` · applies to Sales Invoice, Purchase Invoice, Fees · confidence medium

Once [E-ACC-GL-269](/kb/rules/e-acc-gl-3/#e-acc-gl-269) has written the first account-currency residual at outstanding precision, keep the prior balance for dunning review. Synchronize payment terms only when explicitly requested, using the already loaded document. Then request dunning review with the prior amount, persist the target’s status and request notification in that order. An unchanged balance still reaches this sequence.

**Conditions**

- Both identifiers and party fields are present on an eligible nonadvance Sales Invoice, Purchase Invoice or Fees. The optional account restricts the query when present. An empty result ends processing.
- Only reconciliation and unreconciliation explicitly enable `update_payment_schedule` here. It defaults off.

**Steps**

1. Retain the prior amount and write the rounded balance even if unchanged.
2. Apply any requested schedule adjustment before dunning review under [E-ACC-GL-324](/kb/rules/e-acc-gl-3/#e-acc-gl-324).
3. Request status persistence and notification. The framework suppresses notification during import, patching, migration or installation. Otherwise it publishes a document update after commit and also a list update for writable, nonsingle, nonchild types.

**Open questions**

- No Fees controller was found in the pinned sources. Which status and schedule behavior does the installed provider supply?

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L581) `reconcile_against_document`; [utils.py L1207–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1215) `remove_ref_doc_link_from_pe`; [utils.py L1271–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1271-L1272) `remove_ref_doc_link_from_pe`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [sales_invoice.py L1968–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2004) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [update_pos_return_ledger_entries.py L110–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_pos_return_ledger_entries.py#L110-L121) `update_outstanding_for_affected`; [update_pos_return_ledger_entries.py L124–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/update_pos_return_ledger_entries.py#L124-L127) `execute`; [document.py L1837–1857](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1837-L1857) `Document.notify_update`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`, `TestPaymentReconciliation.test_unreconciling_discounted_payment_restores_payment_schedule`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-271"></a>

### E-ACC-GL-271 · Schedule synchronization target

`calculation` · trigger `called-by:update_voucher_outstanding via reconciliation or unreconciliation, JournalEntry.sync_payment_schedules on_submit and on_cancel, PaymentEntry.sync_payment_schedules on_cancel` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

Use the supplied document or load it by type and number. Skip nonsubmitted records, returns and empty schedules. Convert `conversion_rate` to a number and use unity for a missing, invalid or zero rate. When `party_account_currency` differs from invoice currency, divide numeric invoice outstanding by that rate before comparing with the schedule. Round the signed difference at invoice outstanding precision. Sort by due date and then row index, both ascending for a nonnegative difference and both descending for a negative difference.

**Conditions**

- The updater needs an eligible nonadvance result and `update_payment_schedule` enabled. Alternatively, journal submission or cancellation and payment cancellation each process distinct Sales Invoice or Purchase Invoice references directly.
- The target is submitted, has a nonempty `payment_schedule` and is not a return.

**Refused when**

- If neither ISO nor general date parsing accepts a due-date string, synchronization stops and identifies the invalid date.

**Edge cases**

- Missing dates count as today. Missing or invalid numeric balances count as zero under [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299). A negative rate remains in use. The target is absolute, so an already balanced schedule produces no movement.
- Date conversion discards any time component. Text starting with `0001-01-01` or `0000-00-00` yields null, which may fail to sort alongside actual dates.

**Formula**

Amount to apply = round(sum of term balances − converted invoice outstanding, invoice outstanding precision).

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [utils.py L2375–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2421) `sync_payment_schedule_outstanding`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`; [payment_entry.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L594-L598) `PaymentEntry.sync_payment_schedules`; [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [journal_entry.py L333–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L341) `JournalEntry.on_cancel`; [journal_entry.py L356–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L356-L360) `JournalEntry.sync_payment_schedules`; [utils.py L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L581) `reconcile_against_document`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [data.py L128–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L128-L148) `getdate`; [data.py L111–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L111-L116) `is_invalid_date_string`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`, `TestPaymentReconciliation.test_unreconciling_discounted_payment_restores_payment_schedule`, `TestPaymentReconciliation.test_foreign_currency_reconciliation_keeps_base_amounts_of_payment_schedule`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-272"></a>

### E-ACC-GL-272 · Term allocation order

`calculation` · trigger `called-by:update_voucher_outstanding via reconciliation or unreconciliation, JournalEntry.sync_payment_schedules on_submit and on_cancel, PaymentEntry.sync_payment_schedules on_cancel` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

For a positive difference, move the lesser of the remaining difference and each term’s numeric outstanding into paid amounts, earliest due date and lowest index first. For a negative difference, traverse the reverse order, taking back paid amounts across all terms before starting a second pass over discounts in that same reverse order. Use the greater of the remaining negative difference and the negated current field. Skip zero changes and break the current pass at zero remaining difference.

**Conditions**

- The updater needs an eligible nonadvance result and `update_payment_schedule` enabled. Alternatively, journal submission or cancellation and payment cancellation each process distinct Sales Invoice or Purchase Invoice references directly.
- The target is submitted, has a nonempty `payment_schedule` and is not a return.
- A positive amount uses `paid_amount` only. A negative amount uses `paid_amount` then `discounted_amount`.

**Steps**

1. Order terms by date and index, reversing for restoration.
2. Consume paid capacity before any discount capacity.
3. Stop moving amounts when the difference reaches zero.

**Edge cases**

- The initial sign selects the passes and sort direction once. Each change uses the current difference’s sign and has no separate clamp for a negative stored term value.

**Formula**

Positive change = min(remaining difference, term outstanding). Negative change = max(remaining difference, −current field value).

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [utils.py L2375–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2421) `sync_payment_schedule_outstanding`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`; [payment_entry.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L594-L598) `PaymentEntry.sync_payment_schedules`; [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [journal_entry.py L333–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L341) `JournalEntry.on_cancel`; [journal_entry.py L356–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L356-L360) `JournalEntry.sync_payment_schedules`; [utils.py L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L581) `reconcile_against_document`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`, `TestPaymentReconciliation.test_unreconciling_discounted_payment_restores_payment_schedule`, `TestPaymentReconciliation.test_foreign_currency_reconciliation_keeps_base_amounts_of_payment_schedule`

---

<a id="e-acc-gl-273"></a>

### E-ACC-GL-273 · Persist term movements

`calculation` · trigger `called-by:update_voucher_outstanding via reconciliation or unreconciliation, JournalEntry.sync_payment_schedules on_submit and on_cancel, PaymentEntry.sync_payment_schedules on_cancel` · applies to Sales Invoice, Purchase Invoice, Fees · confidence high

For each nonzero movement, subtract the signed change from term outstanding and add it to the selected paid or discounted amount. Subtract the rate-converted change rounded at `base_outstanding` precision from base outstanding. Add that same base change to `base_paid_amount` only on the paid pass. Write these values together without updating modification time, then round the remaining difference at the invoice’s outstanding precision. An exhausted schedule can leave a residual without an error.

**Conditions**

- The updater needs an eligible nonadvance result and `update_payment_schedule` enabled. Alternatively, journal submission or cancellation and payment cancellation each process distinct Sales Invoice or Purchase Invoice references directly.
- The target is submitted, has a nonempty `payment_schedule` and is not a return.
- The change is nonzero. Updating `base_paid_amount` requires the selected field to be `paid_amount`.

**Steps**

1. Convert and round the signed movement.
2. Persist term balances without changing the modification timestamp.
3. Round the remaining difference before processing another term.

**Edge cases**

- Numeric conversion uses zero for missing balances. No additional rounding is applied here to either transaction-currency field. The direct setter updates the in-memory term as well as storage and runs change hooks on named rows.

**Formula**

Base change = round(change × rate, term `base_outstanding` precision). Remaining difference = round(previous difference − change, invoice precision).

**Evidence** [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [utils.py L2375–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2421) `sync_payment_schedule_outstanding`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`; [payment_entry.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L594-L598) `PaymentEntry.sync_payment_schedules`; [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [journal_entry.py L333–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L341) `JournalEntry.on_cancel`; [journal_entry.py L356–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L356-L360) `JournalEntry.sync_payment_schedules`; [utils.py L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L581) `reconcile_against_document`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [document.py L1859–1915](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1859-L1915) `Document.db_set`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`, `TestPaymentReconciliation.test_unreconciling_discounted_payment_restores_payment_schedule`, `TestPaymentReconciliation.test_foreign_currency_reconciliation_keeps_base_amounts_of_payment_schedule`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-274"></a>

### E-ACC-GL-274 · Outstanding query state

`state` · trigger `called-by:update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

Each query object binds Payment Ledger Entry and starts with empty results, vouchers, common filters and posting criteria, and null bounds, limit and number search. Before each request, clear the existing voucher, common-filter and result lists in place and null both bounds and the limit. Reset alone leaves the date, search text, dimensions and modes untouched. The request then replaces all inputs, builds and executes the query and returns its stored list of mappings.

**Conditions**

- Each caller constructs a fresh query. Ordinary voucher refresh requests neither sign, invoice lookup requests positive balances, and reconciliation requests negative balances only when it found return vouchers.

**Steps**

1. Keep the voucher argument itself, including null. Use fresh empty lists for falsy common, dimension and posting filters and otherwise retain the supplied lists.
2. Both selection flags default false. Both bounds, the limit and the number search default to null. Assign each as supplied.

**Edge cases**

- Reuse after omitting vouchers attempts to clear a null value before accepting fresh parameters. Reuse with mutable lists can erase caller inputs and the previous returned results.

**Porting notes**

- Reusing the object can clear caller lists or previous results. After a null voucher assignment the next reset can attempt to clear null.

**Evidence** [utils.py L2476–2488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2476-L2488) `QueryPaymentLedger.__init__`; [utils.py L2490–2497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2490-L2497) `QueryPaymentLedger.reset`; [utils.py L2684–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2684-L2721) `QueryPaymentLedger.get_voucher_outstandings`; [utils.py L2324–2349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2349) `update_voucher_outstanding`; [utils.py L1378–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1378-L1423) `get_outstanding_invoices`; [payment_reconciliation.py L333–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L333-L357) `PaymentReconciliation.get_dr_or_cr_notes`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-275"></a>

### E-ACC-GL-275 · Voucher search predicates

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

Build independent source and opposing filters. If vouchers are supplied, take distinct types and distinct numbers separately and require membership in both sets on each side. A truthy number search also requires each side’s own number to match the supplied text surrounded by database wildcard characters. Empty selections or searches add no respective restriction.

**Conditions**

- A nonempty `vouchers` collection enables both membership tests. A truthy `voucher_no` enables the pattern even without vouchers.

**Edge cases**

- Independent membership allows combinations absent from the requested pairs. Search text retains database wildcard behavior.

**Evidence** [utils.py L2499–2521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2499-L2521) `QueryPaymentLedger.query_for_outstanding`

---

<a id="e-acc-gl-276"></a>

### E-ACC-GL-276 · Signed outstanding limits

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

Compare the joined account-currency residual with every active bound. A positive minimum means at least that value and a negative minimum means at most that value. A positive maximum means at most that value and a negative maximum means at least that value. Equality passes. Zero and missing bounds are ignored.

**Conditions**

- Each bound must be truthy. With both bounds the row must pass both tests. An unmatched residual cannot satisfy an active numeric comparison.

**Edge cases**

- Return reconciliation negates each supplied nonzero payment bound before this comparison.

**Evidence** [utils.py L2523–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2523-L2542) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2643–2658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2643-L2658) `QueryPaymentLedger.query_for_outstanding`; [payment_reconciliation.py L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L348-L357) `PaymentReconciliation.get_dr_or_cr_notes`

---

<a id="e-acc-gl-277"></a>

### E-ACC-GL-277 · Limited invoice shortlist

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

Only a truthy limit in invoice mode runs a preliminary query. It reads only payment ledger rows that are not delinked (`delinked` equal to 0). Restrict these rows by opposing voucher filters, common criteria, dimensions and posting criteria. Group by opposing type and number and both party fields and keep strictly positive sums in account currency. Sort ascending by the latest self-referenced posting date and then voucher number and take the requested limit. If any groups survive, restrict both main queries by their respective numbers using only the returned numbers. An empty shortlist adds no restriction.

**Conditions**

- Both `limit` and `get_invoices` are truthy. Only rows with matching source and opposing type and number contribute to the maximum date.
- Payment Reconciliation passes its invoice limit only without explicit vouchers.
- Delinked payment ledger rows take part in neither the shortlist balance nor the invoice date.

**Edge cases**

- A group without a self-reference has a null invoice date. Amount bounds apply later. Account, type and party do not accompany the shortlisted numbers into the extra restriction, and rejected groups are not backfilled.

**Porting notes**

- The grouping omits account and the shortlist keeps only numbers.

**Formula**

Shortlist balance = sum of `amount_in_account_currency` for the opposing voucher and party. Invoice date = maximum posting date over full self-references in that group.

**Evidence** [utils.py L2544–2575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2544-L2575) `QueryPaymentLedger.query_for_outstanding`; [payment_reconciliation.py L384–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L384-L405) `PaymentReconciliation.get_invoice_entries`; [utils.py L1412–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1412-L1423) `get_outstanding_invoices`

**Tests cited** `TestPaymentReconciliation.test_filter_invoice_limit`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-gl-278"></a>

### E-ACC-GL-278 · Voucher amount aggregate

`calculation` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

For originating vouchers sum signed company and account amounts separately, without rounding, by source voucher type and number and party type and name. Require linked rows passing source selectors, common predicates, dimension criteria and voucher posting criteria together. Also select account, posting and due dates, account currency, cost center and remarks. Neither company nor account is a grouping key.

**Conditions**

- The row has delinked equal to 0 and all four filter families pass.

**Porting notes**

- Account and descriptive columns are not grouping keys.

**Formula**

Invoice amounts = sums of amount and `amount_in_account_currency` per originating voucher and party.

**Evidence** [utils.py L2577–2600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2577-L2600) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-279"></a>

### E-ACC-GL-279 · Outstanding aggregate

`calculation` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

For outstanding balances sum company and account amounts separately without rounding, grouped by opposing voucher type and number and both party fields. Require linked rows passing the opposing selectors and common predicates. Select account, posting and due dates and account currency alongside these totals. The separate dimension and posting filters are absent here, so later settlements and other dimensions can affect the balance.

**Conditions**

- The row has delinked equal to 0 and passes opposing and common predicates.

**Porting notes**

- Account is selected but not grouped.

**Formula**

Outstanding amounts = sums of amount and `amount_in_account_currency` per opposing voucher and party.

**Evidence** [utils.py L2602–2621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2602-L2621) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`

---

<a id="e-acc-gl-280"></a>

### E-ACC-GL-280 · Combine invoice and outstanding

`calculation` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

Use the source aggregate as the left side and match opposing balances on account, voucher type and number, party type and party. Keep the originating account, voucher and party pairs, posting and due dates, currency, cost center and remarks. Return source totals as invoice amounts, opposing totals as outstanding and their differences as paid, in both currencies. Apply the account-currency bounds from [E-ACC-GL-276](/kb/rules/e-acc-gl-3/#e-acc-gl-276) together after joining. An unmatched source has null outstanding and paid amounts, with no zero substitution here.

**Conditions**

- All join keys must match for a populated outstanding. Any amount predicates act after joining.

**Formula**

Paid amount in each currency = originating sum − opposing sum.

**Evidence** [utils.py L2623–2658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2623-L2658) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_reconciled_journal_restores_payment_schedule`

---

<a id="e-acc-gl-281"></a>

### E-ACC-GL-281 · Invoice and payment result modes

`report` · trigger `called-by:QueryPaymentLedger.get_voucher_outstandings via update_voucher_outstanding, get_outstanding_invoices, PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Ledger Entry · confidence high

Invoice mode requires strictly positive account currency outstanding. Otherwise payment mode requires strictly negative outstanding. When neither is requested retain all signs, including zero. Apply any truthy final limit and return mapping rows without explicit final ordering.

**Conditions**

- Invoice selection takes precedence when both flags are true. A truthy limit restricts final row count.

**Edge cases**

- A null balance passes neither sign test. When both flags are false it can survive in the absence of active bounds. The shortlist order does not determine final row order.

**Evidence** [utils.py L2660–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2660-L2682) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2623–2658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2623-L2658) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2544–2575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2544-L2575) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPaymentReconciliation.test_filter_invoice_limit`

---

<a id="e-acc-gl-282"></a>

### E-ACC-GL-282 · Exchange journal setup

`defaulting` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal for submitted payments or journals, reconcile_dr_cr_note, HRMS ExpenseClaim.create_exchange_gain_loss_je` · applies to Journal Entry · confidence high

Create a system-generated multi-currency Exchange Gain Or Loss journal in the given company using the requested posting date or today. Read the party account currency and require a gain or loss account before proceeding.

**Conditions**

- Submitted payments need an unbooked nonzero reference difference under [E-ACC-GL-357](/kb/rules/e-acc-gl-3/#e-acc-gl-357). Submitted journals need qualifying supplied allocations under [E-ACC-GL-371](/kb/rules/e-acc-gl-4/#e-acc-gl-371) and [E-ACC-GL-372](/kb/rules/e-acc-gl-4/#e-acc-gl-372).
- Return reconciliation and expense claims follow [E-ACC-GL-485](/kb/rules/e-acc-gl-4/#e-acc-gl-485) and [E-ACC-GL-486](/kb/rules/e-acc-gl-4/#e-acc-gl-486). The builder itself requires the offset account but does not test the amount.

**Refused when**

- An absent offset account stops creation and requests the company's exchange difference account.

**Edge cases**

- Ordinary payment posting supplies the payment date, while a truthy reconciliation argument bundle supplies its difference date even when missing. The builder uses today for either falsy date. Payment cancellation requests cancellation of linked journals instead.
- The party currency is the cached account field with no company fallback here. The builder does not obtain a replacement account when the caller passes none.

**Porting notes**

- The duplicate lookup in [E-ACC-GL-357](/kb/rules/e-acc-gl-3/#e-acc-gl-357) spells the conjunction in the voucher type with a lowercase initial. The new journal uses an uppercase initial. Equality can depend on database collation.

**Evidence** [utils.py L2724–2756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2756) `create_gain_loss_journal`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [utils.py L811–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L822) `update_reference_in_payment_entry`; [accounts_controller.py L2163–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2227) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2314) `AccountsController.make_exchange_gain_loss_journal`

**Tests cited** `TestPaymentEntry.test_payment_entry_exchange_gain_loss`

---

<a id="e-acc-gl-283"></a>

### E-ACC-GL-283 · Exchange offset currency

`validation` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal for submitted payments or journals, reconcile_dr_cr_note, HRMS ExpenseClaim.create_exchange_gain_loss_je` · applies to Journal Entry · confidence high

Resolve the gain or loss account currency, falling back to its company's default. It must equal the journal company's default currency. A foreign offset is not converted.

**Conditions**

- An offset account was supplied. Only equality with the journal company’s default currency allows line construction.

**Refused when**

- A mismatch prevents journal creation and identifies the offset account and required currency.

**Porting notes**

- Cache the resolved currency locally by account. The fallback uses the account’s own company, which may differ from the journal company.

**Evidence** [utils.py L2755–2759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2755-L2759) `create_gain_loss_journal`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-gl-284"></a>

### E-ACC-GL-284 · Exchange difference legs

`posting` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal for submitted payments or journals, reconcile_dr_cr_note, HRMS ExpenseClaim.create_exchange_gain_loss_je` · applies to Journal Entry · confidence high

Append the party account with party pair, first reference and detail, stored account currency and zero rate. Append the offset account with second reference and detail and rate one. Assign the absolute exchange difference to the caller's selected company side and reverse side respectively and explicitly initialize the corresponding account currency fields to zero. Both lines use the supplied center or company default and project, then overlay supplied dimensions. Save, submit and return the journal name. The company amount conversion pass explicitly skips this multicurrency Exchange Gain Or Loss journal.

**Conditions**

- An offset account and matching currency passed the checks in [E-ACC-GL-282](/kb/rules/e-acc-gl-3/#e-acc-gl-282) and [E-ACC-GL-283](/kb/rules/e-acc-gl-3/#e-acc-gl-283). A falsy cost center uses the company default. Only a nonempty dimension map overlays the line fields.

**Steps**

1. Append the party line with its reference.
2. Append the offset line with the other reference and opposite direction.
3. Save, submit and return the journal identifier.

**Settings**

- Company `cost_center` supplies the fallback.

**Edge cases**

- The builder does no local rounding or side selection. The second row receives no explicit party. A missing project defaults to null. A supplied dimension key can overwrite an earlier value on either row. The builder does not bypass permissions or catch save and submission failures.

**Formula**

Company amount on each selected side = absolute value of `exc_gain_loss`. Corresponding account-currency amount = 0.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | party if the first side is debit or otherwise offset | offset if reverse side is credit or otherwise party | absolute exchange difference in company currency with account sides initialized to zero | Linked generated journals are eligible for cancellation under E-ACC-GL-206. |

**Evidence** [utils.py L2724–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2751) `create_gain_loss_journal`; [utils.py L2761–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2761-L2801) `create_gain_loss_journal`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`

**Tests cited** `TestPaymentEntry.test_payment_entry_exchange_gain_loss`, `TestPaymentEntry.test_project_name_in_exchange_gain_loss_entry`

---

<a id="e-acc-gl-285"></a>

### E-ACC-GL-285 · Eligible party types

`report` · trigger `report:Accounts Receivable, Accounts Payable, Accounts Receivable Summary, Accounts Payable Summary via ReceivablePayableReport.set_defaults and AccountsReceivableSummary.run` · applies to Party Type · confidence high

The receivable and payable reports and their summaries load every Party Type name matching the requested account classification. Sales-side reports pass Receivable and purchase-side reports pass Payable. The lookup bypasses list permissions, supplies no company, activity or group restriction and requests no specific order or row cap. An empty match yields an empty list.

**Conditions**

- Each report supplies its account type. The summary also runs the underlying detail report.

**Evidence** [utils.py L2804–2805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2804-L2805) `get_party_types_from_account_type`; [accounts_receivable.py L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L43-L48) `execute`; [accounts_receivable.py L85–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L85-L99) `ReceivablePayableReport.set_defaults`; [accounts_receivable_summary.py L15–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L15-L21) `execute`; [accounts_receivable_summary.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L25-L31) `AccountsReceivableSummary.run`; [accounts_receivable_summary.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L33-L35) `AccountsReceivableSummary.get_data`; [accounts_payable.py L8–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.py#L8-L13) `execute`; [accounts_payable_summary.py L10–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.py#L10-L15) `execute`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-286"></a>

### E-ACC-GL-286 · Imbalance monitor

`automation` · trigger `scheduler:daily_maintenance` · applies to Ledger Health Monitor, Ledger Health · confidence high

Exit if monitoring is disabled. Otherwise take today's date as the end, subtract the absolute configured number of days for the start and collect configured company names and a shared run timestamp. When debit-credit checks are enabled run Voucher-wise Balance with `from_date` and `to_date` and update health for that check. Monitoring and both mismatch switches default off. The lookback defaults to 60 days.

**Conditions**

- Ledger Health Monitor `enable_health_monitor` and `debit_credit_mismatch` are both enabled for this report.

**Settings**

- Ledger Health Monitor `monitor_for_last_x_days` controls the window and companies controls scope.

**Edge cases**

- A zero lookback selects today only. A negative lookback scans the same dates as its positive counterpart. Disabling this check leaves its findings alone.

**Formula**

Inclusive start = today − absolute value of `monitor_for_last_x_days` in days. Inclusive end = today.

**Evidence** [utils.py L2821–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2836) `run_ledger_health_checks`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L591–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L591-L591) `<module>`; [ledger_health_monitor.json L16–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L16-L47) `<module>`

**Tests cited** `TestLedgerHealth.test_debit_credit_mismatch`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-287"></a>

### E-ACC-GL-287 · Cross-ledger monitor

`automation` · trigger `scheduler:daily_maintenance` · applies to Ledger Health Monitor, Ledger Health · confidence high

Independently of the debit-credit check, run General and Payment Ledger Comparison for the configured companies from today minus the absolute lookback through today. Supply `period_start_date` and `period_end_date` and send reported vouchers, timestamp and scan scope to health maintenance. Monitoring and both mismatch switches default off. The lookback defaults to 60 days.

**Conditions**

- Ledger Health Monitor `enable_health_monitor` and `general_and_payment_ledger_mismatch` are both enabled.
- If both checks are enabled the debit-credit check runs first. The runner has no exception handler to continue after its failure.

**Settings**

- Ledger Health Monitor `general_and_payment_ledger_mismatch` enables comparison.

**Edge cases**

- A zero lookback selects today only. A negative lookback scans the same dates as its positive counterpart. Disabling this check leaves its findings alone.

**Formula**

Inclusive start = today − absolute value of `monitor_for_last_x_days` in days. Inclusive end = today.

**Evidence** [utils.py L2821–2830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2830) `run_ledger_health_checks`; [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [hooks.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L569) `<module>`; [hooks.py L591–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L591-L591) `<module>`; [ledger_health_monitor.json L16–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L16-L47) `<module>`; [utils.py L2832–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2832-L2836) `run_ledger_health_checks`

**Tests cited** `TestLedgerHealth.test_gl_and_pl_mismatch`, `TestLedgerHealth.test_gl_and_pl_mismatch_in_account_currency`

---

<a id="e-acc-gl-288"></a>

### E-ACC-GL-288 · Collect health exceptions

`report` · trigger `scheduler:daily_maintenance via run_ledger_health_checks` · applies to Ledger Health Monitor, Ledger Health · confidence high

Load the named Report once, even with an empty company list. Execute its script for each configured company in sequence and take the second result component as data. The supplied filters are applied after the company so a supplied company key would override that iteration’s company. Union the source voucher type and number pairs across all rows and companies. An empty list or no reported rows yields an empty set.

**Conditions**

- The master switch and corresponding mismatch check must be enabled. Each company row, including a duplicate, produces one execution.

**Porting notes**

- The set discards company, account, party and repeated findings. A report exception propagates before that check’s maintenance. Standard nonsnapshot scripts receive a filter mapping. Frappe caches successful execution time and, unless already prepared or automation is disabled, starts a 15-second timer that can enable prepared reporting and commit it separately. The timer is cancelled on exit.

**Evidence** [utils.py L2847–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2847-L2854) `get_vouchers_reported_by`; [utils.py L2821–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2844) `run_ledger_health_checks`; [report.py L199–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L199-L229) `Report.execute_script_report`; [report.py L239–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L239-L241) `Report.execute_module`; [report.py L545–550](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L545-L550) `enable_prepared_report`

---

<a id="e-acc-gl-289"></a>

### E-ACC-GL-289 · Maintain health findings

`state` · trigger `scheduler:daily_maintenance via run_ledger_health_checks` · applies to Ledger Health Monitor, Ledger Health · confidence high

For each enabled check, maintain Ledger Health by voucher type and number using that check’s flag and the shared run timestamp. With monitoring enabled, scan configured companies from today minus the absolute lookback through today. Voucher-wise Balance uses `from_date` and `to_date` for `debit_credit_mismatch`. General and Payment Ledger Comparison independently uses `period_start_date` and `period_end_date` for `general_and_payment_ledger_mismatch`. A disabled check makes no maintenance call.

**Conditions**

- Ledger Health Monitor `enable_health_monitor` and the respective check must be enabled. Only existing rows flagged for that check participate.
- Removing an unreported pair requires a matching GL pair within the inclusive scan. Empty candidates or no companies supply no such matches.

**Steps**

1. Read all findings for this flag in ascending name order. For each reported pair retain the first name and mark all duplicates stale. Group every other name by unreported pair.
2. For unreported pairs, select distinct GL type and number for candidate numbers, configured companies and posting window, including cancelled entries. Intersect the returned pairs with the candidates. Mark all records for matches stale and preserve all others.
3. Delete stale names in bulk if any. Update only `checked_on` for retained names if any. For each reported pair with no retained name create and save a document with the pair, the current flag set to one and the same check time.

**Settings**

- Ledger Health Monitor `monitor_for_last_x_days` sets the lookback. The two mismatch switches select independent sets of flagged records.

**Evidence** [utils.py L2832–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2832-L2844) `run_ledger_health_checks`; [ledger_health.py L28–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L28-L43) `update_ledger_health`; [ledger_health.py L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L46-L59) `get_kept_and_stale_ledger_health`; [ledger_health.py L62–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L62-L77) `get_vouchers_in_scan`; [utils.py L2821–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2831) `run_ledger_health_checks`; [utils.py L2847–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2847-L2854) `get_vouchers_reported_by`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`

**Tests cited** `TestLedgerHealth.test_mismatch_recorded_once_and_cleared_after_fix`, `TestLedgerHealth.test_mismatch_outside_monitored_days_is_kept`, `TestLedgerHealth.test_mismatch_kept_when_no_company_is_monitored`, `TestLedgerHealth.test_duplicate_records_collapse_to_oldest`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-290"></a>

### E-ACC-GL-290 · Voucher balance exceptions

`report` · trigger `report:Voucher-wise Balance or scheduler:daily_maintenance via get_vouchers_reported_by` · applies to Ledger Health Monitor, Ledger Health · confidence high

Validate the date range and require company access. Group live GL rows by voucher type and number for that company. Apply any exact voucher type and inclusive posting bounds. Output type, number, total debit and total credit only where the two company totals differ, with no tolerance. Reject a start datetime strictly later than the end when both exist. Equal endpoints are valid. Require Company select permission and membership in any nonempty list of allowed companies applicable to Company itself. Do not check its linked records.

**Conditions**

- The company matches, `is_cancelled` equals 0, optional filters pass and total debit differs from total credit.
- Comparison requires both endpoints. A nonempty company permission list restricts selection.

**Refused when**

- If both dates exist and the start is later, the report refuses the range and asks for chronological dates.
- A falsy company stops the report and the user must supply a company.
- Without Company select permission or when the company falls outside a nonempty applicable list, the user is told access to that company is denied.

**Edge cases**

- The query specifies neither ordering nor a row limit. Equal debit and credit sums are omitted.

**Formula**

Compare the sum of `debit` with the sum of `credit` for each voucher pair.

**Evidence** [utils.py L2832–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2832-L2836) `run_ledger_health_checks`; [voucher_wise_balance.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L12-L21) `execute`; [voucher_wise_balance.py L24–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L24-L54) `get_columns`; [voucher_wise_balance.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L57-L71) `get_data`; [voucher_wise_balance.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L74-L82) `apply_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`

**Tests cited** `TestLedgerHealth.test_debit_credit_mismatch`

---

<a id="e-acc-gl-291"></a>

### E-ACC-GL-291 · Comparison report totals

`report` · trigger `report:General and Payment Ledger Comparison or scheduler:daily_maintenance via get_vouchers_reported_by` · applies to Ledger Health Monitor, Ledger Health · confidence high

Reject a reversed period only when both endpoints exist. Load the company’s Receivable and Payable account names without list permissions, group or disabled filters. A nonempty account selection replaces both lists using a name lookup without company restriction, treating every nonreceivable match as payable. For each nonempty list group live GL and linked payment rows by company, account, source type and number, party type and name, and opposing type and number. For GL only, substitute the corresponding source component for each null or empty opposing component. Before comparing totals, combine unmatched payment allocations under an existing GL self-reference, round subsequent additions in both currencies to nine places and retain differences only for readable types and list-visible parties.

**Conditions**

- Both ledgers must match company and account list. Require `is_cancelled` equal to zero for GL and `delinked` equal to zero for payment rows.
- Each truthy voucher number, party type and party independently restricts both ledgers by equality. Apply each provided posting bound inclusively. Equal endpoints pass.
- Folding requires an absent exact GL key and a present self-reference key as in [E-ACC-GL-292](/kb/rules/e-acc-gl-3/#e-acc-gl-292).

**Refused when**

- When the start datetime exceeds the end the user must correct the range before comparison.

**Formula**

For each currency, receivable GL balance = sum of debits − sum of credits. Payable GL balance reverses that subtraction. Each payment balance = sum of its signed amount column before allocation folding.

**Evidence** [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [general_and_payment_ledger_comparison.py L25–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L25-L46) `General_Payment_Ledger_Comparison.get_accounts`; [general_and_payment_ledger_comparison.py L61–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L61-L128) `General_Payment_Ledger_Comparison.get_gle`; [general_and_payment_ledger_comparison.py L130–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L130-L182) `General_Payment_Ledger_Comparison.get_ple`; [general_and_payment_ledger_comparison.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L48-L59) `General_Payment_Ledger_Comparison.generate_filters`; [general_and_payment_ledger_comparison.py L419–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L419-L427) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [general_and_payment_ledger_comparison.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L12-L12) `<module>`; [general_and_payment_ledger_comparison.py L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L184-L208) `General_Payment_Ledger_Comparison.compare`; [general_and_payment_ledger_comparison.py L210–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L210-L227) `General_Payment_Ledger_Comparison.fold_reconciled_allocations`; [general_and_payment_ledger_comparison.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L229-L233) `General_Payment_Ledger_Comparison.remove_restricted_parties`; [general_and_payment_ledger_comparison.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L406-L416) `General_Payment_Ledger_Comparison.run`; [general_and_payment_ledger_comparison.py L235–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L235-L246) `General_Payment_Ledger_Comparison.get_permitted_parties`

**Tests cited** `TestGeneralAndPaymentLedger.test_01_basic_report_functionality`, `TestGeneralAndPaymentLedger.test_payment_reconciled_to_invoice_is_not_reported`, `TestLedgerHealth.test_gl_and_pl_mismatch_in_account_currency`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-292"></a>

### E-ACC-GL-292 · Comparison exceptions and access

`report` · trigger `report:General and Payment Ledger Comparison or scheduler:daily_maintenance via get_vouchers_reported_by` · applies to Ledger Health Monitor, Ledger Health · confidence high

When a payment key is absent from GL but its self-referenced equivalent exists there, fold the amounts under that equivalent. Round each subsequent addition to 9 places. Compare full tuples as sets and combine unmatched balances by the eight identity fields. Keep only readable party types and list-visible party names. Return the identity, account currency and both ledgers' company and account balances. Payment-only keys start with zero GL amounts and GL-only keys may lack payment amounts.

**Conditions**

- Folding requires an absent exact key and present self key. Exact matches disappear and restricted parties are removed.

**Steps**

1. Take separate set unions across account classifications for GL and payment tuples. Preserve exact GL keys. For a missing key try replacing both opposing components with the source pair. Keep the original key if that candidate also fails.
2. Keep the first amount pair without additional rounding. For each later amount pair under the same key, add and round each currency independently. Subtract the resulting sets both ways, comparing identities and both balances exactly.
3. Index unmatched GL tuples first and overlay unmatched payment values by identity. Group candidate parties by type. Skip missing or unreadable types and use a permission-aware name list restricted to the candidate names for each other type.
4. Fetch stored currencies once for distinct remaining accounts, skipping the lookup for no accounts. Emit one row per remaining key without an explicit result sort.

**Edge cases**

- A payment-only difference gets zero in both GL columns. A GL-only difference has no assigned payment values. The currency lookup indexes by account without a fallback.

**Evidence** [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [general_and_payment_ledger_comparison.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L12-L12) `<module>`; [general_and_payment_ledger_comparison.py L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L184-L208) `General_Payment_Ledger_Comparison.compare`; [general_and_payment_ledger_comparison.py L210–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L210-L227) `General_Payment_Ledger_Comparison.fold_reconciled_allocations`; [general_and_payment_ledger_comparison.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L229-L233) `General_Payment_Ledger_Comparison.remove_restricted_parties`; [general_and_payment_ledger_comparison.py L248–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L248-L258) `General_Payment_Ledger_Comparison.get_account_currencies`; [general_and_payment_ledger_comparison.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L406-L416) `General_Payment_Ledger_Comparison.run`; [general_and_payment_ledger_comparison.py L284–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L284-L404) `General_Payment_Ledger_Comparison.get_columns`; [general_and_payment_ledger_comparison.py L235–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L235-L246) `General_Payment_Ledger_Comparison.get_permitted_parties`; [general_and_payment_ledger_comparison.py L260–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L260-L282) `General_Payment_Ledger_Comparison.generate_data`

**Tests cited** `TestGeneralAndPaymentLedger.test_01_basic_report_functionality`, `TestGeneralAndPaymentLedger.test_rows_limited_to_permitted_parties`, `TestGeneralAndPaymentLedger.test_payment_reconciled_to_invoice_is_not_reported`, `TestGeneralAndPaymentLedger.test_account_currencies_fetched_in_one_query`

---

<a id="e-acc-gl-293"></a>

### E-ACC-GL-293 · Register reconciliation schedule

`automation` · trigger `called-by:AccountsSettings.validate_and_sync_auto_reconcile_config during validate, sync_auto_reconcile_config.execute and restore_auto_reconciliation_job.execute patches` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

During Accounts Settings validation, check a changed reconciliation interval even when automation is off. When enabled, synchronize on every save, including unchanged intervals. The synchronization helper uses 15 minutes when called without an argument. An explicitly falsy argument tries the stored interval and then 15. Lock the DocType record for Scheduler Event for update, then find one event by Process Payment Reconciliation and the exact `trigger_reconciliation_for_queued_docs` method. Reuse its name or insert the missing event with permissions bypassed.

**Conditions**

- A changed interval must convert to an integer strictly above zero and below 60. The settings path requires `auto_reconcile_payments` for synchronization. Insert only on a missing match.
- The original setup patch can call the helper regardless of the automation switch. The later repair patch requires it.

**Steps**

1. Treat a missing previous record as a change. For range checks try integer conversion, then conversion through a float, using zero on failure. The caller passes the field itself to synchronization.
2. The setup patch writes an interval of 15 and queue size of 5. If forced Scheduler Event reload succeeds it saves any missing event and synchronizes with 15. The repair patch passes the stored interval when enabled.
3. After the optional synchronization the settings validator separately checks a changed queue size, including when automatic reconciliation is disabled.

**Settings**

- Accounts Settings `auto_reconcile_payments` defaults off and `auto_reconciliation_job_trigger` defaults to 15 minutes. The synchronization helper does not independently enforce the interval range.

**Refused when**

- If a changed interval converts outside 1 through 59 minutes, refuse the save and identify the permitted range.
- If a changed queue size converts outside 5 through 100 inclusive, refuse the save and give those limits.

**Porting notes**

- The type lock serializes concurrent registrations.

**Evidence** [utils.py L2857–2874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2874) `sync_auto_reconcile_config`; [accounts_settings.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L188-L194) `AccountsSettings.validate_and_sync_auto_reconcile_config`; [accounts_settings.json L415–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L415-L420) `<module>`; [accounts_settings.json L517–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L517-L523) `<module>`; [accounts_settings.py L161–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L161-L165) `AccountsSettings.validate`; [accounts_settings.py L196–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L196-L198) `AccountsSettings.validate_and_sync_auto_reconcile_config`; [document.py L954–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L973) `Document.has_value_changed`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [sync_auto_reconcile_config.py L6–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/sync_auto_reconcile_config.py#L6-L27) `execute`; [restore_auto_reconciliation_job.py L6–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/restore_auto_reconciliation_job.py#L6-L10) `execute`

**Tests cited** `TestAccountsSettings.test_enabling_auto_reconciliation_restores_missing_scheduled_job`, `TestAccountsSettings.test_changing_interval_restores_missing_scheduler_event`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-294"></a>

### E-ACC-GL-294 · Upsert reconciliation job

`automation` · trigger `called-by:AccountsSettings.validate_and_sync_auto_reconcile_config during validate, sync_auto_reconcile_config.execute and restore_auto_reconciliation_job.execute patches` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

Look up a single Scheduled Job Type by the full queued reconciliation method alone. Load and save that job if found, otherwise insert one with the method. In both cases bypass permissions, attach the event from [E-ACC-GL-293](/kb/rules/e-acc-gl-3/#e-acc-gl-293), select Cron frequency, turn on logging and clear the stopped flag. Set the minute field to start at zero and step by the resolved interval, with every other field unrestricted. Disabling automation does not stop an existing job here. The scheduled worker checks the switch again under [E-ACC-GL-373](/kb/rules/e-acc-gl-4/#e-acc-gl-373).

**Conditions**

- Synchronization was invoked through an enabled settings save, setup patch or enabled repair patch. Job existence determines save versus insert.

**Refused when**

- A Cron job without a format is rejected with a request to supply one.
- A format rejected by the cron parser prevents saving and the offending expression is identified.

**Edge cases**

- This routine does not stop a job when automation is disabled.

**Porting notes**

- The database uniqueness constraint spans frequency, expression and method. The method-only lookup does not consolidate pre-existing duplicate methods.

**Evidence** [utils.py L2863–2865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2863-L2865) `sync_auto_reconcile_config`; [utils.py L2875–2900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2875-L2900) `sync_auto_reconcile_config`; [process_payment_reconciliation.py L194–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L207) `trigger_reconciliation_for_queued_docs`; [scheduled_job_type.py L55–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L55-L69) `ScheduledJobType.validate`; [scheduled_job_type.py L318–321](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L318-L321) `on_doctype_update`; [sync_auto_reconcile_config.py L6–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/sync_auto_reconcile_config.py#L6-L27) `execute`; [restore_auto_reconciliation_job.py L6–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/restore_auto_reconciliation_job.py#L6-L10) `execute`; [accounts_settings.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L193-L194) `AccountsSettings.validate_and_sync_auto_reconcile_config`

**Tests cited** `TestAccountsSettings.test_enabling_auto_reconciliation_restores_missing_scheduled_job`, `TestAccountsSettings.test_changing_interval_restores_missing_scheduler_event`, `TestAccountsSettings.test_saving_auto_reconciliation_repairs_existing_job_without_duplicates`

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

`permission` · trigger `called-by:ReceivablePayableReport.prepare_ple_query, Payment Period Based On Invoice Date get_conditions and get_paid_invoice_entries, HRMS ShiftAssignmentTool.get_employees_for_assigning_shift and get_shift_requests, get_attendance_records, get_base_attendance_query` · applies to all transactions · confidence high

For the supplied user or session user, obtain structured permission lists under [E-ACC-GL-487](/kb/rules/e-acc-gl-4/#e-acc-gl-487) and group eligible links as in [E-ACC-GL-295](/kb/rules/e-acc-gl-3/#e-acc-gl-295). For each option in each filter, start with document-name membership only if the option equals the queried type. Replace that condition for each mapped link in metadata order, testing membership and, outside strict mode, also accepting a null or empty link. Append only the final condition for that option. With no matching link or name omit that option, and with no filters return an empty list.

**Conditions**

- The name condition requires a same-type option. An eligible link overwrites it, including a self-link. The blank exception applies to link tests only.
- The receivable and payable reports apply these restrictions to payment rows. The payment-period report also checks submitted paid purchases or point-of-sale sales with nonzero net payment. HRMS applies the criteria to Employee in both shift tool branches and Attendance in both attendance reports.

**Settings**

- System Settings `apply_strict_user_permissions` defaults off. Enabling it removes the blank-link exception.

**Edge cases**

- A later field overwrites earlier fields and any same-type name condition.

**Porting notes**

- Consumers combine criteria conjunctively. Multiple links to the same type do not all receive tests. Only the last contributes.

**Evidence** [utils.py L2914–2941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2941) `build_qb_match_conditions`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`; [query.py L1650–1657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1650-L1657) `Engine.get_doctype_link_fields`; [query.py L1851–1888](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1851-L1888) `Engine.build_match_conditions`; [system_settings.json L262–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L262-L268) `<module>`; [accounts_receivable.py L913–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L913-L914) `ReceivablePayableReport.prepare_ple_query`; [payment_period_based_on_invoice_date.py L149–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L149-L179) `get_conditions`; [payment_period_based_on_invoice_date.py L210–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L210-L230) `get_paid_invoice_entries`; [shift_assignment_tool.py L19–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L19-L37) `ShiftAssignmentTool.get_employees`; [shift_assignment_tool.py L71–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L71-L71) `ShiftAssignmentTool.get_employees_for_assigning_shift`; [shift_assignment_tool.py L104–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L104-L104) `ShiftAssignmentTool.get_shift_requests`; [monthly_attendance_sheet.py L346–346](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L346-L346) `get_attendance_records`; [shift_attendance.py L291–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L291-L291) `get_base_attendance_query`; [query.py L294–318](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L294-L318) `Engine.get_query`; [utils.py L2903–2911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2903-L2911) `get_link_fields_grouped_by_option`

**Tests cited** `TestEmployee.test_employee_user_permission`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-297"></a>

### E-ACC-GL-297 · Refresh a linked subscription

`state` · trigger `called-by:update_subscription_on_invoice_update, SalesInvoice.refresh_subscription_status, PurchaseInvoice.refresh_subscription_status` · applies to Subscription, Sales Invoice, Purchase Invoice · confidence high

The standalone invoice-update helper and both invoice controllers check for a populated `subscription` link. Without it they leave subscriptions alone. With a link, load the Subscription by name, recompute status without a supplied posting date and save with permissions bypassed, even when the status did not change or was already Cancelled. The standalone helper ignores its optional method argument.

**Conditions**

- A truthy invoice link is required by each wrapper. The shared name-based refresh has no equivalent guard or local exception handler.

**Porting notes**

- The standalone helper has a direct test call. No event registration for it appears in the pinned hooks. Payment events call the invoice methods as described in [E-ACC-GL-315](/kb/rules/e-acc-gl-3/#e-acc-gl-315).

**Evidence** [utils.py L2948–2950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2948-L2950) `update_subscription_on_invoice_update`; [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [sales_invoice.py L962–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L962-L964) `SalesInvoice.refresh_subscription_status`; [purchase_invoice.py L1044–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1044-L1046) `PurchaseInvoice.refresh_subscription_status`; [subscription.py L253–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L262) `Subscription.set_subscription_status`

**Tests cited** `TestSubscription.test_invoice_update_hook_refreshes_subscription_status`, `TestSubscription.test_cancelled_subscription_stays_cancelled_after_payment_and_reprocess`

---

<a id="e-acc-gl-298"></a>

### E-ACC-GL-298 · Monetary field precision

`defaulting` · trigger `called-by:repost_gle_for_stock_vouchers via get_field_precision` · applies to GL Entry, Payment Ledger Entry · confidence high

Honor a truthy field precision first. Otherwise for currency fields use configured currency precision including zero, then decimal places from the number format. Use a currency-specific format only if enabled and available for the supplied or resolved field currency. Other fields default to integer float precision or three places when falsy. For the repost comparison no document or currency is supplied, so field options cannot resolve a currency. The base format comes from the current language, falling back to the database default then two decimal places. The repost caller substitutes two places for any falsy precision, including a configured zero.

**Conditions**

- Format lookup requires no explicit field or currency precision. Currency-specific formatting must be enabled and a format must exist.

**Settings**

- System Settings `use_number_format_from_currency` enables the currency override. Defaults `currency_precision` and `float_precision` control the earlier choices. The currency format override defaults off.

**Evidence** [utils.py L1820–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1820-L1820) `repost_gle_for_stock_vouchers`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [meta.py L888–896](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L888-L896) `get_field_currency`; [locale.py L5–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L5-L12) `get_number_format`; [locale.py L42–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L42-L52) `get_locale_value`; [system_settings.json L730–735](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L730-L735) `<module>`

---

<a id="e-acc-gl-299"></a>

### E-ACC-GL-299 · Float conversion and rounding mode

`calculation` · trigger `called-by:flt during allocation, merging, normalization, budget comparison and imbalance calculations` · applies to GL Entry, all transactions · confidence high

Return zero immediately for null, even with an invalid rounding method. For other inputs start with the supplied value and remove commas from text before converting to floating point. Only a non-null precision triggers rounding, including precision zero. Prefer an explicit rounding method, then the system setting and finally legacy banker's rounding. Conversion and rounding exceptions other than an invalid method yield zero. An invalid rounding method propagates as an error. Before selecting a method, convert precision to an integer, truncating toward zero and retrying through a float and defaulting to zero if both attempts fail.

**Conditions**

- Null input exits immediately. Only a non-null precision triggers rounding. Without an explicit or configured method use legacy mode.

**Settings**

- System Settings `rounding_method` selects legacy banker's, banker's or commercial rounding.

**Refused when**

- An unrecognized method stops conversion with the unknown method identified.

**Formula**

Converted value = float of cleaned input, rounded at the requested precision when supplied.

**Evidence** [general_ledger.py L549–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L549-L551) `get_debit_credit_difference`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [general_ledger.py L232–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L232-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L270–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L270-L278) `split_gl_entry_by_cost_center_allocation`; [general_ledger.py L325–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L325-L339) `merge_similar_entries`; [general_ledger.py L351–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L351-L359) `merge_similar_entries`; [general_ledger.py L408–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L408-L412) `toggle_debit_credit_if_negative`; [budget.py L615–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L615-L617) `compare_expense_with_budget`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

### E-ACC-GL-303 · Exclude party details from automatic header mapping

`integration` · trigger `called-by:get_mapped_doc` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

When mapping a Sales Order to a Purchase Order, or mapping intercompany orders, invoices or delivery and receipt documents, the mapper excludes the shared header fields in `CROSS_PARTY_FIELD_NO_MAP`. Tax exclusions are `tax_category`, `tax_id`, `tax_withholding_category` and `taxes_and_charges`. Contact exclusions are `contact_person`, `contact_display`, `contact_mobile` and `contact_email`. The remaining exclusions are `address_display`, `shipping_address`, `dispatch_address`, `payment_terms_template` and `language`. In either direction between Delivery Note and Purchase Receipt, intercompany mapping also excludes `set_warehouse`. In either direction between Sales Order and Purchase Order or Sales Invoice and Purchase Invoice, intercompany mapping additionally excludes both `set_warehouse` and `cost_center`.

**Conditions**

- The header mapping must include the shared exclusions in `field_no_map` and the source must have `docstatus` equal to 1.

**Refused when**

- If source status differs from 1, the mapper refuses the transfer and identifies the failed status condition.

**Edge cases**

- The ordinary Sales Order to Purchase Order header uses the shared list alone. Exclusion prevents same-name copying, inferred links and automatic linked-field fetching. It does not clear existing values or prevent explicit field mappings or later postprocessing.

**Evidence** [party.py L56–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L56-L70) `<module>`; [sales_order.py L2103–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2103-L2112) `make_purchase_order`; [sales_invoice.py L3440–3455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3440-L3455) `make_inter_company_transaction`; [delivery_note.py L2070–2077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2070-L2077) `make_inter_company_transaction`; [sales_invoice.py L3253–3270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3253-L3270) `make_inter_company_transaction`; [delivery_note.py L1920–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1920-L1929) `make_inter_company_transaction`; [delivery_note.py L2093–2096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2093-L2096) `make_inter_company_transaction`; [mapper.py L178–189](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L178-L189) `map_doc`; [mapper.py L192–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L243) `map_fields`; [mapper.py L246–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L246-L265) `map_fetch_fields`

---

<a id="e-acc-gl-305"></a>

### E-ACC-GL-305 · Reporting exchange inputs

`validation` · trigger `validate` · applies to GL Entry · confidence high

For reporting conversion return no rate if either currency is absent. Both populated currencies must be strings naming existing currencies. Equal validated currencies give a unit rate without a date lookup. Otherwise normalize the transaction date before selecting a rate. When both dates are absent the date helper supplies today. Strip the time from a datetime and preserve a date. Invalid sentinel strings or unsupported truthy input yield no date. Try ISO parsing before general date parsing and use a normalized ISO date for rate selection.

**Conditions**

- The company has a reporting currency.
- Both currencies are populated for registry checks. Unequal currencies require a date.

**Refused when**

- A nonstring or unknown currency blocks conversion and identifies the invalid input.
- A missing date after normalization stops rate selection and reports an invalid transaction date.
- An unparseable date string blocks the lookup with a warning identifying the invalid date.

**Evidence** [utils.py L101–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L115) `get_exchange_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [data.py L128–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L128-L147) `getdate`; [data.py L111–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L111-L116) `is_invalid_date_string`

---

<a id="e-acc-gl-306"></a>

### E-ACC-GL-306 · Historical exchange priority

`defaulting` · trigger `validate` · applies to GL Entry · confidence high

For reporting, search direct Currency Exchange records no later than the key date with no buying or selling filter. Unless stale rates are enabled also require a date strictly later than the key date minus the configured days. Choose the latest date then descending name. Return a non-null direct rate even when zero. Only on absence try the reciprocal of a truthy reverse rate under the same date bounds. Stale rates are allowed by default. The configured age defaults to one day when that allowance is disabled. Take one record per direction. Its rate is converted to a float, so an empty or unconvertible direct value becomes zero and prevents all fallback. A negative stored rate is not rejected here.

**Conditions**

- The company has a reporting currency.
- Currencies differ. Reverse lookup requires no direct result.

**Settings**

- Accounts Settings `allow_stale` removes the lower bound determined by `stale_days`.

**Evidence** [utils.py L117–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L134) `get_exchange_rate`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [accounts_settings.json L202–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L202-L215) `<module>`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestCurrencyExchange.test_reverse_record_is_used_when_no_direct_record`, `TestCurrencyExchange.test_direct_record_wins_over_reverse_record`, `TestCurrencyExchange.test_exchange_rate_strict`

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

**Steps**

1. Key the cache by the original directed currencies and normalized date even when the provider uses peg bases. A truthy hit bypasses the user check.
2. On a miss, require the cached user type of the session user to be System User. Format query parameter values with unescaped substitutions and the endpoint with encoded substitutions. Later duplicate parameter keys replace earlier ones.
3. Cache the raw validated provider rate before applying peg ratios. Only provider responses have a separate boolean rejection. After adjusting ratios return the float without another positivity check.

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

**Evidence** [utils.py L146–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L146-L210) `get_exchange_rate`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`; [utils.py L124–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L124-L144) `get_exchange_rate`; [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`; [gl_entry.py L307–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L307-L316) `GLEntry.set_amount_in_reporting_currency`; [utils.py L7–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L7-L11) `<module>`; [permissions.py L933–934](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L933-L934) `is_system_user`

**Tests cited** `TestCurrencyExchange.test_no_record_in_either_direction`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-309"></a>

### E-ACC-GL-309 · Invoice metadata on recognition

`defaulting` · trigger `called-by:deferred_revenue.make_gl_entries.post via AccountsController.get_gl_dict` · applies to Sales Invoice, Purchase Invoice · confidence high

Use the supplied posting date or invoice posting date to resolve the company's fiscal year. Seed company, fiscal year, source type and name, remarks or alternate remark, zero monetary sides, opening flag default No, empty party pair, project, netting flag, detail and subtype. Apply regional then application fields. For each dimension prefer a populated item value to the invoice value and skip lists or mappings. Overlay the explicit recognition line last. With a date the lookup returns only the first covering year under [E-ACC-GL-395](/kb/rules/e-acc-gl-4/#e-acc-gl-395). The first populated subtype hook wins, otherwise a sales return becomes Credit Note, a sales debit note or purchase return becomes Debit Note and ordinary invoices keep their type. Lending copies a populated value date or falls back to a populated demand date on these invoices.

**Conditions**

- Direct deferred entries are being built. Item overrides require truthy values.

**Steps**

1. Start the company and account debit and credit sides at zero. Set both party fields to null. The direct builder supplies no netting flag.
2. Resolve indirect fields using the invoice company for the regional lookup in [E-ACC-GL-397](/kb/rules/e-acc-gl-4/#e-acc-gl-397). Apply app callbacks in registration order, then enabled accounting dimensions, then explicit recognition values.

**Refused when**

- Multiple returned fiscal years prevent line construction and request company-specific year configuration.
- If no eligible year covers the posting date, the lookup reports the date and company and aborts line construction.

**Evidence** [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries.post`; [accounts_controller.py L1688–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1741) `AccountsController.get_gl_dict`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [accounts_controller.py L1792–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1792-L1819) `AccountsController.get_voucher_subtype`; [accounts_controller.py L5566–5568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5566-L5568) `update_gl_dict_with_app_based_fields`; [hooks.py L294–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L294-L294) `<module>`; [gl_entry.py L1–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/gl_entry.py#L1-L9) `update_value_date_in_gl_dict`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

---

<a id="e-acc-gl-310"></a>

### E-ACC-GL-310 · Direct recognition currency

`validation` · trigger `called-by:deferred_revenue.make_gl_entries.post via AccountsController.get_gl_dict` · applies to Sales Invoice, Purchase Invoice · confidence high

Resolve a missing account currency from the account. Sales invoices check it against company and populated invoice currencies, while purchase invoices skip that particular validation. Both require a conversion rate for foreign accounts. Keep supplied nonzero account sides. For a nonzero base side missing its account amount, copy base in company currency or divide by the rate and round to two decimal places. Neither invoice type obtains transaction currency fields in this shared builder branch.

**Conditions**

- An account is present. Foreign conversion requires a truthy rate and fallback calculation requires a nonzero base side and falsy corresponding account side.

**Refused when**

- A sales account currency outside the permitted set is rejected with the account and allowed currencies.
- A foreign account without a conversion rate is refused with its identity and currency.

**Evidence** [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries.post`; [accounts_controller.py L1743–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1790) `AccountsController.get_gl_dict`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-311"></a>

### E-ACC-GL-311 · Cancellation unlink gate

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry · confidence high

First remove bank transaction links. Only for invoices, cancel every submitted, system-generated journal whose header references this invoice by type and name and whose subtype is Credit Note for sales or Debit Note for purchases. Then run exchange journal cancellation for invoices, payments and journals, followed by the invoice-only common party check. Finally unlink payment references if the invoice unlink switch is enabled. This switch defaults on and disabling it leaves the earlier cleanup in place.

**Conditions**

- The transaction is Sales Invoice, Purchase Invoice, Payment Entry or Journal Entry. Unlinking requires `unlink_payment_on_cancellation_of_invoice`.
- Note cancellation requires the matching invoice and subtype. Common party cleanup requires the setting and party link in [E-ACC-GL-208](/kb/rules/e-acc-gl-2/#e-acc-gl-208).

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` enables automatic reference removal.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [accounts_controller.py L2422–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2430) `AccountsController.on_cancel`; [accounts_settings.json L153–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L153-L159) `<module>`; [accounts_controller.py L2410–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2421) `AccountsController.on_cancel`; [accounts_controller.py L2392–2408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2392-L2408) `AccountsController.cancel_system_generated_credit_debit_notes`; [utils.py L949–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L949-L958) `cancel_common_party_journal`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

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

The accounting controller refuses deletion of a cancelled transaction in immutable mode before any cleanup. For every other combination check payment and accounting repost references first, then remove unreconciliation references, then remove eligible serial and batch data. These actions precede the separate linked ledger deletion switch in [E-ACC-GL-314](/kb/rules/e-acc-gl-3/#e-acc-gl-314).

**Conditions**

- Only document status 2 combined with immutable mode triggers the first refusal. Cancelled repost child rows can block further cleanup even for an otherwise deletable transaction.

**Steps**

1. Check Repost Payment Ledger Items and then Repost Accounting Ledger Items by source voucher type and number. For each table stop on cancelled matches. Otherwise group matches by parent type and name and remove named rows from `repost_vouchers` or `vouchers` respectively.
2. Group Unreconcile Payment Entries by parent for matching reference type and name. Remove those allocations. Save each edited repost and unreconciliation parent bypassing permissions, link checks and update-after-submit validation.
3. Find Unreconcile Payment parents by voucher number alone, cancel submitted ones and delete all matches. Delete nonsubmitted Serial and Batch Bundles by voucher pair, then all batches by reference pair.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off and protects cancelled transactions when enabled.

**Refused when**

- A cancelled transaction cannot be deleted under immutable accounting and the user is told which setting blocks removal.
- If cancelled repost items reference the voucher, stop and identify the linked repost parents to delete first.

**Evidence** [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_controller.py L604–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L620) `AccountsController.on_trash`; [accounts_controller.py L547–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L547-L593) `AccountsController._remove_references_in_repost_doctypes`; [accounts_controller.py L516–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L516-L545) `AccountsController._remove_references_in_unreconcile`; [accounts_controller.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L656) `AccountsController.remove_serial_and_batch_bundle`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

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

`automation` · trigger `on_submit, on_cancel via PaymentEntry.trigger_invoice_update_for_subscriptions` · applies to Payment Entry, Sales Invoice, Purchase Invoice, Subscription · confidence high

On Payment Entry submission or cancellation, finish payment processing and set payment status before refreshing linked subscriptions. Process Sales Invoice first and Purchase Invoice second. For each type with references, fetch all distinct referenced invoice names that have a subscription, without list permission filtering. A failed name query propagates. For each returned name, load the invoice and recheck its link before recalculating and saving the subscription with permissions bypassed. Log an individual load or refresh failure against the invoice and continue.

**Conditions**

- Submission requires a falsy `difference_amount`. Both events must reach the refresh after earlier processing.
- Skip a type with no referenced names. Only references of that invoice type participate, and the subscription link must still be populated when the invoice is loaded.

**Steps**

1. Submission processes withholding first. Cancellation first runs parent cancellation and withholding cancellation.
2. Update payment requests and schedules, post or reverse GL entries, refresh outstanding amounts and review dunnings. Cancellation then delinks advance references and synchronizes schedules.
3. Set payment status and process distinct invoice names per type. The lookup filters only names and populated subscription links. It does not deduplicate subscriptions across invoices.

**Refused when**

- A nonzero payment difference prevents submission and the user must bring the difference to zero.
- A failed invoice-name query interrupts processing and propagates the underlying error. Individual invoice or subscription failures are logged and do not refuse the payment here.

**Porting notes**

- Only the individual document load and method call are inside the exception handler. No explicit order is requested within each type.

**Evidence** [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [payment_entry.py L270–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L270-L276) `PaymentEntry.on_submit`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`; [payment_entry.py L606–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L606-L620) `PaymentEntry.trigger_invoice_update_for_subscriptions`; [sales_invoice.py L962–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L962-L964) `SalesInvoice.refresh_subscription_status`; [purchase_invoice.py L1044–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1044-L1046) `PurchaseInvoice.refresh_subscription_status`; [payment_entry.py L266–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L266-L269) `PaymentEntry.on_submit`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`

**Tests cited** `TestSubscription.test_payment_entry_triggers_subscription_status_update`, `TestSubscription.test_status_updates_immediately_when_invoice_paid`, `TestSubscription.test_cancelled_subscription_stays_cancelled_after_payment_and_reprocess`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-316"></a>

### E-ACC-GL-316 · Normalize tree input

`defaulting` · trigger `api:erpnext.accounts.utils.add_ac and api:erpnext.accounts.utils.add_cc, client:Account and Cost Center tree node creation` · applies to Account, Cost Center · confidence high

Discard the command attribute. Convert the literal lowercase true and false strings on the root flag to booleans. Derive the type-specific parent field from the normalized document type and prefer the generic parent to that field. Assign the result to the type-specific field unless the parent equals the document type itself. The callers overwrite any supplied document type with Account or Cost Center before normalization. The helper indexes `is_root` directly, so omission fails. After normalization a Cost Center parent equal to the company receives a spaced hyphen and the company abbreviation.

**Conditions**

- Only the two recognized strings change `is_root`. The type name acts as the root sentinel.
- The root key must exist. Company suffixing requires Cost Center and exact parent equality with company.

**Steps**

1. Use a truthy argument object or request fields. Account first removes `ignore_permissions` and requires create permission. Force the endpoint type before deriving any parent field.
2. Drop `cmd`, normalize `is_root` and prefix the lowercase type with `parent_`, changing spaces and hyphens to underscores. Prefer a truthy generic parent. If the result equals the type, leave the existing specific field untouched.
3. Apply the Cost Center suffix before populating the new document. Both endpoints retry the generic parent for an empty specific parent and clear `old_parent`.
4. Account forces `freeze_account` to No. A nonzero integer root value clears the parent and bypasses framework mandatory checks. Cost Center has no equivalent root override. Insert the document and return its name.

**Refused when**

- Account creation permission is required before normalization, even for roots.
- An absent root key stops normalization with a missing-key error.
- Normal insertion checks create authority, including for Cost Center.

**Edge cases**

- An unrecognized root string survives normalization. Account conversion tries integer then floating conversion truncated toward zero and otherwise uses zero. A generic type sentinel can reappear through the later parent fallback.

**Evidence** [utils.py L449–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L449-L455) `add_ac`; [utils.py L478–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L478-L484) `add_cc`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`; [utils.py L484–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L484-L487) `add_cc`; [utils.py L445–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L445-L471) `add_ac`; [utils.py L475–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L475-L497) `add_cc`; [account_tree.js L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L143-L143) `<module>`; [cost_center_tree.js L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center_tree.js#L28-L28) `<module>`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [document.py L725–741](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L741) `Document.insert`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-317"></a>

### E-ACC-GL-317 · Address metadata projection

`defaulting` · trigger `called-by:set_address_details from _get_party_details and get_lead_details` · applies to all transactions · confidence high

For the triggering transaction link, find target fields with configured fetch mappings. Use the portion after the first dot in each `fetch_from` as its source field. Initialize every mapped target to null. A truthy linked value triggers one lookup for distinct source fields on the type indicated by the link. Populate mapped targets when found, otherwise retain nulls. Consider only value-bearing fields whose mapping contains a dot and whose prefix matches the link. Billing and shipping or dispatch fetches require a transaction type. The company and purchase address branches follow [E-ACC-GL-124](/kb/rules/e-acc-gl-2/#e-acc-gl-124) and [E-ACC-GL-125](/kb/rules/e-acc-gl-2/#e-acc-gl-125).

**Conditions**

- There must be mapped fields and a populated link to query. No mappings produce an empty update.

**Evidence** [party.py L259–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L259-L263) `set_address_details`; [party.py L289–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L289-L292) `set_address_details`; [party.py L300–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L300-L334) `set_address_details`; [__init__.py L95–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L95-L137) `get_fetch_values`; [meta.py L338–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L338-L349) `Meta.get_fields_to_fetch`; [meta.py L352–358](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L352-L358) `Meta._fields_to_fetch_by_link`; [meta.py L1069–1074](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1069-L1074) `_get_fetch_from_link_fieldname`; [__init__.py L53–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L53-L67) `<module>`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-321"></a>

### E-ACC-GL-321 · Invoice overdue threshold

`calculation` · trigger `called-by:update_voucher_outstanding, update_outstanding_amt, invoice validate, linked return on_submit and on_cancel` · applies to Sales Invoice, Purchase Invoice · confidence high

Use grand total when rounded totals are disabled, otherwise rounded total, taking the base equivalent when party and invoice currencies differ. Round at the selected field precision. Nonpositive rounded outstanding never qualifies as overdue. For POS or missing schedules compare invoice due date strictly before today. Otherwise sum term amounts strictly past due using base amounts when currencies differ. Compare that rounded sum against the rounded paid portion. A missing due date resolves to today and is not past due.

**Conditions**

- Outstanding rounded at invoice precision is positive. Schedule-based testing requires non-POS and populated terms.
- The no-override status path tests overdue only for an existing submitted invoice after ruling out an internal transfer.

**Edge cases**

- Use scheduled payment amounts, not term residuals. Sum before rounding. A zero rounded total does not by itself select grand total.

**Formula**

Overdue when round(total − outstanding, outstanding precision) &lt; round(sum of past-due term amounts, outstanding precision) for scheduled invoices.

**Evidence** [utils.py L2351–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2351-L2372) `update_voucher_outstanding`; [sales_invoice.py L2896–2901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2901) `get_total_in_party_account_currency`; [sales_invoice.py L2904–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2904-L2927) `is_overdue`; [purchase_invoice.py L31–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L31-L32) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [sales_invoice.py L437–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L437-L437) `SalesInvoice.validate`; [purchase_invoice.py L346–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L346-L346) `PurchaseInvoice.validate`; [sales_invoice.py L657–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L657-L658) `SalesInvoice.on_submit`; [sales_invoice.py L814–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L814-L815) `SalesInvoice.on_cancel`; [purchase_invoice.py L1028–1029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1028-L1029) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2153–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2153-L2154) `PurchaseInvoice.on_cancel`; [sales_invoice.py L2844–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2844-L2854) `SalesInvoice.set_status`; [purchase_invoice.py L2324–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2324-L2334) `PurchaseInvoice.set_status`; [gl_entry.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L408-L415) `update_outstanding_amt`

**Tests cited** `TestSalesInvoice.test_payment_statuses`

---

<a id="e-acc-gl-322"></a>

### E-ACC-GL-322 · Invoice status precedence

`state` · trigger `called-by:update_voucher_outstanding, update_outstanding_amt, invoice validate, linked return on_submit and on_cancel` · applies to Sales Invoice, Purchase Invoice · confidence high

New invoices return immediately, assigning Draft only for an amendment. For a submitted invoice choose the first applicable status in order. An internal party representing the billing company gives Internal Transfer, overdue gives Overdue, positive rounded outstanding below total gives Partly Paid and a remaining positive balance due today or later gives Unpaid. Then a nonreturn with a submitted linked return gets Credit Note Issued for sales or Debit Note Issued for purchases. Next use Return for a return, Paid for nonpositive outstanding, otherwise Submitted. Round outstanding at its own precision. Compare with the rounded total, or grand total when rounding is disabled, using the corresponding base field for a different party currency and the selected field’s precision. Overdue requires positive outstanding and a past invoice due date for POS or missing schedules, otherwise rounded paid value below rounded past-due terms as in [E-ACC-GL-321](/kb/rules/e-acc-gl-3/#e-acc-gl-321). Before writing, append the suffix “and Discounted” only to Unpaid, Partly Paid or Overdue on a discounted sale with a submitted linked Disbursed discounting. Persist the document status field when update is requested.

**Conditions**

- A new document exits even when an update is requested. Existing documents enter the ordered status tests only without a truthy status argument. A submitted invoice has `docstatus` equal to 1.
- Internal transfer requires the corresponding internal customer or supplier flag and `represents_company` equal to the invoice company. The note-issued branch requires `is_return` equal to zero and a submitted return pointing to this document. The Return branch requires `is_return` equal to one.
- Only submitted discounted sales with an eligible basic status and a Disbursed link receive the suffix. A missing due date resolves to today.

**Steps**

1. Calculate the rounded outstanding and selected total under [E-ACC-GL-321](/kb/rules/e-acc-gl-3/#e-acc-gl-321) even before testing the optional status argument.
2. Use the stated precedence on submission. Existing documents outside submission and cancellation become Draft when no override is supplied. Apply [E-ACC-GL-323](/kb/rules/e-acc-gl-3/#e-acc-gl-323) before any sales status write.
3. Validation requests no direct write. Both ledger refresh paths and submission or cancellation of a linked return request persistence on the affected invoice. The direct write uses the document’s status and defaults to updating modification time.

**Edge cases**

- For document status 2 the branch assigns Cancelled to a local variable but writes the existing record status attribute.
- A truthy status argument skips selection but is not assigned to the document. The note-issued test has no explicit zero-balance requirement once earlier branches fail.

**Evidence** [utils.py L2367–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2367-L2372) `update_voucher_outstanding`; [gl_entry.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L408-L415) `update_outstanding_amt`; [sales_invoice.py L2838–2870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2838-L2870) `SalesInvoice.set_status`; [sales_invoice.py L2878–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2878-L2882) `SalesInvoice.set_status`; [purchase_invoice.py L2318–2354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2318-L2354) `PurchaseInvoice.set_status`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [sales_invoice.py L2871–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2871-L2876) `SalesInvoice.set_status`; [sales_invoice.py L2896–2901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2901) `get_total_in_party_account_currency`; [sales_invoice.py L2904–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2904-L2927) `is_overdue`; [sales_invoice.py L2930–2951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2930-L2951) `get_discounting_status`; [purchase_invoice.py L31–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L31-L32) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [sales_invoice.py L437–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L437-L437) `SalesInvoice.validate`; [purchase_invoice.py L346–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L346-L346) `PurchaseInvoice.validate`; [sales_invoice.py L657–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L657-L658) `SalesInvoice.on_submit`; [sales_invoice.py L814–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L814-L815) `SalesInvoice.on_cancel`; [purchase_invoice.py L1028–1029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1028-L1029) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2153–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2153-L2154) `PurchaseInvoice.on_cancel`

**Tests cited** `TestSalesInvoice.test_payment_statuses`, `TestSalesInvoice.test_standalone_return_updates_paid_invoice_status`, `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-323"></a>

### E-ACC-GL-323 · Sales discounting status

`state` · trigger `called-by:SalesInvoice.set_status during validate, linked return on_submit or on_cancel, update_voucher_outstanding, update_outstanding_amt` · applies to Sales Invoice · confidence high

For an unpaid, partly paid or overdue Sales Invoice flagged as discounted, search submitted discounting parents linked through invoice children. Among Disbursed and Settled results stop on Disbursed. Append the discount qualifier only when a Disbursed record is found. Otherwise preserve the basic status. The suffix is “and Discounted”. A Settled match alone leaves the status unchanged.

**Conditions**

- Only existing submitted sales without a status override reach this check. The lookup requires `is_discounted` and Unpaid, Partly Paid or Overdue. Only a submitted Disbursed match changes the result.

**Edge cases**

- The join requires the child’s sales invoice and parent identity. No separate child status, sort or limit is supplied. No match returns null, only Settled rows return Settled, and any Disbursed result takes precedence.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [sales_invoice.py L2871–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2871-L2882) `SalesInvoice.set_status`; [sales_invoice.py L2930–2951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2930-L2951) `get_discounting_status`; [sales_invoice.py L437–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L437-L437) `SalesInvoice.validate`; [sales_invoice.py L657–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L657-L658) `SalesInvoice.on_submit`; [sales_invoice.py L814–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L814-L815) `SalesInvoice.on_cancel`; [sales_invoice.py L2838–2853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2838-L2853) `SalesInvoice.set_status`; [gl_entry.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L408-L415) `update_outstanding_amt`

---

<a id="e-acc-gl-324"></a>

### E-ACC-GL-324 · Select dunnings for refresh

`state` · trigger `called-by:update_voucher_outstanding via update_linked_dunnings` · applies to Sales Invoice · confidence high

Only a changed nonreturn Sales Invoice balance triggers review. Find parents of submitted Overdue Payment rows referencing the invoice and stop if none. Collect schedule identifiers from all submitted Overdue Payment rows of those parents and union the original parents with parents of submitted rows sharing those identifiers. There is no separate submission check on Payment Schedule. Recheck submitted Unresolved dunnings on a decrease or submitted Resolved ones on an increase. Pass each current unpaid-overdue result with manual resolution respected. Preserve an unsuperseded resolution without overdue payments, otherwise consider uncovered charges and settling successors and save changed status and successor together with notification.

**Conditions**

- The voucher is Sales Invoice, `is_return` is false and outstanding differs from the previous amount. Linked submitted rows and the direction-specific status must exist.
- Manual resolution is preserved when the dunning is Resolved, lacks a successor and has no unpaid overdue rows.

**Edge cases**

- Expansion is a single pass over the original parents’ submitted overdue rows, with no explicit exclusion of empty schedule keys. The queries bypass list permissions and supply no order or limit. There is no separate invoice submission predicate.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L535–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L562) `update_linked_dunnings`; [dunning.py L724–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L724-L736) `get_related_dunnings`; [utils.py L2351–2365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2351-L2365) `update_voucher_outstanding`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [dunning.py L426–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L426-L444) `Dunning.get_unpaid_overdue_payments`

**Tests cited** `TestDunning.test_dunning_resolution_from_credit_note`, `TestDunning.test_dunning_not_affected_by_standalone_credit_note`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-325"></a>

### E-ACC-GL-325 · Recalculate dunning resolution

`state` · trigger `called-by:update_linked_dunnings via update_voucher_outstanding, update_dunnings_linked_to_payment on payment submit or cancel, update_superseded_dunnings` · applies to Dunning, Sales Invoice, Payment Entry · confidence high

Preserve a resolved dunning without successor when no overdue payments remain and manual resolution is respected. Otherwise check whether unpaid base charges ignoring successors exceed zero. Seek a settled successor only for positive charges without overdue payments. Use Unresolved for overdue payments or uncovered positive charges, otherwise Resolved. Update status and successor with notification only if either changes. Where no successor search is warranted or none qualifies, the new successor is empty. See [E-ACC-GL-375](/kb/rules/e-acc-gl-4/#e-acc-gl-375) through [E-ACC-GL-377](/kb/rules/e-acc-gl-4/#e-acc-gl-377).

**Conditions**

- Invoice refresh respects manual resolution. Payment submission and cancellation start from distinct nonempty deduction dunning references, expand shared schedules and skip nonsubmitted notices. Only indirectly related notices then respect manual resolution.
- The superseded-notice sweep checks submitted Unresolved notices with no unpaid overdue rows and uses the default of no manual protection. A successor search requires positive unpaid charges and no unpaid overdue payments.

**Evidence** [utils.py L2370–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2370-L2372) `update_voucher_outstanding`; [dunning.py L558–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L558-L562) `update_linked_dunnings`; [dunning.py L590–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L590-L613) `set_dunning_status`; [dunning.py L535–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L535-L557) `update_linked_dunnings`; [dunning.py L565–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L565-L580) `update_dunnings_linked_to_payment`; [dunning.py L583–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L583-L587) `update_superseded_dunnings`; [payment_entry.py L278–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L278-L281) `PaymentEntry.update_linked_dunnings`; [payment_entry.py L270–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L270-L276) `PaymentEntry.on_submit`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`

**Tests cited** `TestDunning.test_waived_interest_keeps_a_manually_resolved_dunning_resolved`, `TestDunning.test_dunning_not_resolved_by_payment_of_invoiced_sum_only`

---

<a id="e-acc-gl-326"></a>

### E-ACC-GL-326 · Subscription state after ledger updates

`state` · trigger `called-by:update_subscription_on_invoice_update, SalesInvoice.refresh_subscription_status, PurchaseInvoice.refresh_subscription_status via refresh_subscription_status` · applies to Subscription · confidence high

On refresh, leave Cancelled subscriptions alone. Otherwise choose Trialing through a populated trial end inclusive, then Completed strictly after the end date if no submitted invoice remains unpaid. If the current invoice is unpaid and strictly past its due date, use Grace Period through the due date plus the configured grace days. Strictly beyond that boundary choose Cancelled with today’s `cancelation_date` when cancellation is enabled, otherwise Unpaid with that date cleared. Finally choose Active only if no submitted unpaid invoice exists. When no branch matches retain the current status.

**Conditions**

- Use today because refresh supplies no posting date. Trial requires only an end date. Completion requires an end date and zero submitted invoices with status other than Paid.
- To be overdue the current invoice must exist, have a due date, lack Paid status and be past due. Missing or zero grace gives no extra day.

**Steps**

1. Use Sales Invoice for Customer and Purchase Invoice otherwise. Count submitted linked invoices whose status differs from Paid, regardless of numeric balance.
2. For the current invoice, retrieve one linked name with document status below 2 ordered by `to_date` descending, bypassing list permissions. Load it if present. This can select a draft, and no secondary sort is specified.
3. Apply the ordered state tests. Only the past-grace branch writes or clears the cancellation date.

**Settings**

- Subscription Settings `grace_period` defaults to 1 day and `cancel_after_grace` defaults off. Convert both through integer conversion, retrying via float and falling back to zero.

**Edge cases**

- A negative grace setting does not bypass the prerequisite that the invoice is past due. An unpaid older invoice can prevent completion or activation without being the current invoice.

**Porting notes**

- The current invoice property runs its lookup on access. Status refresh saves even if the calculation returned early.

**Evidence** [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [subscription.py L253–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L274) `Subscription.set_subscription_status`; [subscription.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L280) `Subscription.is_trialling`; [subscription.py L282–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L282-L293) `Subscription.period_has_passed`; [subscription.py L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L295-L302) `Subscription.get_status_for_past_grace_period`; [subscription.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L304-L312) `Subscription.is_past_grace_period`; [subscription.py L314–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L314-L324) `Subscription.current_invoice_is_past_due`; [subscription.py L326–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L326-L328) `Subscription.invoice_document_type`; [subscription.py L707–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L707-L720) `Subscription.get_current_invoice`; [subscription.py L737–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L737-L748) `Subscription.has_outstanding_invoice`; [subscription.py L730–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L730-L735) `Subscription.is_paid`; [subscription.py L700–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L700-L705) `Subscription.current_invoice`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [subscription_settings.json L14–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L14-L26) `<module>`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`

**Tests cited** `TestSubscription.test_subscription_grace_period_boundaries`, `TestSubscription.test_cancelled_subscription_stays_cancelled_after_payment_and_reprocess`, `TestSubscription.test_status_updates_immediately_when_invoice_paid`

---

<a id="e-acc-gl-327"></a>

### E-ACC-GL-327 · Start each recognition interval

`defaulting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

For each enabled invoice item begin without a prior cursor. Resolve start, end and the final-period indicator together on every pass using the requested cutoff or yesterday. Follow [E-ACC-GL-097](/kb/rules/e-acc-gl-1/#e-acc-gl-097) and [E-ACC-GL-098](/kb/rules/e-acc-gl-1/#e-acc-gl-098) for history and caps. A recursive pass supplies its prior cursor when retained.

**Conditions**

- Revenue deferral must be enabled on sales items or expense deferral on purchase items.

**Evidence** [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L442–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L442-L453) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L549–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L549-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L135–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L139) `get_booking_dates`; [deferred_revenue.py L528–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L528-L535) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`

---

<a id="e-acc-gl-328"></a>

### E-ACC-GL-328 · Stop on an empty interval

`validation` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

When either boundary is missing, end recognition for that invoice item before looking up its currency, calculating an amount or posting. The outer loop can still process other enabled items.

**Conditions**

- The interval lookup has returned a falsy start or end.

**Evidence** [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L442–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L442-L453) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L549–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L549-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L192–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L192-L195) `get_booking_dates`; [deferred_revenue.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L455) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`

---

<a id="e-acc-gl-329"></a>

### E-ACC-GL-329 · Choose one recognition currency

`defaulting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

Use the expense account even on sales when populated, otherwise use the income account. An absent account yields no currency. Cache by account and fall back from a missing account currency to its company default. Pass the same result to either calculator and both posting routes.

**Conditions**

- Both booking dates exist.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-gl-330"></a>

### E-ACC-GL-330 · Direct customer reference

`defaulting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice · confidence high

Use the customer of the Sales Invoice as opposing text on both direct recognition lines. The journal route receives no opposing text argument.

**Conditions**

- Both period boundaries exist for the Sales Invoice. The text is passed only for direct posting.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-331"></a>

### E-ACC-GL-331 · Recognition project for Sales Invoice

`defaulting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice · confidence high

Pass the invoice project to both sides of direct and journal recognition for this Sales Invoice. There is no fallback in this selection when that project is empty.

**Conditions**

- Both period boundaries exist for the Sales Invoice.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-332"></a>

### E-ACC-GL-332 · Recognition accounts for Sales Invoice

`posting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice · confidence high

For a Sales Invoice credit the item income account and debit its deferred revenue account on either recognition route. Supply the calculated base and account amounts on the corresponding sides before any sign normalization.

**Conditions**

- Both period boundaries exist for the Sales Invoice. The account amount and base at ledger precision must be nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | deferred revenue | income | Period share in base and account currency. | Process cancellation requests reversal of matching direct entries. See E-ACC-GL-112 for journals. |

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L633–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L668) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`; [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`

**Tests cited** `TestSalesInvoice.test_deferred_revenue`, `TestProcessDeferredAccounting.test_creation_of_ledger_entry_on_submit`

---

<a id="e-acc-gl-333"></a>

### E-ACC-GL-333 · Direct supplier reference

`defaulting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Purchase Invoice · confidence high

Use the supplier of the Purchase Invoice as opposing text on both direct recognition lines. The journal route receives no opposing text argument.

**Conditions**

- Both period boundaries exist for the Purchase Invoice. The text is passed only for direct posting.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`

---

<a id="e-acc-gl-334"></a>

### E-ACC-GL-334 · Recognition project for Purchase Invoice

`defaulting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Purchase Invoice · confidence high

Pass the item project to both sides of direct and journal recognition for this Purchase Invoice. There is no fallback in this selection when that project is empty.

**Conditions**

- Both period boundaries exist for the Purchase Invoice.

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-335"></a>

### E-ACC-GL-335 · Recognition accounts for Purchase Invoice

`posting` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Purchase Invoice · confidence high

For a Purchase Invoice credit the item deferred expense account and debit its expense account on either recognition route. Supply the calculated base and account amounts on the corresponding sides before any sign normalization.

**Conditions**

- Both period boundaries exist for the Purchase Invoice. The account amount and base at ledger precision must be nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expense | deferred expense | Period share in base and account currency. | Process cancellation requests reversal of matching direct entries. See E-ACC-GL-112 for journals. |

**Evidence** [deferred_revenue.py L449–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L493–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L633–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L668) `make_gl_entries`; [deferred_revenue.py L706–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L706-L728) `book_revenue_via_journal_entry`; [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`

**Tests cited** `TestPurchaseInvoice.test_deferred_expense_via_journal_entry`

---

<a id="e-acc-gl-336"></a>

### E-ACC-GL-336 · Dispatch each period to its calculator

`calculation` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

Before testing the basis, count service days from the original service start through service end and booking days from the resolved start through end, both inclusive. Pass both counts, item, invoice, final marker and selected currency even on a final period. Only Months also receives booking dates and uses them instead of the counts. Every other basis uses the daily routine. Both return account amount first, then base, and use [E-ACC-GL-108](/kb/rules/e-acc-gl-1/#e-acc-gl-108) for a final marker even after a cutoff shortens the period.

**Conditions**

- Both dates exist. Only the exact Months setting selects monthly calculation.

**Formula**

Each inclusive count is its end date less its start date plus 1.

**Evidence** [deferred_revenue.py L449–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L455) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L181–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L181-L195) `get_booking_dates`; [deferred_revenue.py L238–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L238-L250) `calculate_monthly_amount`; [deferred_revenue.py L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L263-L276) `calculate_amount`; [deferred_revenue.py L541–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L541-L543) `book_deferred_income_or_expense`; [deferred_revenue.py L463–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L463-L465) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L250–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L250-L250) `calculate_monthly_amount`; [deferred_revenue.py L276–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L276-L276) `calculate_amount`

---

<a id="e-acc-gl-337"></a>

### E-ACC-GL-337 · Adjust the capped monthly allocation

`calculation` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

For a nonfinal Months booking, obtain the capped shares under [E-ACC-GL-106](/kb/rules/e-acc-gl-1/#e-acc-gl-106). Count calendar months touched inclusively and multiply by elapsed service days divided by elapsed days between the outer calendar boundaries. Round this count to one decimal, divide each net by it and round at that net field’s precision. If a share plus prior bookings exceeds net, substitute the unrounded remainder. Reuse base in company currency, otherwise calculate the invoice share independently using prior account bookings. Scale both shares only for a partial period using the rounded fraction below.

**Conditions**

- The basis is Months and the period is nonfinal. Scaling requires a start other than month start or an end other than month end.

**Steps**

1. If either period boundary is incomplete, divide elapsed booking days by elapsed days between the first day of the start month and the last day of the end month. Neither day ratio adds an inclusive day.
2. Round the fraction to one decimal under [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) and multiply both capped amounts by it without further rounding. Leave both amounts unchanged for a complete month.

**Edge cases**

- A single day has zero elapsed days. There is no protection against a zero effective month count.

**Formula**

Each adjusted share equals its capped share times round((end − start) / (last day of end month − first day of start month), 1).

**Evidence** [deferred_revenue.py L466–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L476) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L203–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L203-L237) `calculate_monthly_amount`

**Tests cited** `TestSalesInvoice.test_fixed_deferred_revenue`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-338"></a>

### E-ACC-GL-338 · Carry the recognition source through posting

`integration` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

Pass the working invoice item and process identifier through either posting call. Direct entries store the item name as voucher detail and the process type and name as opposing voucher. The journal stores the process on its header and the invoice type, number and item reference on each child. Only the direct call receives opposing party text.

**Conditions**

- The amount is truthy and base is nonzero at ledger precision. Journal mode selects the journal call, otherwise use direct posting.

**Evidence** [deferred_revenue.py L482–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L522) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L549–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L549-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L633–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L666) `make_gl_entries`; [deferred_revenue.py L700–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L700-L728) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-339"></a>

### E-ACC-GL-339 · Compare the original recognition cutoff

`state` · trigger `called-by:book_deferred_income_or_expense._book_deferred_revenue_or_expense (initial item and recursive periods)` · applies to Sales Invoice, Purchase Invoice · confidence high

Following a skipped zero or a successful posting, recurse only for a nonfinal interval ending strictly before the original cutoff converted to a date. A missing cutoff compares against today even though the interval helper defaults to yesterday. A failed posting ends work on this item.

**Conditions**

- The current interval has dates and posting has not failed. Continuation requires an earlier end and a false final marker.

**Evidence** [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L135–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L137) `get_booking_dates`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L524–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L524-L535) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-340"></a>

### E-ACC-GL-340 · Write every normalized currency pair

`state` · trigger `called-by:process_gl_map and repost_gle_for_stock_vouchers` · applies to GL Entry · confidence high

Write both sides back for each company, account and transaction currency pair even when neither sign correction nor netting applies. Numeric conversion materializes missing sides as zero. Return the original batch with its rows mutated. This also applies before comparing expected rows against existing stock postings. There is no further zero filter in the normalization step.

**Conditions**

- Every row reaching normalization participates regardless of the merge or netting flags.
- Stock repost also normalizes rebuilt expected rows directly for submitted vouchers before comparison.

**Evidence** [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [utils.py L1822–1838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1822-L1838) `repost_gle_for_stock_vouchers`

**Tests cited** `TestJournalEntry.test_toggle_debit_credit_if_negative`, `TestJournalEntry.test_negative_debit_and_credit_with_same_account_head`

---

<a id="e-acc-gl-341"></a>

### E-ACC-GL-341 · Match budgets to expense increases

`validation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Resolve fiscal year from the first posting date without passing company. Fetch all submitted budgets for the first company covering that date inclusively. Key each by normalized dimension field, value and account, expanding tree groups to all inclusive descendants. Later results replace duplicate keys without a specified query order. Group GL rows by each populated accounting dimension, project and cost center with account, including dimensions without a disabled filter. Keep overlapping keys only if the sum of debit less credit is positive after rounding at budget amount precision.

**Conditions**

- The original batch is nonempty, not cancelled, nonclosing and legacy budget mode is off. Only positive rounded increases with matching budget keys proceed.

**Steps**

1. Use the first enabled year containing the date in descending start order, even when it is assigned to another company. Determine Budget amount precision without passing a currency or document under [E-ACC-GL-298](/kb/rules/e-acc-gl-3/#e-acc-gl-298).
2. Lowercase the budget dimension name and replace spaces and hyphens with underscores. For a tree group select nodes whose left boundary is at least the group left and right boundary at most the group right. Keep its original budget on each key.
3. Append a row to every populated dimension key it matches. Compute each key separately. There is no expense root check here and no guarantee of order across intersecting keys. Skip zero, negative and rounded-away increases.

**Refused when**

- A supplied posting date outside every active fiscal year aborts budget initialization and reports the uncovered date.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [budget_controller.py L19–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L41) `BudgetValidation.__init__`; [budget_controller.py L43–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L45) `BudgetValidation.validate`; [budget_controller.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L82-L83) `BudgetValidation.overlap`; [budget_controller.py L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L85-L91) `BudgetValidation.build_to_validate_map`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L116-L120) `BudgetValidation.get_child_nodes`; [budget_controller.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L123-L124) `BudgetValidation.budget_keys`; [budget_controller.py L126–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L126-L143) `BudgetValidation.build_budget_keys`; [budget_controller.py L149–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L149-L166) `BudgetValidation.build_item_keys`; [budget_controller.py L168–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L168-L177) `BudgetValidation.get_dimensions`; [budget_controller.py L179–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L179-L223) `BudgetValidation.get_budget_records`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [__init__.py L721–727](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L721-L727) `get_precision`

---

<a id="e-acc-gl-342"></a>

### E-ACC-GL-342 · Reserve budget versions

`state` · trigger `called-by:make_gl_entries via BudgetValidation.validate, distribute_gl_based_on_cost_center_allocation and make_entry via validate_budget_records` · applies to GL Entry · confidence high

For matched batch budgets with Stop in an applicable category, or row budgets with a selected Stop action, read unique names and commitment versions in name order, then repeat under update locks. If any snapshot version differs from the locked result, abort. Otherwise increment every locked version without updating modification timestamps. An empty selection does nothing. Claim before testing the limits, even for an exception approver. Compare only names present in the snapshot to the locked mapping. Increment by one for each locked name, once per claim call. A later row check can claim again.

**Conditions**

- At least one qualifying Stop budget exists on the relevant validation path.
- Batch claims follow [E-ACC-GL-341](/kb/rules/e-acc-gl-3/#e-acc-gl-341). Either annual or monthly Stop counts for enabled requests, orders, actuals or cumulative spending. Row checks select actual actions unless a matching enabled request or order action applies.

**Refused when**

- A concurrent commitment change blocks the check and asks for a retry with the affected budgets identified.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [general_ledger.py L232–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L232-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget_controller.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L43-L46) `BudgetValidation.validate`; [budget.py L529–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L531) `validate_budget_records`; [budget.py L570–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L570-L591) `claim_budgets`; [budget.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L594-L598) `has_stop_action`; [budget.py L29–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L29-L52) `<module>`; [budget.py L733–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L733-L745) `get_actions`; [budget.py L411–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L418) `validate_expense_against_budget`; [budget.py L471–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L471-L526) `validate_expense_against_budget`

**Tests cited** `TestBudget.test_warn_only_budget_is_not_claimed`

---

<a id="e-acc-gl-343"></a>

### E-ACC-GL-343 · Compute budget commitments

`calculation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For each increasing key in [E-ACC-GL-341](/kb/rules/e-acc-gl-3/#e-acc-gl-341) use submitted documents of that company within the fiscal year by transaction date and exact item dimension and expense account. Take nonclosed purchase orders with amount above billed and nonstopped Purchase material requests with stock quantity above ordered quantity. Sum live GL debits less credits matching fiscal year, date range, company, dimension and account without an extra submission filter. Null totals become zero. The monthly limit sums distributions for that budget starting by the posting date, default zero. Use the whole fiscal interval including later transactions, even for the accumulated monthly comparison. Parent and child join by parent name. Apply the strict item comparisons before null substitution in the sums. A group budget compares each expanded key separately to the same budget limits.

**Conditions**

- The original batch is nonempty, not cancelled, nonclosing and legacy budget mode is off. Only keys passing [E-ACC-GL-341](/kb/rules/e-acc-gl-3/#e-acc-gl-341) participate.

**Formula**

Ordered = sum((item amount − billed amount) × order conversion rate). Requested = sum((stock quantity − ordered quantity) × rate / conversion factor). In the numerators null terms become zero, except that a null order conversion rate becomes one. There is no divisor guard. Actual = sum of company debit less sum of company credit.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [budget_controller.py L53–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L53-L78) `BudgetValidation.initialize_dict`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L225–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L225-L253) `BudgetValidation.get_ordered_amount`; [budget_controller.py L255–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L255-L286) `BudgetValidation.get_requested_amount`; [budget_controller.py L288–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L288-L305) `BudgetValidation.get_actual_expense`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

---

<a id="e-acc-gl-344"></a>

### E-ACC-GL-344 · Apply batch spending limits

`validation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Check commitments before loading actual and current expense, initially both zero, then check again with existing expense and the unrounded proposed debit less credit. In order, test enabled purchase order, material request and actual categories against annual then accumulated monthly limits. If cumulative checks apply, test monthly then annual using all three amounts together. Act only on excess rounded positive at budget amount precision. An exception approver role holder gets a warning regardless of action, otherwise Warn warns and Stop blocks. Other actions then do nothing.

**Conditions**

- The original batch is nonempty, not cancelled, nonclosing and legacy budget mode is off. Checks require a matched increasing key and the relevant applicability flag.

**Steps**

1. For each matched key run the complete action sequence after loading orders and requests, then again after loading recorded and current GL expense. Current order and request amounts remain zero. Warnings can repeat and a refusal interrupts the sequence.
2. Use each category’s annual and monthly actions independently. Include all categories in cumulative arithmetic regardless of their individual switches. In the cumulative message list only enabled nonzero existing components and the current document if its combined amount is nonzero.
3. Identify the account, humanized dimension and value, applicable limit and excess in the company default currency. A configured exception role in the current user’s roles converts even an otherwise ignored excess into a warning.

**Settings**

- Company `exception_budget_approver_role` enables the warning override. Each budget category has its own applicability and separate annual and accumulated monthly actions.

**Refused when**

- Stop without an approver exemption blocks the transaction with the account, dimension, budget and excess in company currency.

**Formula**

Individual excess = round(existing + current − applicable limit, budget amount precision). Cumulative excess = round(orders + requests + actual expense + current document − applicable limit, budget amount precision).

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [budget_controller.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L33-L41) `BudgetValidation.__init__`; [budget_controller.py L53–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L53-L72) `BudgetValidation.initialize_dict`; [budget_controller.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L93-L108) `BudgetValidation.validate_for_overbooking`; [budget_controller.py L110–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L110-L111) `BudgetValidation.raises_expense`; [budget_controller.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L113-L114) `BudgetValidation.get_current_expense`; [budget_controller.py L307–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L307-L308) `BudgetValidation.stop`; [budget_controller.py L310–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L310-L311) `BudgetValidation.warn`; [budget_controller.py L313–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L313-L324) `BudgetValidation.execute_action`; [budget_controller.py L326–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L326-L355) `BudgetValidation.handle_individual_doctype_action`; [budget_controller.py L357–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L357-L372) `BudgetValidation.handle_purchase_order_overlimit`; [budget_controller.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L374-L389) `BudgetValidation.handle_material_request_overlimit`; [budget_controller.py L391–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L391-L406) `BudgetValidation.handle_actual_expense_overlimit`; [budget_controller.py L408–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L408-L413) `BudgetValidation.handle_actions`; [budget_controller.py L415–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L415-L418) `BudgetValidation.handle_cumulative_overlimit`; [budget_controller.py L435–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L435-L462) `BudgetValidation.handle_cumulative_overlimit_for_monthly`; [budget_controller.py L464–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L464-L488) `BudgetValidation.handle_cumulative_overlimit_for_annual`; [budget_controller.py L420–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L420-L433) `BudgetValidation.budget_applicable_for`

**Tests cited** `TestBudget.test_monthly_budget_crossed_stop1`, `TestBudget.test_action_for_cumulative_limit`, `TestBudget.test_exception_approver_role`

---

<a id="e-acc-gl-345"></a>

### E-ACC-GL-345 · Choose row budgets before allocation and after submission

`validation` · trigger `called-by:distribute_gl_based_on_cost_center_allocation and make_entry via validate_expense_against_budget` · applies to GL Entry · confidence high

Skip when no budgets exist or credit exceeds debit. Resolve missing fiscal year and require at least one submitted company budget whose fiscal years overlap the posting fiscal year. Fill account from expense account or vice versa. For a coded item missing account or cost center, resolve both from company-specific item defaults, filling gaps from item group then company. Require an Expense root account. For each populated project, cost center and enabled dimension, match all submitted company budgets on account covering the posting date and matching that value or an inclusive tree ancestor. Work on a shallow parameter copy. A missing company during item lookup yields two nulls and a missing final account ends checking. Test project then cost center then enabled dimensions, without sorting the matching budgets. Set the exception role from the company before account resolution.

**Conditions**

- The preallocation call requires allocated children outside reposts. The post-submit call requires a nonrepost nonclosing row that is live or a journal. Neither call depends on the legacy switch.

**Settings**

- Company `exception_budget_approver_role` can reduce a refusal to a warning.

**Evidence** [general_ledger.py L228–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L228-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget.py L411–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L459) `validate_expense_against_budget`; [budget.py L460–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L460-L526) `validate_expense_against_budget`; [budget.py L896–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L896-L924) `get_item_details`; [budget.py L927–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L927-L937) `get_expense_cost_center`; [budget.py L940–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L940-L947) `get_fiscal_year_date_range`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-346"></a>

### E-ACC-GL-346 · Check actual row spending

`validation` · trigger `called-by:distribute_gl_based_on_cost_center_allocation and make_entry via validate_expense_against_budget` · applies to GL Entry · confidence high

Claim Stop budgets under [E-ACC-GL-342](/kb/rules/e-acc-gl-3/#e-acc-gl-342). For each nonzero budget use ordinary annual then monthly actions for GL rows, testing only Stop and Warn. Sum submitted live company GL debit less credit on the account within budget dates for the row dimension or its inclusive subtree. A month-end cutoff also applies once set by the monthly check and remains on the working parameters. Compare with the full limit or accumulated distribution through posting date. Add the supplied expense before splitting, and no increment after submission. An exception approver gets warnings only. The actual-spend subtree is rooted at the row value even for an ancestor budget. Monthly limits sum distribution amounts whose start is on or before posting, defaulting to zero. Warn shows an orange notice. Stop raises a budget error unless the company exception role is held.

**Conditions**

- A budget matches [E-ACC-GL-345](/kb/rules/e-acc-gl-3/#e-acc-gl-345) and has a nonzero amount and a Warn or Stop action.
- Use the two caller gates in [E-ACC-GL-345](/kb/rules/e-acc-gl-3/#e-acc-gl-345). A rounded excess must be strictly positive to notify or refuse.

**Refused when**

- Stop blocks an unexempted excess, reporting the existing overrun if already above budget or the projected overrun otherwise.
- A changed Stop budget version interrupts the check and requests a retry under [E-ACC-GL-342](/kb/rules/e-acc-gl-3/#e-acc-gl-342).

**Formula**

Excess = round(actual + supplied expense − limit, budget amount precision). Only a positive excess triggers action.

**Evidence** [general_ledger.py L232–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L232-L236) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [budget.py L529–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L567) `validate_budget_records`; [budget.py L601–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L601-L645) `compare_expense_with_budget`; [budget.py L733–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L733-L745) `get_actions`; [budget.py L827–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L827-L874) `get_actual_expense`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`; [budget.py L570–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L570-L592) `claim_budgets`

---

<a id="e-acc-gl-347"></a>

### E-ACC-GL-347 · Refresh the Indian place of supply

`defaulting` · trigger `called-by:set_address_details → get_regional_address_details via India regional override update_party_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

For Overseas sales use 96-Other Countries unless a named shipping address is in India with a GST state number, then use its state number and state. For other sales use the customer address, switching to the named shipping address and trying its GSTIN first when Shipping Address is configured. Fall back to billing GSTIN. If neither is available try the selected address state number and state together, then company GSTIN. Purchases use company GSTIN or else supplier GSTIN. For a GSTIN use its first two characters and the first matching state name after padding the lookup code to two digits. Join code and state with a hyphen. Missing or unrecognized inputs can clear the place. The overseas Indian shipping branch tests only country and state number before using the state name. For GSTIN lookup the output retains the original prefix even when the lookup code was padded.

**Conditions**

- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.

**Settings**

- Accounts Settings `determine_address_tax_category_from` defaults to Billing Address.

**Evidence** [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L353-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [transaction.py L885–890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L885-L890) `get_gst_details`; [__init__.py L668–735](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L668-L735) `get_place_of_supply`; [__init__.py L738–760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L738-L760) `get_overseas_place_of_supply`; [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `get_state`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`

---

<a id="e-acc-gl-348"></a>

### E-ACC-GL-348 · Choose source state for Indian tax defaults

`calculation` · trigger `called-by:set_address_details → get_regional_address_details via India regional override update_party_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

Sales use the first two company GSTIN characters. Purchases use 96 for Overseas, the supplier address GST state number for Unregistered with a supplier address, otherwise the first two characters of supplier GSTIN or failing that company GSTIN. SEZ always counts as interstate. For other categories an absent place yields false in the helper, otherwise compare its prefix with this source. The unregistered address branch returns the lookup result directly even when blank. The secondary template lookup still requires a populated company GSTIN and place.

**Conditions**

- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered. Default matching requires no category winner and populated place and company GSTIN.

**Formula**

Interstate is true for SEZ or a populated place whose first two characters differ from the source state code.

**Evidence** [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L353-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [transaction.py L646–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L646-L676) `get_source_state_code`; [transaction.py L943–972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L943-L972) `get_gst_details`

---

<a id="e-acc-gl-350"></a>

### E-ACC-GL-350 · Rebuild payment defaults

`defaulting` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

Remove zero, empty and null allocation rows from memory and delete stored zero rows for existing payments. Reset party account fields and take source for Receive or destination for Pay. Internal Transfer clears party, allocation totals, unallocated and all references. Otherwise take the party name from Shareholder title or the type-specific name field, falling back to record name if the column is absent. For a party, clear employee contact or fill a missing default, complete contact details and resolve an absent account under [E-ACC-GL-139](/kb/rules/e-acc-gl-2/#e-acc-gl-139). For each populated side missing currency or type, reload both, then use source currency for Receive or destination otherwise. Contact preference and field updates follow [E-ACC-GL-130](/kb/rules/e-acc-gl-2/#e-acc-gl-130) and [E-ACC-GL-131](/kb/rules/e-acc-gl-2/#e-acc-gl-131). When reloading either side, require Payment Entry access and an accessible account by name in the Payment Entry permission context, limiting the lookup to one. Use the account’s currency or its company default and the cached account type. The date and cost center do not filter this lookup.

**Conditions**

- Reference update has prepared the new row. Only existing payments delete stored zeros.

**Refused when**

- Outside internal transfers, missing party type blocks defaulting and requires a type.
- Outside internal transfers, missing party blocks defaulting and requires an identity.
- Missing Payment Entry access denies account detail retrieval.
- A named account absent from the permitted list stops defaulting and identifies the disallowed account.

**Evidence** [utils.py L793–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L793-L797) `update_reference_in_payment_entry`; [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`; [payment_entry.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L163-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L622–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L622-L673) `PaymentEntry.set_missing_values`; [payment_entry.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2992-L3008) `get_account_details`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`

---

<a id="e-acc-gl-351"></a>

### E-ACC-GL-351 · Read ordinary reference amounts

`defaulting` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

Require read permission on the target. For targets other than Dunning, journals or payments, when party account currency equals company currency take the first truthy base rounded, rounded, base grand or grand total and rate one. Otherwise prefer rounded over grand and use conversion rate or the party-to-company rate at reference posting. Invoices supply stored outstanding and sales debit or purchase credit account. Other ordinary targets use total less advance paid. Sales and purchase orders additionally resolve the customer or supplier account respectively. Dunning uses its dunning amount twice at rate one. A payment supplies its direction, Party Type classification and source rate for Receive or target otherwise, falling back to one. Return due date, bill number, float totals, outstanding and rate with missing numbers zero and include account only if present. Prefer the reference’s company currency field to the company lookup. The reverse payment search indexes the first exact name match without a status filter and leaves numeric amounts at zero.

**Conditions**

- Reference refresh is enabled and a matching allocated row exists. Journal lookup follows [E-ACC-GL-352](/kb/rules/e-acc-gl-3/#e-acc-gl-352).

**Refused when**

- Missing read permission on the referenced document stops the detail lookup.

**Evidence** [utils.py L797–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L797-L811) `update_reference_in_payment_entry`; [payment_entry.py L675–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L675-L706) `PaymentEntry.set_missing_ref_details`; [payment_entry.py L3076–3092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3092) `get_reference_details`; [payment_entry.py L3102–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3102-L3170) `get_reference_details`

**Tests cited** `TestUtils.test_update_reference_in_payment_entry`

---

<a id="e-acc-gl-352"></a>

### E-ACC-GL-352 · Read journal reference amounts

`calculation` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

For a submitted journal sum linked payment ledger account amounts for this party pair by opposing number for outstanding and by source number for total. These sums do not constrain voucher type, account or company. Use unit rate unless multicurrency. Then take journal children matching parent, party pair, currency and any supplied account with unset or advance reference type. A nonsubmitted journal instead uses a posting-date currency lookup with empty amounts. The explicit journal rate override in [E-ACC-GL-203](/kb/rules/e-acc-gl-2/#e-acc-gl-203) follows lookup. An empty amount converts to zero. Multicurrency lookup checks journal read permission again and does not restrict child submission status. The eligible advance types are identified in [E-ACC-GL-267](/kb/rules/e-acc-gl-3/#e-acc-gl-267).

**Conditions**

- A matching allocated Journal Entry is refreshed with read access.

**Refused when**

- Missing read permission on the referenced document stops the detail lookup.
- If journal read access fails on the multicurrency lookup the rate calculation is denied.

**Formula**

Multicurrency rate = sum of base debit less credit divided by sum of account debit less credit, or one for a zero denominator.

**Evidence** [utils.py L797–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L797-L811) `update_reference_in_payment_entry`; [payment_entry.py L3018–3040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3018-L3040) `get_journal_entry_exchange_rate`; [payment_entry.py L3043–3072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3072) `get_outstanding_on_journal_entry`; [payment_entry.py L3076–3101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3101) `get_reference_details`; [payment_entry.py L3153–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3153-L3170) `get_reference_details`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestPaymentEntry.test_journal_payment_uses_booked_exchange_rate`

---

<a id="e-acc-gl-353"></a>

### E-ACC-GL-353 · Recalculate payment allocation totals

`calculation` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation, called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry · confidence high

When account currencies agree outside Internal Transfer, set received equal to paid. Reset both base amounts and difference to zero and convert populated amounts independently. Except on internal transfers, sum truthy allocations and their individually converted bases under [E-ACC-GL-319](/kb/rules/e-acc-gl-3/#e-acc-gl-319). Store the absolute value of each sum rounded at its own total field precision. Before conversion, the payment temporarily copies base paid into base received. Both advance and ordinary allocations use the payment rate, with unit rate outside Receive and Pay. Only ordinary rows default a null reference rate to one and replace exchange gain or loss with the payment-rate product less the reference-rate product, each rounded at base paid precision.

**Conditions**

- Reconciliation or unlink recalculates the payment. Internal transfers skip allocation totals.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Formula**

Base paid = round(paid × source rate, base paid precision). Base received = round(received × target rate, base received precision).

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1194–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1194-L1200) `PaymentEntry.set_received_amount`; [payment_entry.py L1224–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1224-L1235) `PaymentEntry.set_amounts_in_company_currency`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1278–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1278-L1293) `PaymentEntry.set_total_allocated_amount`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestUtils.test_update_reference_in_payment_entry`, `TestPaymentEntry.test_reconcile_rounded_foreign_advance`

---

<a id="e-acc-gl-354"></a>

### E-ACC-GL-354 · Recalculate available payment

`calculation` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation, called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry · confidence high

Without a party or for Internal Transfer the available base is zero. Otherwise use base paid plus nonexchange deductions for receipts or base received less those deductions otherwise. Subtract base allocated total and included taxes. Count included base taxes positively for Add and negatively otherwise. Floor available base at zero before conversion and round the result to unallocated precision for the party account currency.

**Conditions**

- Reconciliation or unlink recalculates the payment. Only taxes included in paid amount participate.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Edge cases**

- There is no guard against a zero payment rate, even with a zero numerator.

**Formula**

Unallocated = round(max(available base, 0) / (source rate for Receive or target rate otherwise), unallocated precision).

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [payment_entry.py L1303–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1303-L1313) `PaymentEntry.get_base_unallocated_amount`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

**Tests cited** `TestPaymentEntry.test_reconcile_rounded_foreign_advance`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-355"></a>

### E-ACC-GL-355 · Rebuild the exchange deduction

`state` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation, called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry · confidence high

Keep only the first exchange deduction, removing it too if base paid less base received rounds to zero at deduction amount precision. Otherwise write that rounded difference, creating a flagged deduction from company exchange account and cost center when absent. A missing default warns and exits this step on a nonsubmitted payment. Existing exchange rows retain their accounts and cost centers. When creating a row, the first missing default produces a company link and a red exception for a submitted payment or a yellow warning otherwise.

**Conditions**

- Recalculation has set the base amounts. Creation needs a nonzero difference and no existing exchange row.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Refused when**

- On submitted payments missing either required company default blocks creation and identifies the missing field.

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1330–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1376) `PaymentEntry.set_exchange_gain_loss`

**Tests cited** `TestUtils.test_update_reference_in_payment_entry`

---

<a id="e-acc-gl-356"></a>

### E-ACC-GL-356 · Recompute payment difference

`calculation` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation, called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry · confidence high

Use base allocations plus unallocated times payment rate as the party amount. Start from party amount less base received plus included taxes for Receive, base paid less party amount less included taxes for Pay, or base paid less base received less included taxes otherwise. Deduct all deductions, add the rounding adjustment and round at difference precision.

**Conditions**

- Reconciliation or unlink recalculates the payment. Suppress a negative base remainder when total allocations exceed the rounded payment balance.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Formula**

Remainder = available base from [E-ACC-GL-354](/kb/rules/e-acc-gl-3/#e-acc-gl-354) − unallocated × payment rate. Compare allocated with (base allocated + available base) / payment rate rounded at unallocated precision. Unless suppressed, round remainder at difference precision after negating for Pay only.

**Evidence** [utils.py L811–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L811-L811) `update_reference_in_payment_entry`; [utils.py L1237–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1241) `remove_ref_doc_link_from_pe`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1315–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1315-L1328) `PaymentEntry.get_unallocated_amount_rounding`; [payment_entry.py L1378–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1378-L1400) `PaymentEntry.set_difference_amount`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

**Tests cited** `TestUtils.test_update_reference_in_payment_entry`, `TestPaymentEntry.test_reconcile_rounded_foreign_advance`

---

<a id="e-acc-gl-357"></a>

### E-ACC-GL-357 · Prevent duplicate payment exchange journals

`posting` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

Only submitted payments process exchange differences. For any candidate, find submitted journal children referencing this payment and collect reference type, name and detail from all children of their submitted Exchange Gain or Loss parents. Skip a zero difference or an already present target pair and stringified row index. For separate advances use the child account, otherwise source for Receive or destination for Pay. Positive difference selects debit and negative credit, inverted for purchase invoices and for journal or payment references on a Payable account. Use company exchange account unless a supplied override matches this index. Pass the supplied difference date, index on both references, payment cost center, dimensions and project to creation and announce the journal. Only run the duplicate lookup when some child difference compares unequal to zero. A missing difference date in the reconciliation arguments reaches the journal builder, which defaults it to today. Without an explicit dimensions mapping, use all active dimensions from the payment. Group reconciliation passes a mapping even when empty and includes only truthy allocation dimension values. The duplicate search does not require system generation and the supplied posting date applies across eligible rows, while the account override is index-specific. Creation saves and submits a generated multicurrency journal, with payment cost center or company default on both lines and zero account-currency amounts. See [E-ACC-GL-282](/kb/rules/e-acc-gl-3/#e-acc-gl-282) through [E-ACC-GL-284](/kb/rules/e-acc-gl-3/#e-acc-gl-284).

**Conditions**

- The payment is submitted and the child has an unbooked truthy difference.
- The exchange account must exist and use company currency. Only a matching index can override the account.

**Refused when**

- Without an exchange offset account the company must configure one before creation.
- An offset account in a different currency is refused and the required company currency is identified.

**Porting notes**

- The payment duplicate query uses a lowercase “or” in the journal subtype while the creator uses an uppercase “Or”. Matching may depend on database collation.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for a positive difference before inversion, exchange account otherwise. | Exchange account for a positive difference before inversion, party otherwise. | Absolute exchange difference in company currency under E-ACC-GL-284. | Generated journal cleanup follows E-ACC-GL-206. |

**Evidence** [utils.py L813–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L813-L822) `update_reference_in_payment_entry`; [accounts_controller.py L2163–2169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2169) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2314) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`; [utils.py L2744–2749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2744-L2749) `create_gain_loss_journal`; [utils.py L500–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L500-L508) `_build_dimensions_dict_for_exc_gain_loss`; [utils.py L530–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L530-L551) `reconcile_against_document`; [utils.py L2744–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2744-L2801) `create_gain_loss_journal`

**Tests cited** `TestUtils.test_update_reference_in_payment_entry`

---

<a id="e-acc-gl-358"></a>

### E-ACC-GL-358 · Restore Payment Request status

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

Load the distinct named requests without a status restriction. Use their grand total unless request and party currencies differ, party currency equals company currency, a complete reference resolves and its rounded or grand total is truthy. Then convert the request grand total proportionally using base rounded or base grand total, rounding at request outstanding precision. With a positive requested total and restored outstanding at least that total after rounding both at reference allocation precision, set Initiated for Outward and Requested otherwise. In remaining cases set Paid for nonpositive outstanding or Partially Paid for a positive balance. The request query bypasses list permissions. For these result rows use request outstanding field precision in party account currency when no document precision method exists.

**Conditions**

- Only nontransferred rows naming a payment request participate in unlink restoration.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Formula**

Converted request = round(request grand total / reference total × reference base total, request outstanding precision).

**Evidence** [utils.py L1221–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1221-L1224) `remove_ref_doc_link_from_pe`; [payment_request.py L1202–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1202-L1233) `get_requested_amount_in_party_account_currency`; [payment_request.py L1236–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1266) `update_payment_requests_as_per_pe_references`; [payment_request.py L1276–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1276-L1286) `update_payment_requests_as_per_pe_references`; [payment_request.py L1289–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1289-L1308) `get_payment_requests_with_total_requested`; [payment_request.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1311-L1315) `get_payment_request_status`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

**Tests cited** `TestPaymentRequest.test_payment_request_on_unreconcile`

---

<a id="e-acc-gl-359"></a>

### E-ACC-GL-359 · Stock account lookup visibility

`permission` · trigger `validate via JournalEntry.validate_stock_accounts and report:Stock and Account Value Comparison via get_gl_data` · applies to Stock Ledger Entry, GL Entry · confidence high

Obtain the company Stock leaves without applying user list permissions. The Journal Entry Account search by parent and the alternative GL Entry search by voucher pair use the same unrestricted access. None of these lookups has a row cap. The comparison report requests the full company list only when no account is selected. A selected account goes straight into the GL filter. Journal validation supplies its account rows instead.

**Conditions**

- Only when explicit rows are falsy and both voucher identifiers exist does the second lookup run. The voucher type selects the journal or GL route.

**Evidence** [utils.py L2008–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2008-L2042) `get_stock_accounts`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [stock_and_account_value_comparison.py L115–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_and_account_value_comparison/stock_and_account_value_comparison.py#L115-L126) `get_gl_data`; [journal_entry.py L394–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L394-L406) `JournalEntry.validate_stock_accounts`

---

<a id="e-acc-gl-360"></a>

### E-ACC-GL-360 · Visibility of the GL repost baseline

`permission` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

For nonempty stock vouchers the baseline lookup bypasses list permissions and requests every live GL match for the selected numbers from the cutoff inclusive. It can include entries the current user cannot list.

**Conditions**

- An empty batch avoids the lookup entirely.

**Evidence** [utils.py L1954–1979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1954-L1979) `get_voucherwise_gl_entries`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-gl-361"></a>

### E-ACC-GL-361 · Persist the ordered repost checkpoint

`state` · trigger `called-by:repost_gle_for_stock_vouchers via Repost Item Valuation or update_gl_entries_after` · applies to Stock Ledger Entry, GL Entry · confidence high

With no reusable list and more than 100 sorted vouchers, merge the list into the existing file data or an empty mapping. Assign a fresh checkpoint and gzip the JSON. Select at most one unordered spare attached to this document type, name and repost field, excluding the current URL when present. Delete and replace the spare only if its URL contains `/frappe_s3_attachment.` including the trailing dot. Otherwise overwrite its full path in binary mode, flush, sync and reuse its URL. Without a spare or after deletion, save a private attachment on the same field ignoring permissions. Set the resulting URL on the document and persist it directly.

**Conditions**

- No saved list was reused, a repost document exists and the sorted list exceeds 100 entries.

**Steps**

1. If a file URL exists, read it successfully under [E-ACC-GL-247](/kb/rules/e-acc-gl-3/#e-acc-gl-247) before deciding to save and read it again for the merge.
2. Replace `gl_reposting_vouchers` and assign a random hexadecimal checkpoint of 56 characters.
3. For a new filename lowercase the document type and name, replacing spaces and hyphens in both with underscores. Join the two parts with a hyphen and append `.json.gz`.

**Refused when**

- An unmatched file reference stops resumption and requests a fresh repost.
- If decompression or JSON decoding fails, resumption stops and the user must regenerate the checkpoint.

**Evidence** [utils.py L1855–1865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1855-L1865) `get_stock_vouchers_to_repost_gl`; [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L61) `<module>`; [stock_ledger.py L820–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L820-L824) `save_gl_reposting_vouchers`; [stock_ledger.py L657–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L657-L674) `get_spare_reposting_file_name`; [stock_ledger.py L677–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L677-L696) `write_reposting_data_file`; [stock_ledger.py L699–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L699-L714) `create_file`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`; [stock_ledger.py L812–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L812-L817) `get_saved_gl_reposting_vouchers`; [__init__.py L730–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L730-L742) `generate_hash`

**Tests cited** `TestRepostItemValuation.test_missing_or_corrupt_reposting_data_file_fails_loudly`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`, `TestRepostItemValuation.test_rolled_back_checkpoint_keeps_the_saved_reposting_data`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-362"></a>

### E-ACC-GL-362 · Resolve inventory accounts by warehouse

`defaulting` · trigger `validate via JournalEntry.validate_stock_accounts, client via JournalEntry.get_balance_for_periodic_accounting and report:Incorrect Stock Value Report via get_unsync_date, called-by:repost_gle_for_stock_vouchers when the supplied map is falsy` · applies to Warehouse, Account · confidence high

Reuse a nonempty company map outside tests. Otherwise load all warehouses in left then right tree order, filtering only by a supplied company. Prefer the warehouse account. With a parent, try its entry in the accumulated map when that map is nonempty, otherwise select one enclosing same-company warehouse with a populated account by descending left boundary. Fall back to company default inventory account then the sole company Stock leaf. Omit unresolved rows without raising and cache resolved rows with account currency under the company or replace the whole map for an unrestricted lookup. Fetch the warehouse and Stock leaf lists without user list permissions or row caps. Prefetch the Stock leaves once per company represented by warehouses without explicit accounts. Where a nonempty map lacks the named parent, skip ancestor SQL and continue to company defaults.

**Conditions**

- Comparison requests this map above one Stock leaf. Reposting requests it for a missing map. Inheritance requires a parent and missing account. The last two fallbacks require a company.

**Settings**

- Company `default_inventory_account` precedes the sole-leaf fallback.

**Porting notes**

- The map query sorts by tree boundaries but does not select those boundary fields. The enclosing-warehouse fallback reads them from the row.

**Evidence** [utils.py L2064–2076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2064-L2076) `get_stock_and_account_balance`; [utils.py L1812–1814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1812-L1814) `repost_gle_for_stock_vouchers`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L97) `get_warehouse_account`; [__init__.py L104–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L104-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-gl-363"></a>

### E-ACC-GL-363 · Foreign balance selection for automatic revaluation

`calculation` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long` · applies to Exchange Rate Revaluation · confidence high

Require company and posting date. Select that company’s non-Stock Balance Sheet leaves under Asset, Liability or Equity with a different account currency, ordered by name. For those accounts sum live GL through the date, grouping by account and party pair with blanks grouped as nulls and ordering by account. Compare unrounded balances first and retain unequal totals with at least one nonzero. Round each independently at [E-ACC-GL-224](/kb/rules/e-acc-gl-2/#e-acc-gl-224) precision, zero magnitudes at or below the allowance and mark the row for zero-balance treatment if either result is zero. The GL query relies on the selected account names for company scope and adds no finance book, opening or lower date restriction. Its initial exclusive zero test is replaced after rounding, so even two rounded zeros take the zero-balance path.

**Conditions**

- Automatic selection supplies no individual account or party filters and sets zero allowance. No eligible account skips GL aggregation.
- The queued worker supplies today's date and the selected company. Only active ledger rows through that date contribute.

**Refused when**

- Missing company or posting date prevents balance selection and prompts for both.

**Formula**

Each balance equals total debits less total credits in its currency before precision and allowance adjustments.

**Evidence** [utils.py L2104–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2112) `create_err_and_its_journals`; [exchange_rate_revaluation.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L73-L75) `ExchangeRateRevaluation.validate_mandatory`; [exchange_rate_revaluation.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L158-L163) `ExchangeRateRevaluation.fetch_and_calculate_accounts_data`; [exchange_rate_revaluation.py L166–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L166-L183) `ExchangeRateRevaluation.get_accounts_data`; [exchange_rate_revaluation.py L186–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L186-L272) `ExchangeRateRevaluation.get_account_balance_from_gle`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`, `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-gl-364"></a>

### E-ACC-GL-364 · New exchange balances and gains

`calculation` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long` · applies to Exchange Rate Revaluation · confidence high

Process rows with two nonzero balances first. Use base divided by foreign balance as current rate. Keep foreign balance and multiply it by the posting-date account-to-company rate from the lookup in [E-ACC-GL-305](/kb/rules/e-acc-gl-3/#e-acc-gl-305) through [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308) without rounding the product. For a zero-balance row set both new balances and the new rate to zero. If old base is nonzero set the current rate to zero. Otherwise use the historical rate in [E-ACC-GL-368](/kb/rules/e-acc-gl-4/#e-acc-gl-368) or zero. If there are no calculated rows distinguish missing balances from no revaluation needed in a notice. Append only rows with truthy gain or loss and skip saving an empty document. Each result carries account, party type, party, account currency, old and new balances in both currencies, both rates, the zero-balance flag and gain. An entirely zero-gain result list can therefore produce no saved revaluation without an empty-result notice.

**Conditions**

- The zero-balance flag selects the second pass. A zero old base there requires historical lookup.

**Formula**

Gain = separately rounded new base less separately rounded old base at company-currency precision of the new base field, except for a zero old base where gain = −historical rate × foreign balance.

**Evidence** [utils.py L2104–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2112) `create_err_and_its_journals`; [exchange_rate_revaluation.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L158-L163) `ExchangeRateRevaluation.fetch_and_calculate_accounts_data`; [exchange_rate_revaluation.py L166–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L166-L183) `ExchangeRateRevaluation.get_accounts_data`; [exchange_rate_revaluation.py L275–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L275-L349) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L351-L356) `ExchangeRateRevaluation.throw_invalid_response_message`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`, `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-gl-365"></a>

### E-ACC-GL-365 · Validate and total revaluation gains

`validation` · trigger `called-by:create_err_and_its_journals on the long queue from scheduler:daily_maintenance, weekly or monthly_long` · applies to Exchange Rate Revaluation · confidence high

Require a nonnegative rounding allowance strictly below one. For ordinary rows recalculate gain as new less old base after rounding each at its own field precision. Round each gain at its row gain precision, accumulating booked amounts for zero-balance rows, unbooked amounts for others and an overall sum rounded again at total precision. Before submission discard rows with falsy gains and issue a removal alert if any rows remain. The yellow alert also appears when nothing was removed. The booked and unbooked sums receive no additional final rounding. Cancellation sets GL Entry and Payment Ledger Entry as ignored links without reversing journals in this hook.

**Conditions**

- Validation calculates totals. Submission requires a surviving row.

**Refused when**

- An allowance below zero or at least one is refused with the permitted range.
- If all gains are falsy the document cannot be submitted and the user must supply a gain or loss.

**Evidence** [utils.py L2104–2113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2113) `create_err_and_its_journals`; [exchange_rate_revaluation.py L42–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L42-L44) `ExchangeRateRevaluation.validate`; [exchange_rate_revaluation.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L46-L48) `ExchangeRateRevaluation.validate_rounding_loss_allowance`; [exchange_rate_revaluation.py L50–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L50-L71) `ExchangeRateRevaluation.set_total_gain_loss`; [exchange_rate_revaluation.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L77-L78) `ExchangeRateRevaluation.before_submit`; [exchange_rate_revaluation.py L80–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L80-L90) `ExchangeRateRevaluation.remove_accounts_without_gain_loss`; [exchange_rate_revaluation.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L92-L93) `ExchangeRateRevaluation.on_cancel`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

---
