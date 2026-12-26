---
title: "E-STK-ITEM: rules 121 to 240"
description: "Rule catalogue for Items, item details lookup, prices, warehouses and stock settings, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Items, item details lookup, prices, warehouses and stock settings](/kb/inventory/e-stk-item/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-item-121"></a>

### E-STK-ITEM-121 · Field tokens

`validation` · trigger `validate` · applies to Item · confidence high

Flag unbalanced brace counts and skip that component. Require a single nonempty braced field per component and suggest separating joined fields with dots. Check each trimmed braced name against target metadata or framework defaults. For unknown fields suggest the reciprocal item and `item_code` alias when present, otherwise at most one close valid column.

**Conditions**

- Flag unbalanced brace counts and skip that component.
- Require a single nonempty braced field per component and suggest separating joined fields with dots.
- For unknown fields suggest the reciprocal item and `item_code` alias when present, otherwise at most one close valid column.

**Steps**

1. Flag unbalanced brace counts and skip that component.
2. Require a single nonempty braced field per component and suggest separating joined fields with dots.
3. Check each trimmed braced name against target metadata or framework defaults.
4. For unknown fields suggest the reciprocal item and `item_code` alias when present, otherwise at most one close valid column.

**Edge cases**

- For unknown fields suggest the reciprocal item and `item_code` alias when present, otherwise at most one close valid column.

**Evidence** [item_series.py L80–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L80-L97) `ItemSeries.check_field_parts`; [item_series.py L100–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L100-L102) `ItemSeries.split_joined_field_part`; [item_series.py L104–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L104-L115) `ItemSeries.check_field_exists`; [item_series.py L118–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L118-L123) `ItemSeries.suggest_field`; [item_series.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L11-L12) `<module>`

**Tests cited** `TestItem.test_faulty_serial_and_batch_series_are_rejected`

---

<a id="e-stk-item-122"></a>

### E-STK-ITEM-122 · Prefix significance

`validation` · trigger `validate` · applies to Item · confidence high

Split framework-normalized series on periods ignoring blanks. Before the first component starting with a hash require a date token, braced prefix, custom parser or alphanumeric character. Otherwise flag a missing prefix and show the would-be first number padded to hash width and a sample prefix. If the series contains no hash the framework adds a period followed by five hashes before splitting.

**Conditions**

- Before the first component starting with a hash require a date token, braced prefix, custom parser or alphanumeric character.
- If the series contains no hash the framework adds a period followed by five hashes before splitting.
- Otherwise flag a missing prefix and show the would-be first number padded to hash width and a sample prefix.

**Steps**

1. Split framework-normalized series on periods ignoring blanks.
2. Before the first component starting with a hash require a date token, braced prefix, custom parser or alphanumeric character.
3. Otherwise flag a missing prefix and show the would-be first number padded to hash width and a sample prefix.
4. If the series contains no hash the framework adds a period followed by five hashes before splitting.

**Edge cases**

- Otherwise flag a missing prefix and show the would-be first number padded to hash width and a sample prefix.
- If the series contains no hash the framework adds a period followed by five hashes before splitting.

**Evidence** [item_series.py L125–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L125-L140) `ItemSeries.check_prefix`; [item_series.py L143–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L143-L149) `ItemSeries.is_meaningful`; [item_series.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L9-L9) `<module>`; [naming.py L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L51-L56) `NamingSeries.__init__`

**Tests cited** `TestItem.test_valid_serial_and_batch_series_are_accepted`

---

<a id="e-stk-item-123"></a>

### E-STK-ITEM-123 · Series refusal

`validation` · trigger `validate` · applies to Item · confidence high

Reject a series with collected problems and list them with field label, tab and section. Scan metadata until the field, resetting section on tab changes and retaining the previous section for unlabeled section breaks.

**Conditions**

- Reject a series with collected problems and list them with field label, tab and section.
- Scan metadata until the field, resetting section on tab changes and retaining the previous section for unlabeled section breaks.

**Refused when**

- Reject a series with collected problems and list them with field label, tab and section.

**Evidence** [item_series.py L151–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L151-L159) `ItemSeries.throw`; [item_series.py L162–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L162-L172) `get_field_location`

**Tests cited** `TestItem.test_faulty_serial_and_batch_series_are_rejected`

---

<a id="e-stk-item-124"></a>

### E-STK-ITEM-124 · When the Item search index is available

`validation` · trigger `called-by: has_trigram_tokenizer (search use, index maintenance, Global Defaults validate)` · applies to Item, Global Defaults · confidence high

The substring search index is used only when the server's SQLite library is at least major version 3, minor version 34, patch 0, and Global Defaults `enable_item_search_index` is ticked. When that setting is newly switched on, saving Global Defaults first checks the version and refuses an older library.

**Settings**

- Global Defaults `enable_item_search_index` (off means no index is used or maintained).

**Refused when**

- Refused when enabling the index on an SQLite older than the minimum; the message gives the required and current versions.

**Evidence** [item_search.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L22-L23) `has_trigram_tokenizer`; [item_search.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L40-L46) `validate_sqlite_version`; [item_search.py L156–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L156-L161) `ItemSearch.is_search_enabled`; [item_search.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L14-L14) `<module>`; [global_defaults.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L46-L48) `GlobalDefaults.validate`; [item_search.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L14-L14) `<module>`; [item_search.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L22-L23) `has_trigram_tokenizer`

**Tests cited** `TestItemSearchSetting.test_the_global_defaults_checkbox_drives_the_index`, `TestItemSearchSetting.test_old_sqlite_keeps_the_index_off`, `TestItemSearchSetting.test_old_sqlite_blocks_enabling_the_index`

---

<a id="e-stk-item-125"></a>

### E-STK-ITEM-125 · Unicode folding

`calculation` · trigger `called-by: fold_text (indexing Item values and barcodes, and building the search expression)` · applies to Item · confidence high

Apply Unicode compatibility decomposition (`NFKD`), shift katakana from small A through small KE to hiragana, expand small vowels, tsu, ya, yu, yo, wa, ka and ke and the small katakana extension letters to full hiragana. Drop combining marks and replace characters having Unicode digit values by decimal digits. Preserve remaining characters. The extension letters expand in character order to the full hiragana equivalents of ku, shi, su, to, nu, ha, hi, fu, he, ho, mu, ra, ri, ru, re and ro.

**Conditions**

- The extension letters expand in character order to the full hiragana equivalents of ku, shi, su, to, nu, ha, hi, fu, he, ho, mu, ra, ri, ru, re and ro.

**Steps**

1. Apply Unicode compatibility decomposition (`NFKD`), shift katakana from small A through small KE to hiragana, expand small vowels, tsu, ya, yu, yo, wa, ka and ke and the small katakana extension letters to full hiragana.
2. Drop combining marks and replace characters having Unicode digit values by decimal digits.
3. Preserve remaining characters.
4. The extension letters expand in character order to the full hiragana equivalents of ku, shi, su, to, nu, ha, hi, fu, he, ho, mu, ra, ri, ru, re and ro.

**Formula**

Folded text = concatenated normalized noncombining characters.

**Evidence** [item_search.py L26–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L26-L32) `fold_text`; [item_search.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L35-L37) `fold_digit`; [item_search.py L15–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L15-L19) `<module>`

**Tests cited** `TestBuildMatchQuery.test_folds_small_kana_to_full_size`, `TestBuildMatchQuery.test_folds_digits_of_any_script`, `TestItemSearchOnOldSQLite.test_an_accented_item_is_found_by_an_unaccented_term`, `TestItemSearchIndex.test_kana_and_width_variants_match_the_scan`

---

<a id="e-stk-item-126"></a>

### E-STK-ITEM-126 · What the Item search index holds

`data-model` · trigger `called-by: ItemSearch (framework index build, after migrate and every 3 hours when missing or unfinished)` · applies to Item · confidence high

The indexed fields are the Item search fields plus `item_code`, `item_group` and `item_name` if absent, limited to real Item fields. The document `name` is included, `item_code` serves as title and `item_name` as content, with one text column for barcodes and one for each other searched field, tokenised in trigrams without a vocabulary. A full build takes only Items that are not `disabled` and not templates (`has_variants` 0). Queries add no index filters. The index is registered with the framework search builder.

**Porting notes**

- The disabled and template filters apply to builds only; updating a single item after a save does not apply them, so correctness relies on the database query rechecking candidates.

**Evidence** [item_search.py L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L49-L55) `get_searched_fieldnames`; [item_search.py L68–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L68-L89) `ItemSearch.__init__`; [item_search.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L92-L93) `ItemSearch._extra_text_fields`; [item_search.py L65–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L65-L66) `<module>`; [item_search.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L13-L13) `<module>`; [item_search.py L163–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L163-L164) `ItemSearch.get_search_filters`; [hooks.py L427–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L427-L427) `<module>`; [hooks.py L427–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L427-L427) `<module>`; [sqlite_search.py L1931–1952](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/search/sqlite_search.py#L1931-L1952) `build_index_if_not_exists`

**Tests cited** `TestItemSearchIndex.test_vocabulary_is_not_built`

---

<a id="e-stk-item-127"></a>

### E-STK-ITEM-127 · Index drift

`validation` · trigger `called-by: ItemSearch.index_exists (candidate lookup and index maintenance)` · applies to Item · confidence high

Report absence without a file or if any required text column is missing. Inspect table columns read-only and close the connection. Missing index or SQLite inspection failure yields an empty set.

**Conditions**

- Report absence without a file or if any required text column is missing.
- Inspect table columns read-only and close the connection.
- Missing index or SQLite inspection failure yields an empty set.

**Steps**

1. Report absence without a file or if any required text column is missing.
2. Inspect table columns read-only and close the connection.
3. Missing index or SQLite inspection failure yields an empty set.

**Edge cases**

- Report absence without a file or if any required text column is missing.
- Missing index or SQLite inspection failure yields an empty set.

**Evidence** [item_search.py L95–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L95-L104) `ItemSearch.index_exists`; [item_search.py L106–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L106-L118) `ItemSearch.get_index_columns`

**Tests cited** `TestItemSearchIndex.test_a_drifted_schema_reports_the_index_as_absent`

---

<a id="e-stk-item-128"></a>

### E-STK-ITEM-128 · Barcode preload

`integration` · trigger `called-by: ItemSearch.get_documents_paginated and index_documents_by_name (framework index builds) and prepare_document (single item update)` · applies to Item · confidence high

For each page or named catch-up replace the preload map with requested item codes initialized to empty strings. Fetch child barcodes for those parents and the barcode table field, joining with spaces and trimming after each append. For uncached names fetch individually. Skip rejected base documents, otherwise add folded barcode text. Fold stringified content without collapsing whitespace or replacing URLs and store null as empty.

**Conditions**

- For each page or named catch-up replace the preload map with requested item codes initialized to empty strings.
- Fetch child barcodes for those parents and the barcode table field, joining with spaces and trimming after each append.
- For uncached names fetch individually.
- Skip rejected base documents, otherwise add folded barcode text.
- Fold stringified content without collapsing whitespace or replacing URLs and store null as empty.

**Steps**

1. For each page or named catch-up replace the preload map with requested item codes initialized to empty strings.
2. Fetch child barcodes for those parents and the barcode table field, joining with spaces and trimming after each append.
3. For uncached names fetch individually.
4. Skip rejected base documents, otherwise add folded barcode text.
5. Fold stringified content without collapsing whitespace or replacing URLs and store null as empty.

**Edge cases**

- For each page or named catch-up replace the preload map with requested item codes initialized to empty strings.
- Skip rejected base documents, otherwise add folded barcode text.
- Fold stringified content without collapsing whitespace or replacing URLs and store null as empty.

**Evidence** [item_search.py L120–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L120-L124) `ItemSearch.get_documents_paginated`; [item_search.py L126–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L126-L130) `ItemSearch.index_documents_by_name`; [item_search.py L225–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L225-L241) `get_barcodes_by_item`; [item_search.py L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L149-L154) `ItemSearch.get_barcode_text`; [item_search.py L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L132-L138) `ItemSearch.prepare_document`; [item_search.py L140–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L140-L147) `ItemSearch._process_content`

**Tests cited** `TestBarcodePreload.test_an_item_without_barcodes_is_preloaded`, `TestItemSearchIndex.test_an_item_without_barcodes_is_still_indexed`, `TestItemSearchIndex.test_repeated_spaces_and_urls_match_the_scan`

---

<a id="e-stk-item-129"></a>

### E-STK-ITEM-129 · Match expression

`calculation` · trigger `called-by: build_match_query (get_candidate_item_codes)` · applies to Item · confidence high

Decline narrowing when text contains a backslash. Split on percent and underscore, fold and trim each part and keep lengths of at least three. Return no query if empty. Otherwise double embedded double quotes, double-quote each part and join by logical AND.

**Conditions**

- Decline narrowing when text contains a backslash.
- Return no query if empty.
- Otherwise double embedded double quotes, double-quote each part and join by logical AND.

**Steps**

1. Decline narrowing when text contains a backslash.
2. Split on percent and underscore, fold and trim each part and keep lengths of at least three.
3. Return no query if empty.
4. Otherwise double embedded double quotes, double-quote each part and join by logical AND.

**Edge cases**

- Return no query if empty.
- Otherwise double embedded double quotes, double-quote each part and join by logical AND.

**Formula**

All usable fragments must match.

**Evidence** [item_search.py L207–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L207-L217) `build_match_query`; [item_search.py L220–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L220-L222) `quote_fragment`; [item_search.py L10–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L10-L12) `<module>`

**Tests cited** `TestBuildMatchQuery.test_quotes_the_term`, `TestBuildMatchQuery.test_escapes_embedded_quotes`, `TestBuildMatchQuery.test_skips_terms_shorter_than_a_trigram`, `TestBuildMatchQuery.test_splits_on_like_wildcards`, `TestBuildMatchQuery.test_skips_terms_with_no_usable_fragment`, `TestBuildMatchQuery.test_skips_escaped_terms`

---

<a id="e-stk-item-130"></a>

### E-STK-ITEM-130 · Narrowing the item search, with fallback to a full scan

`integration` · trigger `called-by: get_item_search_candidates (item_query, the item picker search)` · applies to Item · confidence high

The index gives no restriction (the search scans as usual) when it is disabled or absent, when any searched field is not indexed, when the text yields no usable fragment, when the lookup fails, or when the number of matches reaches 25000. Otherwise the matching names restrict the item picker query, which still applies all its own conditions; an empty answer returns no rows at once. The picker also searches `description` when the estimated item count is below 50000, and that field then has to be indexed for the index to be used.

**Steps**

1. Check availability and that all searched fields are indexed.
2. Build the match expression ([E-STK-ITEM-129](/kb/rules/e-stk-item-2/#e-stk-item-129)).
3. Read matching names, without ordering, up to the limit.
4. Any error is logged and treated as no restriction.

**Evidence** [item_search.py L166–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L166-L188) `ItemSearch.get_candidate_item_codes`; [item_search.py L190–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L190-L204) `ItemSearch.run_match`; [item_search.py L285–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L285-L290) `get_item_search_candidates`; [item_search.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L11-L11) `<module>`; [queries.py L307–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L307-L320) `item_query`

**Tests cited** `TestItemSearchIndex.test_a_broken_index_falls_back_to_the_scan`, `TestItemSearchIndex.test_a_search_field_outside_the_index_is_refused`, `TestItemSearchIndex.test_candidates_are_a_superset_of_the_scan`, `TestItemSearchIndex.test_no_candidates_returns_no_rows`

---

<a id="e-stk-item-131"></a>

### E-STK-ITEM-131 · Keeping the search index current

`automation` · trigger `on_update, after_rename and on_trash of Item` · applies to Item · confidence high

Every Item save, including one that changes only barcodes, and every rename re-indexes the item when the index is enabled and exists. After a rename the new name is indexed before the old one is removed. If writing fails, the error is logged and the whole index file is dropped (a failed drop is only logged), without blocking the save. Deleting an item removes its entry through the framework's document hook, where errors are only logged.

**Porting notes**

- A separate index file per server can give different search answers on different servers.

**Evidence** [item_search.py L244–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L244-L250) `reindex_item`; [item_search.py L253–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L253-L256) `reindex_renamed_item`; [item_search.py L259–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L259-L282) `queue_item`; [hooks.py L440–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L440-L443) `<module>`; [sqlite_search.py L2079–2104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/search/sqlite_search.py#L2079-L2104) `delete_doc_index`; [hooks.py L243–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L243-L246) `<module>`

**Tests cited** `TestItemSearchIndex.test_item_search_is_registered_for_the_lifecycle`, `TestItemSearchIndex.test_a_barcode_added_after_the_build_is_searchable`, `TestItemSearchIndex.test_a_new_item_is_searchable_immediately`, `TestItemSearchIndex.test_a_renamed_item_is_searchable_under_the_new_name`, `TestItemSearchIndex.test_an_index_write_failure_saves_the_item_and_drops_the_index`

---

<a id="e-stk-item-132"></a>

### E-STK-ITEM-132 · Alternative items must be compatible

`validation` · trigger `validate` · applies to Item Alternative · confidence high

When both `item_code` and `alternative_item_code` are present, the source item must have `allow_alternative_item`, the two codes must differ, and both items must agree on `is_stock_item`. Differences in `include_item_in_manufacturing`, `has_serial_no`, `has_batch_no` or `allow_alternative_item` only raise a warning.

**Conditions**

- Nothing is checked when either code is empty.

**Refused when**

- Refused when the source item does not allow alternatives.
- Refused when the alternative is the item itself.
- Refused when `is_stock_item` differs between the two items.

**Evidence** [item_alternative.py L28–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L28-L34) `ItemAlternative.validate`; [item_alternative.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L36-L38) `ItemAlternative.has_alternative_item`; [item_alternative.py L40–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L40-L68) `ItemAlternative.validate_alternative_item`

**Tests cited** `TestItemAlternative.test_item_and_alternative_item_are_mandatory`

---

<a id="e-stk-item-133"></a>

### E-STK-ITEM-133 · Direction approval

`validation` · trigger `validate` · applies to Item Alternative · confidence high

The source item is checked again for `allow_alternative_item`; for a two-way record the alternative item must have it too. A second record with the same ordered pair of item and alternative, other than this one, is refused. A record holding the reverse pair is not treated as a duplicate, even when one of them is two-way.

**Steps**

1. Recheck that the source permits alternatives and reject otherwise.
2. For two-way substitution require the alternative's approval too.
3. Reject another record with the same ordered pair, excluding the current name.

**Refused when**

- Refused when the source item does not allow alternatives.
- Refused when the record is two-way and the alternative item does not allow alternatives.
- Refused when the same ordered pair already exists.

**Edge cases**

- Recheck that the source permits alternatives and reject otherwise.

**Evidence** [item_alternative.py L70–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L70-L75) `ItemAlternative.validate_alternative_item`; [item_alternative.py L77–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L77-L86) `ItemAlternative.validate_duplicate`

---

<a id="e-stk-item-134"></a>

### E-STK-ITEM-134 · Which substitutions are approved

`integration` · trigger `called-by: get_alternative_item_pairs (Stock Entry validation of alternative item rows)` · applies to Item Alternative, Stock Entry · confidence high

For a set of original items, the approved pairs are every (item, alternative) record whose item is in the set, plus both directions of two-way records that touch the set from either side. An empty set gives no pairs. A Stock Entry row that declares an original item is refused unless the pair (original item, row item) is approved.

**Refused when**

- Refused when a Stock Entry row uses an item that is not an approved alternative of its original item.

**Evidence** [item_alternative.py L89–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L89-L109) `get_alternative_item_pairs`; [stock_entry.py L1644–1654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1644-L1654) `StockEntry.validate_alternative_item_rows`

---

<a id="e-stk-item-135"></a>

### E-STK-ITEM-135 · Alternative item picker

`permission` · trigger `api:erpnext.stock.doctype.item_alternative.item_alternative.get_alternative_items (alternate item dialog)` · applies to Item Alternative · confidence high

The search requires permission on the Item being substituted. It returns the alternative codes recorded for that item, united with the source codes of two-way records that name it as the alternative, keeping codes that contain the typed text, with the given offset and page length applied to the combined result and no explicit ordering. Disabled items are not filtered out.

**Refused when**

- Refused when the user may not access the filtered Item.

**Evidence** [item_alternative.py L114–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L114-L125) `get_alternative_items`; [utils.js L688–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L688-L695) `<module>`

**Tests cited** `TestItemAlternative.test_get_alternative_items_needs_item_read_permission`

---

<a id="e-stk-item-136"></a>

### E-STK-ITEM-136 · Numeric mode lock

`validation` · trigger `validate` · applies to Item Attribute · confidence high

Reset the attribute value flag before checking mode, numeric parameters and duplicates. On edits changing numeric mode reject if even one attribute row joins an Item with nonempty template, identifying the used attribute.

**Conditions**

- Reset the attribute value flag before checking mode, numeric parameters and duplicates.
- On edits changing numeric mode reject if even one attribute row joins an Item with nonempty template, identifying the used attribute.

**Refused when**

- On edits changing numeric mode reject if even one attribute row joins an Item with nonempty template, identifying the used attribute.

**Evidence** [item_attribute.py L43–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L43-L47) `ItemAttribute.validate`; [item_attribute.py L100–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L100-L109) `ItemAttribute.validate_numeric_change`; [item_attribute.py L67–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L67-L78) `ItemAttribute.get_variants_using_attribute`

**Tests cited** `TestItemAttribute.test_numeric_values_cannot_change_while_used_by_variants`

---

<a id="e-stk-item-137"></a>

### E-STK-ITEM-137 · Numeric range

`validation` · trigger `validate` · applies to Item Attribute · confidence high

For numeric mode clear enumerated values. Reject null endpoints and request both. Reject floating lower bound greater than or equal to upper bound. Reject nonpositive floating increment. In other modes set both bounds and increment to zero.

**Conditions**

- For numeric mode clear enumerated values.
- Reject null endpoints and request both.
- Reject floating lower bound greater than or equal to upper bound.
- Reject nonpositive floating increment.

**Steps**

1. For numeric mode clear enumerated values.
2. Reject null endpoints and request both.
3. Reject floating lower bound greater than or equal to upper bound.
4. Reject nonpositive floating increment.
5. In other modes set both bounds and increment to zero.

**Refused when**

- Reject null endpoints and request both.
- Reject floating lower bound greater than or equal to upper bound.
- Reject nonpositive floating increment.

**Edge cases**

- Reject null endpoints and request both.
- Reject nonpositive floating increment.
- In other modes set both bounds and increment to zero.

**Evidence** [item_attribute.py L111–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L111-L123) `ItemAttribute.validate_numeric`

**Tests cited** `TestItemAttribute.test_numeric_item_attribute`

---

<a id="e-stk-item-138"></a>

### E-STK-ITEM-138 · Choice uniqueness

`validation` · trigger `validate` · applies to Item Attribute · confidence high

Compare rows independently by lowercase value and lowercase abbreviation. Reject any repeated value by name. Reject any repeated abbreviation by name.

**Conditions**

- Reject any repeated value by name.
- Reject any repeated abbreviation by name.

**Steps**

1. Compare rows independently by lowercase value and lowercase abbreviation.
2. Reject any repeated value by name.
3. Reject any repeated abbreviation by name.

**Refused when**

- Reject any repeated value by name.
- Reject any repeated abbreviation by name.

**Evidence** [item_attribute.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L125-L136) `ItemAttribute.validate_duplication`

---

<a id="e-stk-item-139"></a>

### E-STK-ITEM-139 · Effects of editing an Item Attribute on variants

`automation` · trigger `on_update` · applies to Item Attribute · confidence high

Saving an Item Attribute first propagates renamed values ([E-STK-ITEM-462](/kb/rules/e-stk-item-4/#e-stk-item-462)) and renamed abbreviations ([E-STK-ITEM-463](/kb/rules/e-stk-item-4/#e-stk-item-463)), then rechecks variants, then copies the disabled flag. Variants are Item attribute rows of items with a non-empty `variant_of`. For a numeric attribute every variant value is rechecked against range and increment; otherwise only variants holding a value removed since the previous save are checked, and such a removal is refused. For a new attribute, or when `disabled` changed, the flag is written to every attribute row with this attribute name, template rows included.

**Refused when**

- Refused when a variant holds a removed value.
- Refused when an existing numeric variant value no longer fits the new range or increment.

**Edge cases**

- Variants holding custom values that were never in the list do not block edits.

**Evidence** [item_attribute.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L53) `ItemAttribute.on_update`; [item_attribute.py L55–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L55-L65) `ItemAttribute.set_enabled_disabled_in_items`; [item_attribute.py L80–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L80-L91) `ItemAttribute.validate_exising_items`; [item_attribute.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L93-L98) `ItemAttribute.get_removed_attribute_values`; [item_attribute.py L67–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L67-L78) `ItemAttribute.get_variants_using_attribute`; [item_variant.py L289–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L289-L317) `validate_item_attribute_value`; [item_variant.py L140–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L140-L174) `validate_is_incremental`

**Tests cited** `TestItem.test_rename_attribute_value_updates_variants`, `TestItem.test_swapped_attribute_value_renames_update_variants`, `TestItem.test_rename_attribute_abbr_updates_variant_item_code`, `TestItemAttribute.test_validate_existing_items_finds_variants`, `TestItemAttribute.test_custom_variant_value_does_not_block_attribute_edits`, `TestItemAttribute.test_used_value_cannot_be_removed_when_rename_allowed`

---

<a id="e-stk-item-140"></a>

### E-STK-ITEM-140 · Daily production

`calculation` · trigger `validate` · applies to Item Lead Time · confidence high

Store integer shift hours times integer workstations times integer shifts as workstation hours. If both this and integer manufacturing minutes are nonzero compute unrounded units. Otherwise use zero only on edits changing any of those four inputs and leave units and capacity untouched in other cases. When recalculating, truncate the displayed units to an integer and round the yield-adjusted capacity upward using the unrounded units.

**Conditions**

- If both this and integer manufacturing minutes are nonzero compute unrounded units.
- Otherwise use zero only on edits changing any of those four inputs and leave units and capacity untouched in other cases.
- When recalculating, truncate the displayed units to an integer and round the yield-adjusted capacity upward using the unrounded units.

**Steps**

1. Store integer shift hours times integer workstations times integer shifts as workstation hours.
2. If both this and integer manufacturing minutes are nonzero compute unrounded units.
3. Otherwise use zero only on edits changing any of those four inputs and leave units and capacity untouched in other cases.
4. When recalculating, truncate the displayed units to an integer and round the yield-adjusted capacity upward using the unrounded units.

**Edge cases**

- Otherwise use zero only on edits changing any of those four inputs and leave units and capacity untouched in other cases.

**Formula**

Units = workstation hours / manufacturing minutes × 60. Capacity = ceiling(daily yield × units / 100).

**Evidence** [item_lead_time.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L39-L40) `ItemLeadTime.validate`; [item_lead_time.py L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L42-L54) `ItemLeadTime.set_capacity_per_day`; [item_lead_time.py L56–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L56-L59) `ItemLeadTime.has_manufacturing_inputs_changed`; [item_lead_time.py L7–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L7-L12) `<module>`

**Tests cited** `TestItemLeadTime.test_capacity_is_computed_and_negative_times_refused`, `TestItemLeadTime.test_capacity_uses_unrounded_units_and_clears_with_inputs`

---

<a id="e-stk-item-141"></a>

### E-STK-ITEM-141 · Part uniqueness

`validation` · trigger `validate` · applies to Item Manufacturer · confidence high

Before default processing reject another record with the same item, manufacturer and part number, excluding the current name and identifying the item and manufacturer.

**Conditions**

- Before default processing reject another record with the same item, manufacturer and part number, excluding the current name and identifying the item and manufacturer.

**Refused when**

- Before default processing reject another record with the same item, manufacturer and part number, excluding the current name and identifying the item and manufacturer.

**Evidence** [item_manufacturer.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L29-L31) `ItemManufacturer.validate`; [item_manufacturer.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L37-L50) `ItemManufacturer.validate_duplicate_entry`

**Tests cited** `TestItemManufacturer.test_editing_row_into_duplicate_is_refused`

---

<a id="e-stk-item-142"></a>

### E-STK-ITEM-142 · Default lifecycle

`state` · trigger `validate` · applies to Item Manufacturer · confidence high

When the previous row was default and default status, item, manufacturer or part changed, clear both old item fields only if both still match the old pair. Apply the same cleanup when trashing a default. For a current default invoke framework default selection by item and write manufacturer and part to the item. Require Item write access for each write including clearing. Default selection directly unsets `is_default` on every other mapping for the same item.

**Conditions**

- When the previous row was default and default status, item, manufacturer or part changed, clear both old item fields only if both still match the old pair.
- Apply the same cleanup when trashing a default.
- For a current default invoke framework default selection by item and write manufacturer and part to the item.
- Require Item write access for each write including clearing.
- Default selection directly unsets `is_default` on every other mapping for the same item.

**Steps**

1. When the previous row was default and default status, item, manufacturer or part changed, clear both old item fields only if both still match the old pair.
2. Apply the same cleanup when trashing a default.
3. For a current default invoke framework default selection by item and write manufacturer and part to the item.
4. Require Item write access for each write including clearing.
5. Default selection directly unsets `is_default` on every other mapping for the same item.

**Refused when**

- Require Item write access for each write including clearing. If access is missing, deny the operation with a permission error.

**Edge cases**

- A default row re-applies the values on every save, so even an unchanged re-save needs write access on the item.
- An item whose stored manufacturer pair differs from the old row is not cleared.

**Evidence** [item_manufacturer.py L52–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L52-L61) `ItemManufacturer.manage_default_item_manufacturer`; [item_manufacturer.py L63–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L63-L65) `ItemManufacturer.has_default_changed`; [item_manufacturer.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L67-L72) `ItemManufacturer.clear_item_default`; [item_manufacturer.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L74-L80) `ItemManufacturer.set_item_default`; [item_manufacturer.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L33-L35) `ItemManufacturer.on_trash`; [__init__.py L26–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L26-L35) `set_default`

**Tests cited** `TestItemManufacturer.test_editing_default_row_clears_old_item_default`, `TestItemManufacturer.test_moving_default_row_clears_only_old_item_default`, `TestItemManufacturer.test_moving_row_as_default_updates_both_items`, `TestItemManufacturer.test_deleting_default_row_clears_item_default`, `TestItemManufacturer.test_default_needs_item_write_permission`

---

<a id="e-stk-item-143"></a>

### E-STK-ITEM-143 · Manufacturer part number lookup

`permission` · trigger `api:erpnext.stock.doctype.item_manufacturer.item_manufacturer.get_item_manufacturer_part_no (buying form); called-by: _get_item_manufacturer_part_no (item details, buying documents)` · applies to Item Manufacturer · confidence high

The public method requires permission on the supplied item and then returns one `manufacturer_part_no` of an Item Manufacturer row matching item and manufacturer, with no preference for the default row and no defined order. The buying form writes a non-empty result into the row when the manufacturer is changed. Server callers use the internal lookup without this permission check (see [E-STK-ITEM-233](/kb/rules/e-stk-item-2/#e-stk-item-233) and [E-STK-ITEM-509](/kb/rules/e-stk-item-5/#e-stk-item-509)).

**Refused when**

- Refused by the public method when the user may not access the item.

**Edge cases**

- The internal lookup returns one part number matching item and manufacturer without filtering for default or imposing a tie order.

**Evidence** [item_manufacturer.py L84–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L84-L86) `get_item_manufacturer_part_no`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`; [buying.js L411–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L411-L429) `<module>`

**Tests cited** `TestItemManufacturer.test_purchase_order_part_no_follows_manufacturer`, `TestItemManufacturer.test_part_no_needs_item_read_permission`, `TestItemManufacturer.test_part_no_applies_item_user_permission`

---

<a id="e-stk-item-144"></a>

### E-STK-ITEM-144 · Price prerequisites

`validation` · trigger `validate` · applies to Item Price · confidence high

Reject a missing item and identify it. Reject a supplied unit without an Item conversion row for this item and unit. Check start and end dates before list, party, item text, batch, duplicate and template checks. If both dates exist reject an end earlier than the start. Missing dates and equal dates pass this comparison.

**Conditions**

- Reject a missing item and identify it.
- Reject a supplied unit without an Item conversion row for this item and unit.
- Check start and end dates before list, party, item text, batch, duplicate and template checks.
- If both dates exist reject an end earlier than the start. Missing dates and equal dates pass this comparison.
- If both dates exist reject an end earlier than the start.
- Missing dates and equal dates pass this comparison.

**Steps**

1. Reject a missing item and identify it.
2. Reject a supplied unit without an Item conversion row for this item and unit.
3. Check start and end dates before list, party, item text, batch, duplicate and template checks.
4. If both dates exist reject an end earlier than the start. Missing dates and equal dates pass this comparison.

**Refused when**

- Refused when the item does not exist.
- Refused when a unit is given that has no conversion row on the item.
- Refused when both dates are set and the end date is earlier than the start date.

**Edge cases**

- Reject a missing item and identify it.
- Missing dates and equal dates pass this comparison.

**Evidence** [item_price.py L46–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L46-L54) `ItemPrice.validate`; [item_price.py L56–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L56-L63) `ItemPrice.validate_item`; [document.py L2272–2295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2295) `Document.validate_from_to_dates`

**Tests cited** `TestItemPrice.test_dates_validation_error`, `TestItemPrice.test_invalid_item`

---

<a id="e-stk-item-145"></a>

### E-STK-ITEM-145 · Price attributes

`defaulting` · trigger `validate` · applies to Item Price · confidence high

For a supplied list reject a missing or disabled list and identify it. Copy buying, selling and currency from the enabled list. Clear supplier for selling-only and customer for buying-only, retaining both on dual lists. Refresh name and description from the item when given.

**Conditions**

- For a supplied list reject a missing or disabled list and identify it.
- Clear supplier for selling-only and customer for buying-only, retaining both on dual lists.
- Refresh name and description from the item when given.
- Copy buying, selling and currency from the enabled list.

**Steps**

1. For a supplied list reject a missing or disabled list and identify it.
2. Copy buying, selling and currency from the enabled list.
3. Clear supplier for selling-only and customer for buying-only, retaining both on dual lists.
4. Refresh name and description from the item when given.

**Refused when**

- For a supplied list reject a missing or disabled list and identify it.

**Edge cases**

- For a supplied list reject a missing or disabled list and identify it.

**Evidence** [item_price.py L65–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L65-L75) `ItemPrice.update_price_list_details`; [item_price.py L123–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L123-L127) `ItemPrice.clear_party_not_applicable`; [item_price.py L77–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L77-L81) `ItemPrice.update_item_details`

**Tests cited** `TestItemPrice.test_invalid_price_list`

---

<a id="e-stk-item-146"></a>

### E-STK-ITEM-146 · Batch and template

`validation` · trigger `validate` · applies to Item Price · confidence high

Reject a supplied batch whose stored item differs from the selected code. Reject pricing any item marked as having variants.

**Conditions**

- Reject a supplied batch whose stored item differs from the selected code.
- Reject pricing any item marked as having variants.

**Refused when**

- Reject a supplied batch whose stored item differs from the selected code.
- Reject pricing any item marked as having variants.

**Evidence** [item_price.py L129–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L129-L133) `ItemPrice.validate_batch`; [item_price.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L83-L87) `ItemPrice.validate_item_template`

**Tests cited** `TestItemPrice.test_template_item_price`

---

<a id="e-stk-item-147"></a>

### E-STK-ITEM-147 · Duplicate price identity

`validation` · trigger `validate` · applies to Item Price · confidence high

Reject another price for the same item and list matching unit, `valid_from`, customer, supplier, batch and packing quantity, reporting duplicate pricing dimensions. Match truthy values exactly and falsy ones to null or empty text after casting, or null or zero for packing. End date, currency and rate are outside the comparison.

**Conditions**

- Reject another price for the same item and list matching unit, `valid_from`, customer, supplier, batch and packing quantity, reporting duplicate pricing dimensions.
- Match truthy values exactly and falsy ones to null or empty text after casting, or null or zero for packing.
- End date, currency and rate are outside the comparison.

**Steps**

1. Reject another price for the same item and list matching unit, `valid_from`, customer, supplier, batch and packing quantity, reporting duplicate pricing dimensions.
2. Match truthy values exactly and falsy ones to null or empty text after casting, or null or zero for packing.
3. End date, currency and rate are outside the comparison.

**Refused when**

- Reject another price for the same item and list matching unit, `valid_from`, customer, supplier, batch and packing quantity, reporting duplicate pricing dimensions.

**Edge cases**

- Match truthy values exactly and falsy ones to null or empty text after casting, or null or zero for packing.

**Evidence** [item_price.py L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L89-L96) `ItemPrice.check_duplicates`; [item_price.py L98–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L98-L115) `ItemPrice.get_duplicate_price_query`; [item_price.py L117–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L117-L121) `ItemPrice.get_match_condition`

**Tests cited** `TestItemPrice.test_duplicate_item`, `TestItemPrice.test_empty_duplicate_validation`, `TestItemPrice.test_duplicate_check_gaps`

---

<a id="e-stk-item-148"></a>

### E-STK-ITEM-148 · Price reference

`state` · trigger `before_save` · applies to Item Price · confidence high

Store the customer as reference when present and otherwise store the supplier, including an empty supplier.

**Conditions**

- Store the customer as reference when present and otherwise store the supplier, including an empty supplier.

**Edge cases**

- Store the customer as reference when present and otherwise store the supplier, including an empty supplier.

**Evidence** [item_price.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L135-L136) `ItemPrice.before_save`

---

<a id="e-stk-item-149"></a>

### E-STK-ITEM-149 · Cost eligibility

`validation` · trigger `validate` · applies to Item Standard Cost · confidence high

Reject a nonstock item by code. Reject an effective valuation method other than Standard Cost for this item and company. Check date then rate. Only on new records warn that submission will block earlier stock dates. A missing item method inherits the selected company method.

**Conditions**

- Reject a nonstock item by code.
- Reject an effective valuation method other than Standard Cost for this item and company.
- Only on new records warn that submission will block earlier stock dates.
- A missing item method inherits the selected company method.

**Steps**

1. Reject a nonstock item by code.
2. Reject an effective valuation method other than Standard Cost for this item and company.
3. Check date then rate.
4. Only on new records warn that submission will block earlier stock dates.
5. A missing item method inherits the selected company method.

**Refused when**

- Reject a nonstock item by code.
- Reject an effective valuation method other than Standard Cost for this item and company.

**Edge cases**

- A missing item method inherits the selected company method.

**Evidence** [item_standard_cost.py L33–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L33-L37) `ItemStandardCost.validate`; [item_standard_cost.py L87–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L87-L96) `ItemStandardCost.validate_item`; [item_standard_cost.py L69–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L69-L85) `ItemStandardCost.warn_backdated_transactions_will_be_blocked`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Tests cited** `TestItemStandardCost.test_only_for_standard_cost_items`

---

<a id="e-stk-item-150"></a>

### E-STK-ITEM-150 · Rate chronology

`validation` · trigger `validate` · applies to Item Standard Cost · confidence high

Reject dates after today. Reject dates on or before the latest other submitted rate for this item and company and identify that record. Take one ordered by descending effective date then creation.

**Conditions**

- Reject dates after today.
- Reject dates on or before the latest other submitted rate for this item and company and identify that record.

**Steps**

1. Reject dates after today.
2. Reject dates on or before the latest other submitted rate for this item and company and identify that record.
3. Take one ordered by descending effective date then creation.

**Refused when**

- Reject dates after today.
- Reject dates on or before the latest other submitted rate for this item and company and identify that record.

**Evidence** [item_standard_cost.py L98–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L98-L112) `ItemStandardCost.validate_effective_date`; [item_standard_cost.py L303–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L303-L316) `ItemStandardCost.get_last_standard_cost`

**Tests cited** `TestItemStandardCost.test_future_effective_date_blocked`

---

<a id="e-stk-item-151"></a>

### E-STK-ITEM-151 · First cost

`validation` · trigger `validate` · applies to Item Standard Cost · confidence high

Reject a floating standard rate at or below zero. Without another submitted rate reject any uncancelled ledger entry for this item and company and require setup before stock activity.

**Conditions**

- Reject a floating standard rate at or below zero.
- Without another submitted rate reject any uncancelled ledger entry for this item and company and require setup before stock activity.

**Refused when**

- Reject a floating standard rate at or below zero.
- Without another submitted rate reject any uncancelled ledger entry for this item and company and require setup before stock activity.

**Edge cases**

- Reject a floating standard rate at or below zero.

**Evidence** [item_standard_cost.py L114–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L114-L127) `ItemStandardCost.validate_rate`; [item_standard_cost.py L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L329-L335) `ItemStandardCost.has_any_sle`

**Tests cited** `TestItemStandardCost.test_rate_must_be_positive`, `TestItemStandardCost.test_first_record_requires_no_stock_ledger_entry`

---

<a id="e-stk-item-152"></a>

### E-STK-ITEM-152 · Later cost cutoff

`validation` · trigger `validate` · applies to Item Standard Cost · confidence high

On subsequent rates reject effective dates before the maximum uncancelled posting date for this item and company, reporting that date. Equal dates and absent movements pass.

**Conditions**

- On subsequent rates reject effective dates before the maximum uncancelled posting date for this item and company, reporting that date.
- Equal dates and absent movements pass.

**Refused when**

- On subsequent rates reject effective dates before the maximum uncancelled posting date for this item and company, reporting that date.

**Edge cases**

- Equal dates and absent movements pass.

**Evidence** [item_standard_cost.py L129–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L129-L137) `ItemStandardCost.validate_rate`; [item_standard_cost.py L318–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L318-L327) `ItemStandardCost.get_last_sle_date`

---

<a id="e-stk-item-153"></a>

### E-STK-ITEM-153 · Negative warehouse balances

`validation` · trigger `before_submit` · applies to Item Standard Cost · confidence high

Join item bins with company warehouses and consider only nonzero actual balances. Overlay quantities from the linked reconciliation's matching item rows keyed by warehouse, last returned row winning, or none without a link. Reject any resulting floating negative quantities and list warehouses requiring correction.

**Conditions**

- Join item bins with company warehouses and consider only nonzero actual balances.
- Overlay quantities from the linked reconciliation's matching item rows keyed by warehouse, last returned row winning, or none without a link.
- Reject any resulting floating negative quantities and list warehouses requiring correction.

**Steps**

1. Join item bins with company warehouses and consider only nonzero actual balances.
2. Overlay quantities from the linked reconciliation's matching item rows keyed by warehouse, last returned row winning, or none without a link.
3. Reject any resulting floating negative quantities and list warehouses requiring correction.

**Refused when**

- Reject any resulting floating negative quantities and list warehouses requiring correction.

**Edge cases**

- Overlay quantities from the linked reconciliation's matching item rows keyed by warehouse, last returned row winning, or none without a link.
- Reject any resulting floating negative quantities and list warehouses requiring correction.

**Evidence** [item_standard_cost.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L39-L40) `ItemStandardCost.before_submit`; [item_standard_cost.py L42–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L42-L56) `ItemStandardCost.validate_no_negative_stock`; [item_standard_cost.py L58–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L58-L67) `ItemStandardCost.get_source_reconciliation_qty`; [item_standard_cost.py L288–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L288-L301) `ItemStandardCost.get_warehouse_wise_balance`

**Tests cited** `TestItemStandardCost.test_negative_stock_gives_clear_message`, `TestItemStandardCost.test_source_reconciliation_can_correct_negative_stock_with_new_rate`

---

<a id="e-stk-item-154"></a>

### E-STK-ITEM-154 · Activate rate

`state` · trigger `on_submit` · applies to Item Standard Cost · confidence high

Remove all request-cache results for standard rate lookup if a cache exists. A prelinked reconciliation owns revaluation, so only create a new one without a link.

**Conditions**

- Remove all request-cache results for standard rate lookup if a cache exists.
- A prelinked reconciliation owns revaluation, so only create a new one without a link.

**Evidence** [item_standard_cost.py L139–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L139-L150) `ItemStandardCost.on_submit`; [item_standard_cost.py L380–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L380-L385) `clear_item_standard_rate_cache`

**Tests cited** `TestItemStandardCost.test_opening_reconciliation_points_standard_cost_to_itself`, `TestItemStandardCost.test_standard_rate_cache_invalidated_after_submit`

---

<a id="e-stk-item-155"></a>

### E-STK-ITEM-155 · Revalue balances

`state` · trigger `on_submit` · applies to Item Standard Cost · confidence high

Skip revaluation when every warehouse balance is zero or missing. Create one Stock Reconciliation for this company on the effective date at the explicit revaluation time. For each nonzero item bin joined to a company warehouse set actual quantity unchanged, new standard rate and reconcile all serials and batches. Mark `via_item_standard_cost` and `ignore_permissions`, insert and submit then persist the reconciliation link.

**Conditions**

- Skip revaluation when every warehouse balance is zero or missing.
- Create one Stock Reconciliation for this company on the effective date at the explicit revaluation time.
- For each nonzero item bin joined to a company warehouse set actual quantity unchanged, new standard rate and reconcile all serials and batches.

**Steps**

1. Skip revaluation when every warehouse balance is zero or missing.
2. Create one Stock Reconciliation for this company on the effective date at the explicit revaluation time.
3. For each nonzero item bin joined to a company warehouse set actual quantity unchanged, new standard rate and reconcile all serials and batches.
4. Mark `via_item_standard_cost` and `ignore_permissions`, insert and submit then persist the reconciliation link.

**Edge cases**

- Skip revaluation when every warehouse balance is zero or missing.
- For each nonzero item bin joined to a company warehouse set actual quantity unchanged, new standard rate and reconcile all serials and batches.

**Porting notes**

- Submission exceptions propagate within the transaction.

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [item_standard_cost.py L288–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L288-L301) `ItemStandardCost.get_warehouse_wise_balance`; [item_standard_cost.py L338–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L338-L341) `submit_as_system_entry`

**Tests cited** `TestItemStandardCost.test_rate_change_revalues_on_hand_stock`, `TestItemStandardCost.test_accounts_manager_can_change_rate_with_stock_on_hand`, `TestItemStandardCost.test_batched_item_revalued_across_warehouses`, `TestItemStandardCost.test_serialized_item_revalued_across_warehouses`

---

<a id="e-stk-item-156"></a>

### E-STK-ITEM-156 · Revaluation clock

`calculation` · trigger `on_submit` · applies to Item Standard Cost · confidence high

Take the maximum uncancelled ledger posting timestamp for the same item, company and effective day. Use its exact time including microseconds so creation order breaks ties. Without movement use current time.

**Conditions**

- Take the maximum uncancelled ledger posting timestamp for the same item, company and effective day.
- Without movement use current time.

**Steps**

1. Take the maximum uncancelled ledger posting timestamp for the same item, company and effective day.
2. Use its exact time including microseconds so creation order breaks ties.
3. Without movement use current time.

**Formula**

Posting time = time portion of maximum qualifying timestamp or current time.

**Evidence** [item_standard_cost.py L262–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L262-L286) `ItemStandardCost.get_revaluation_posting_time`

**Tests cited** `TestItemStandardCost.test_revaluation_posted_after_same_day_movement`

---

<a id="e-stk-item-157"></a>

### E-STK-ITEM-157 · Reconciliation ownership

`validation` · trigger `before_cancel` · applies to Item Standard Cost · confidence high

Skip ownership checks without a link or with `from_source_reconciliation`. Reject direct cancellation if linked reconciliation creation is strictly earlier than cost creation and instruct cancellation through that reconciliation.

**Conditions**

- Skip ownership checks without a link or with `from_source_reconciliation`.
- Reject direct cancellation if linked reconciliation creation is strictly earlier than cost creation and instruct cancellation through that reconciliation.

**Refused when**

- Reject direct cancellation if linked reconciliation creation is strictly earlier than cost creation and instruct cancellation through that reconciliation.

**Edge cases**

- Reject direct cancellation if linked reconciliation creation is strictly earlier than cost creation and instruct cancellation through that reconciliation.

**Evidence** [item_standard_cost.py L152–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L152-L154) `ItemStandardCost.before_cancel`; [item_standard_cost.py L156–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L156-L168) `ItemStandardCost.validate_revaluation_entry_is_own`

**Tests cited** `TestItemStandardCost.test_reconciliation_created_standard_cost_cannot_be_cancelled_directly`

---

<a id="e-stk-item-158"></a>

### E-STK-ITEM-158 · Activity barrier

`validation` · trigger `before_cancel` · applies to Item Standard Cost · confidence high

Reject cancellation if one live ledger row for the item and company has posting timestamp at or after the start of the effective day and request cancelling such movements first. Exclude the linked voucher number if supplied.

**Conditions**

- Reject cancellation if one live ledger row for the item and company has posting timestamp at or after the start of the effective day and request cancelling such movements first.
- Exclude the linked voucher number if supplied.

**Refused when**

- Reject cancellation if one live ledger row for the item and company has posting timestamp at or after the start of the effective day and request cancelling such movements first.

**Edge cases**

- Reject cancellation if one live ledger row for the item and company has posting timestamp at or after the start of the effective day and request cancelling such movements first.

**Evidence** [item_standard_cost.py L170–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L170-L194) `ItemStandardCost.has_stock_activity_on_or_after_effective_date`; [item_standard_cost.py L196–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L196-L209) `ItemStandardCost.validate_no_stock_activity_on_or_after_effective_date`

**Tests cited** `TestItemStandardCost.test_cancel_allowed_without_stock_activity`, `TestItemStandardCost.test_cancel_blocked_with_stock_activity`

---

<a id="e-stk-item-159"></a>

### E-STK-ITEM-159 · Reverse valuation

`state` · trigger `on_cancel` · applies to Item Standard Cost · confidence high

Clear the request rate cache first. Skip reversal for source-triggered cancellation. Otherwise load any linked reconciliation and cancel it only if submitted, setting `via_item_standard_cost` and `ignore_permissions`.

**Conditions**

- Skip reversal for source-triggered cancellation.
- Otherwise load any linked reconciliation and cancel it only if submitted, setting `via_item_standard_cost` and `ignore_permissions`.

**Steps**

1. Clear the request rate cache first.
2. Skip reversal for source-triggered cancellation.
3. Otherwise load any linked reconciliation and cancel it only if submitted, setting `via_item_standard_cost` and `ignore_permissions`.

**Edge cases**

- Skip reversal for source-triggered cancellation.
- Otherwise load any linked reconciliation and cancel it only if submitted, setting `via_item_standard_cost` and `ignore_permissions`.

**Evidence** [item_standard_cost.py L211–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L211-L227) `ItemStandardCost.on_cancel`; [item_standard_cost.py L380–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L380-L385) `clear_item_standard_rate_cache`

**Tests cited** `TestItemStandardCost.test_cancel_reverses_revaluation`, `TestItemStandardCost.test_opening_reconciliation_cancel_cancels_standard_cost`, `TestItemStandardCost.test_rate_change_reconciliation_cancel_reverts_standard_cost`

---

<a id="e-stk-item-160"></a>

### E-STK-ITEM-160 · Effective standard rate

`integration` · trigger `called-by: get_item_standard_rate (stock ledger valuation, Bin valuation, incoming rate, serial and batch bundles, Stock Reconciliation)` · applies to Item Standard Cost, stock transactions · confidence high

Cache for this request the floating standard rate of the first submitted record for the item and company effective by the requested date or today, sorted by effective date then creation descending. Return null without a match. The separate existence check counts any submitted rate regardless of date.

**Conditions**

- Cache for this request the floating standard rate of the first submitted record for the item and company effective by the requested date or today, sorted by effective date then creation descending.
- Return null without a match.

**Steps**

1. Cache for this request the floating standard rate of the first submitted record for the item and company effective by the requested date or today, sorted by effective date then creation descending.
2. Return null without a match.
3. The separate existence check counts any submitted rate regardless of date.

**Edge cases**

- Return null without a match.

**Evidence** [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [item_standard_cost.py L368–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L368-L377) `has_item_standard_cost`

**Tests cited** `TestItemStandardCost.test_standard_rate_cache_invalidated_after_submit`

---

<a id="e-stk-item-161"></a>

### E-STK-ITEM-161 · Purchase variance account

`defaulting` · trigger `called-by: get_purchase_price_variance_account (accounting entries of Purchase Receipt, Purchase Invoice and Stock Entry material receipts for Standard Cost items)` · applies to Item Standard Cost, Purchase Receipt, Purchase Invoice, Stock Entry · confidence high

The variance account is the first non-empty `purchase_price_variance_account` found in the company defaults of the item, then of its item group, then of its brand, and failing those the Company `default_purchase_price_variance_account`. If there is none, posting is refused.

**Steps**

1. Take the first populated `purchase_price_variance_account` from item, group and brand company defaults in order.
2. Fall back to Company `default_purchase_price_variance_account`.
3. If none exists reject and request an item or company purchase variance account.

**Settings**

- Fall back to Company `default_purchase_price_variance_account`.

**Refused when**

- Refused when no account is configured; the message names the item and company.

**Edge cases**

- If none exists reject and request an item or company purchase variance account.

**Evidence** [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`; [purchase_receipt.py L872–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L872-L877) `PurchaseReceipt.get_divisional_loss_account`

**Tests cited** `TestItemStandardCost.test_pr_books_variance_to_ppv_account`, `TestItemStandardCost.test_pr_throws_without_ppv_account`

---

<a id="e-stk-item-162"></a>

### E-STK-ITEM-162 · Manufacturing variance account

`defaulting` · trigger `called-by: get_manufacturing_variance_account (Stock Entry accounting for Standard Cost finished goods with a non-zero variance)` · applies to Item Standard Cost, Stock Entry · confidence high

The variance account is the first non-empty `manufacturing_variance_account` found in the company defaults of the item, then of its item group, then of its brand, and failing those the Company `default_manufacturing_variance_account`. If there is none, posting is refused. The account is only needed when a finished good row has a non-zero variance.

**Steps**

1. Take the first populated `manufacturing_variance_account` from item, group and brand company defaults in order.
2. Fall back to Company `default_manufacturing_variance_account`.
3. Reject missing configuration and request a manufacturing variance account.

**Settings**

- Fall back to Company `default_manufacturing_variance_account`.

**Refused when**

- Refused when no account is configured; the message names the item and company.

**Edge cases**

- Reject missing configuration and request a manufacturing variance account.

**Evidence** [item_standard_cost.py L405–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L405-L419) `get_manufacturing_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`; [stock_entry.py L3672–3679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3672-L3679) `StockEntry.set_gl_entries_for_manufacturing_variance`

**Tests cited** `TestItemStandardCost.test_manufacturing_variance_books_to_variance_account`, `TestItemStandardCost.test_manufacturing_variance_account_required`

---

<a id="e-stk-item-163"></a>

### E-STK-ITEM-163 · Cost item picker

`permission` · trigger `api:erpnext.stock.doctype.item_standard_cost.item_standard_cost.get_standard_cost_items` · applies to Item Standard Cost · confidence high

Require Item Standard Cost access for the lookup. Reject a supplied company outside applicable user company limits. Use the selected Company's `valuation_method` or, only without company, Stock Settings `valuation_method`. Select enabled stock nontemplates explicitly using Standard Cost and include blank or null methods only for that default. Restrict to unrestricted or company-compatible items for the selected company or permitted set if present. Match search field or item name by substring, prioritize matching document names then sort by name and page by limit and offset, returning code and display name.

**Conditions**

- Require Item Standard Cost access for the lookup.
- Reject a supplied company outside applicable user company limits.
- Use the selected Company's `valuation_method` or, only without company, Stock Settings `valuation_method`.
- Select enabled stock nontemplates explicitly using Standard Cost and include blank or null methods only for that default.
- Restrict to unrestricted or company-compatible items for the selected company or permitted set if present.

**Steps**

1. Require Item Standard Cost access for the lookup.
2. Reject a supplied company outside applicable user company limits.
3. Use the selected Company's `valuation_method` or, only without company, Stock Settings `valuation_method`.
4. Select enabled stock nontemplates explicitly using Standard Cost and include blank or null methods only for that default.
5. Restrict to unrestricted or company-compatible items for the selected company or permitted set if present.
6. Match search field or item name by substring, prioritize matching document names then sort by name and page by limit and offset, returning code and display name.

**Settings**

- Use the selected Company's `valuation_method` or, only without company, Stock Settings `valuation_method`.

**Refused when**

- Refused when the user lacks permission on Item Standard Cost.
- Refused when the requested company is outside the user's allowed companies.

**Edge cases**

- Select enabled stock nontemplates explicitly using Standard Cost and include blank or null methods only for that default.

**Evidence** [item_standard_cost.py L438–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L438-L489) `get_standard_cost_items`

**Tests cited** `TestItemStandardCost.test_item_link_query_lists_only_standard_cost_items`

---

<a id="e-stk-item-164"></a>

### E-STK-ITEM-164 · Default copy set

`defaulting` · trigger `called-by: ItemVariantSettings.set_default_fields (setup wizard and install fixtures)` · applies to Item Variant Settings · confidence high

Rebuild the list from Item metadata in order, skipping `no_copy`, HTML, section and column breaks, buttons and Read Only fields. Exclude series, code, name, website publication, standard rate, opening stock, image, description, template reference, valuation rate, barcodes, template flag and attributes.

**Conditions**

- Rebuild the list from Item metadata in order, skipping `no_copy`, HTML, section and column breaks, buttons and Read Only fields.

**Evidence** [item_variant_settings.py L34–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L34-L59) `ItemVariantSettings.set_default_fields`; [defaults_setup.py L60–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/defaults_setup.py#L60-L64) `set_no_copy_fields_in_variant_settings`

---

<a id="e-stk-item-165"></a>

### E-STK-ITEM-165 · Forbidden copies

`validation` · trigger `validate` · applies to Item Variant Settings · confidence high

Reject any copy row naming barcodes, attributes, `has_variants` or `variant_of` and identify the field. The cleanup routine filters those rows out and saves the settings.

**Conditions**

- Reject any copy row naming barcodes, attributes, `has_variants` or `variant_of` and identify the field.

**Refused when**

- Reject any copy row naming barcodes, attributes, `has_variants` or `variant_of` and identify the field.

**Evidence** [item_variant_settings.py L61–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L61-L68) `ItemVariantSettings.remove_invalid_fields_for_copy_fields_in_variants`; [item_variant_settings.py L70–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L70-L75) `ItemVariantSettings.validate`; [item_variant_settings.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L27-L32) `<module>`

**Tests cited** `TestItemVariantSettings.test_unsafe_fields_cannot_be_copied_to_variants`

---

<a id="e-stk-item-166"></a>

### E-STK-ITEM-166 · Price list identity

`validation` · trigger `validate` · applies to Price List · confidence high

Reject when both buying and selling convert to zero. For an existing currency change reject any linked Item Price, report the count and advise creating a separate list.

**Conditions**

- Reject when both buying and selling convert to zero.
- For an existing currency change reject any linked Item Price, report the count and advise creating a separate list.

**Refused when**

- Reject when both buying and selling convert to zero.
- For an existing currency change reject any linked Item Price, report the count and advise creating a separate list.

**Edge cases**

- Reject when both buying and selling convert to zero.

**Evidence** [price_list.py L44–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L44-L50) `PriceList.validate`; [price_list.py L72–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L72-L86) `PriceList.validate_currency_change`

**Tests cited** `TestPriceList.test_currency_cannot_change_while_list_has_prices`

---

<a id="e-stk-item-167"></a>

### E-STK-ITEM-167 · Preserve default applicability

`validation` · trigger `validate` · applies to Price List · confidence high

Only on edits removing an active side check corresponding Selling or Buying Settings first. For selling then check Customer, Customer Group and POS Profile, for buying check Supplier. Reject a match naming the first default holder and side to retain.

**Conditions**

- Only on edits removing an active side check corresponding Selling or Buying Settings first.
- For selling then check Customer, Customer Group and POS Profile, for buying check Supplier.
- Reject a match naming the first default holder and side to retain.

**Steps**

1. Only on edits removing an active side check corresponding Selling or Buying Settings first.
2. For selling then check Customer, Customer Group and POS Profile, for buying check Supplier.
3. Reject a match naming the first default holder and side to retain.

**Settings**

- Only on edits removing an active side check corresponding Selling or Buying Settings first.

**Refused when**

- Reject a match naming the first default holder and side to retain.

**Evidence** [price_list.py L52–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L52-L61) `PriceList.validate_side_not_used_as_default`; [price_list.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L63-L70) `PriceList.get_doctype_using_as_default`; [price_list.py L10–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L10-L21) `<module>`; [price_list.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L157-L158) `get_price_list_side_label`

**Tests cited** `TestPriceList.test_selling_cannot_be_removed_while_customer_default`, `TestPriceList.test_selling_cannot_be_removed_while_pos_profile_default`

---

<a id="e-stk-item-168"></a>

### E-STK-ITEM-168 · Fill list defaults

`defaulting` · trigger `on_update` · applies to Price List · confidence high

For selling lists fill a missing Selling Settings `selling_price_list`. Only for buying lists without selling fill a missing Buying Settings `buying_price_list`. Never replace an existing default.

**Conditions**

- For selling lists fill a missing Selling Settings `selling_price_list`.
- Only for buying lists without selling fill a missing Buying Settings `buying_price_list`.

**Steps**

1. For selling lists fill a missing Selling Settings `selling_price_list`.
2. Only for buying lists without selling fill a missing Buying Settings `buying_price_list`.
3. Never replace an existing default.

**Settings**

- For selling lists fill a missing Selling Settings `selling_price_list`.
- Only for buying lists without selling fill a missing Buying Settings `buying_price_list`.

**Edge cases**

- For selling lists fill a missing Selling Settings `selling_price_list`.
- Only for buying lists without selling fill a missing Buying Settings `buying_price_list`.
- Never replace an existing default.

**Evidence** [price_list.py L88–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L88-L91) `PriceList.on_update`; [price_list.py L93–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L93-L100) `PriceList.set_default_if_missing`

---

<a id="e-stk-item-169"></a>

### E-STK-ITEM-169 · Propagate list changes

`state` · trigger `on_update` · applies to Price List · confidence high

Directly update currency, integer buying and selling flags and database modification time on Item Price rows belonging to this list only. Evict its `price_list_details` cache entry.

**Conditions**

- Directly update currency, integer buying and selling flags and database modification time on Item Price rows belonging to this list only.

**Edge cases**

- The enabled flag is not copied, and customer or supplier values on existing prices are not cleared when a list stops applying to selling or buying.
- The bulk update bypasses Item Price validation.

**Evidence** [price_list.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L102-L107) `PriceList.update_item_price`; [price_list.py L124–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L124-L125) `PriceList.delete_price_list_details_key`; [price_list.py L88–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L88-L91) `PriceList.on_update`

**Tests cited** `TestPriceList.test_update_item_price_propagates_flags`, `TestPriceList.test_update_item_price_scoped_to_own_price_list`

---

<a id="e-stk-item-170"></a>

### E-STK-ITEM-170 · Clear defaults

`state` · trigger `on_trash` · applies to Price List · confidence high

Evict cached details then check Selling and Buying Settings in order. Clear matching default list fields and save affected settings while ignoring permissions.

**Conditions**

- Clear matching default list fields and save affected settings while ignoring permissions.

**Settings**

- Evict cached details then check Selling and Buying Settings in order.

**Evidence** [price_list.py L109–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L109-L122) `PriceList.on_trash`; [price_list.py L112–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L112-L119) `PriceList.on_trash._update_default_price_list`; [price_list.py L124–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L124-L125) `PriceList.delete_price_list_details_key`

---

<a id="e-stk-item-171"></a>

### E-STK-ITEM-171 · Cached price list

`integration` · trigger `called-by: get_price_list_details (transaction item details) and is_price_list_enabled (party, material request and session defaults)` · applies to Price List, transactions · confidence high

The details lookup returns a non-empty cached entry as is; otherwise it reads `currency`, `price_not_uom_dependent` and `enabled`, refuses a missing or disabled list and caches the result. The boolean check returns false for an empty name or a list whose cached `enabled` is off, and is used to skip disabled lists when choosing party defaults and to drop them from session defaults.

**Steps**

1. Use a truthy hash cache entry unchanged.
2. On miss read currency, unit independence and enabled flag.
3. Reject absent or disabled lists and cache valid results.
4. The boolean helper instead returns false for blank names or falsy cached enabled values.

**Refused when**

- Refused when the price list does not exist or is disabled.

**Edge cases**

- Use a truthy hash cache entry unchanged.
- Reject absent or disabled lists and cache valid results.
- The boolean helper instead returns false for blank names or falsy cached enabled values.

**Evidence** [price_list.py L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L128-L141) `get_price_list_details`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`; [party.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L428) `get_default_price_list`; [boot.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L110-L119) `remove_disabled_price_list_defaults`

---

<a id="e-stk-item-172"></a>

### E-STK-ITEM-172 · A default price list must apply to the side that uses it

`validation` · trigger `validate` · applies to Customer, Customer Group, Supplier, Price List · confidence high

When a Customer or Customer Group names a default price list, the Price List must be flagged for selling; when a Supplier names one, it must be flagged for buying. The check reads the `selling` or `buying` flag of the Price List from the document cache, converts it to an integer and refuses the save when the result is zero. The refusal names the price list and the side, labelled Selling when the requested side is selling and Buying for any other value.

**Conditions**

- A default price list is filled in. An empty value passes without any check.

**Refused when**

- Saving is refused when the named default price list is not flagged for the required side; the user is told the list is not applicable for Selling or Buying.

**Edge cases**

- A price list that does not exist reads no flag, which converts to zero and is refused by this check.

**Evidence** [price_list.py L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L148-L154) `validate_default_price_list_side`; [price_list.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L157-L158) `get_price_list_side_label`; [customer.py L214–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L214-L214) `Customer.validate`; [supplier.py L164–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L164-L164) `Supplier.validate`; [customer_group.py L58–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L58-L58) `CustomerGroup.validate`

**Tests cited** `TestPriceList.test_buying_list_cannot_be_customer_default`

---

<a id="e-stk-item-173"></a>

### E-STK-ITEM-173 · A price list restricted to countries cannot be used for a customer address elsewhere

`validation` · trigger `validate` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · confidence high

During validation of a selling transaction the system reads the country of the customer address (`customer_address`) and compares it with the countries listed on the selling price list (`selling_price_list`). It reads the `Price List Country` rows whose parent is that list. When the list has at least one country and the address country is not among them, the save is refused, naming the list and the country.

**Conditions**

- The document is not a return (`is_return`).
- A customer address is set on the document.
- Both the selling price list and the address country are filled in.

**Refused when**

- Saving is refused when the price list names one or more countries and the country of the customer address is not one of them.

**Edge cases**

- Returns are never checked.
- A document without a customer address, an address without a country, or a price list with no country rows passes.
- Only the selling price list is checked; this path performs no check for buying price lists.

**Evidence** [selling_controller.py L120–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L120-L127) `SellingController.validate_price_list_country`; [selling_controller.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L74-L74) `SellingController.validate`; [price_list.py L161–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L161-L173) `validate_price_list_country`

**Tests cited** `TestPriceList.test_price_list_restricted_to_other_country_is_refused`

---

<a id="e-stk-item-174"></a>

### E-STK-ITEM-174 · Saving Stock Settings publishes site defaults and then runs every settings check in a fixed order

`state` · trigger `validate` · applies to Stock Settings · confidence high

When Stock Settings is saved, the values of `item_naming_by`, `item_group`, `stock_uom`, `allow_negative_stock`, `use_serial_batch_fields`, `enable_serial_and_batch_no_for_item` and `set_serial_and_batch_bundle_naming_based_on_naming_series` are written as database-wide defaults under the same names, with a null value stored as an empty string. The save then applies the Item naming mode, and then runs in this order: barcode field visibility, the serial and batch switch check, the valuation method check, description cleanup, the pending repost check, the stock reservation checks, the price auto-insert warning, the three stock-quantity precision changes and the batchwise valuation check.

**Conditions**

- These steps run on every save, not only when a value changed; each step applies its own change condition.

**Edge cases**

- A refusal in a later step aborts the save, so earlier writes belong to the same database transaction.

**Evidence** [stock_settings.py L77–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L77-L110) `StockSettings.validate`

---

<a id="e-stk-item-175"></a>

### E-STK-ITEM-175 · Changing a boot-time stock setting clears the cached session boot data twice

`automation` · trigger `on_update` · applies to Stock Settings · confidence high

After Stock Settings is saved, if `disable_serial_no_and_batch_selector` or `pick_serial_and_batch_based_on` differs from its previous value, the cached boot information (`bootinfo`) is deleted immediately and deleted again after the database commit, so that a request served between the two cannot leave the old values cached. Changes to other settings leave the cache alone.

**Conditions**

- At least one of the two listed fields changed.

**Evidence** [stock_settings.py L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L112-L113) `StockSettings.on_update`; [stock_settings.py L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L115-L120) `StockSettings.clear_boot_cache`; [stock_settings.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L16-L16) `<module>`

**Tests cited** `TestStockSettings.test_boot_cache_cleared_when_boot_setting_changes`, `TestStockSettings.test_unchanged_save_keeps_site_cache`

---

<a id="e-stk-item-176"></a>

### E-STK-ITEM-176 · The barcode setting shows or hides the scan and barcode fields on transactions

`state` · trigger `validate` · applies to Stock Settings · confidence high

When `show_barcode_field` has changed, the system finds every standard form definition that has a field named `scan_barcode`, and for each such form also every child table whose definition has a field named `barcode`. On each of these fields it sets the `hidden` property override to 0 when barcodes are enabled and to 1 when they are disabled, without re-validating the form definition.

**Conditions**

- `show_barcode_field` differs from the previous value; with no previous version of the settings it counts as changed.

**Edge cases**

- Only the field visibility changes; no stored barcode data is modified.
- Forms are found from standard field definitions (`DocField`); the query shown does not look at custom fields.
- A child table shared by several forms is listed once per form and receives the same override each time.

**Evidence** [stock_settings.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L122-L135) `StockSettings.update_barcode_field_visibility`; [stock_settings.py L356–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L356-L364) `get_transaction_barcode_fields`; [document.py L954–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L961) `Document.has_value_changed`

**Tests cited** `TestStockSettings.test_hiding_barcode_field_keeps_item_barcodes`

---

<a id="e-stk-item-177"></a>

### E-STK-ITEM-177 · Batchwise valuation cannot be switched back on once tracking bundles exist

`validation` · trigger `validate` · applies to Stock Settings · confidence high

The setting `do_not_use_batchwise_valuation` cannot be turned from on to off once at least one submitted Serial and Batch Bundle exists. The check looks for a single bundle with `docstatus` 1; other transitions, including turning the setting on, are allowed.

**Conditions**

- A previous saved version of the settings exists.
- At least one submitted Serial and Batch Bundle exists.
- The previous value was on and the new value is off.

**Refused when**

- Saving is refused, stating that disabling the option may lead to incorrect stock valuation.

**Evidence** [stock_settings.py L137–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L137-L150) `StockSettings.validate_do_not_use_batchwise_valuation`

---

<a id="e-stk-item-178"></a>

### E-STK-ITEM-178 · Serial and batch tracking cannot be switched off while tracked data or tracked items exist

`validation` · trigger `validate` · applies to Stock Settings · confidence high

When `enable_serial_and_batch_no_for_item` is turned from on to off, the save is refused if any submitted Serial and Batch Bundle exists. It is also refused if any Item has `has_serial_no` or `has_batch_no` set, because settings hidden by this switch still affect such items. Turning the switch on is never checked.

**Conditions**

- A previous saved version exists and the value changed from on to off.

**Refused when**

- Saving is refused when submitted serial or batch records exist.
- Saving is refused when any item has serial or batch tracking enabled.

**Edge cases**

- The item checks have no filter on disabled items.

**Evidence** [stock_settings.py L152–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L152-L179) `StockSettings.validate_serial_and_batch_no_settings`

**Tests cited** `TestStockSettings.test_cannot_disable_serial_and_batch_with_tracked_items`

---

<a id="e-stk-item-179"></a>

### E-STK-ITEM-179 · The global valuation method is locked while items relying on it have ledger entries

`validation` · trigger `validate` · applies to Stock Settings · confidence high

When a previously filled `valuation_method` is changed to a different value, the system looks for one Stock Ledger Entry that is not cancelled and belongs to an Item whose own `valuation_method` is null or empty. If one exists, the change is refused because those items are valued by the global default.

**Conditions**

- A previous saved version exists with a non-empty valuation method that differs from the new value.

**Refused when**

- Saving is refused when any uncancelled ledger entry exists for an item without its own valuation method.

**Edge cases**

- Setting the method for the first time (previous value empty) is not checked.
- Cancelled ledger entries do not block the change.

**Evidence** [stock_settings.py L181–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L181-L203) `StockSettings.cant_change_valuation_method`

---

<a id="e-stk-item-180"></a>

### E-STK-ITEM-180 · Turning on description cleanup sanitises all item descriptions in the background

`automation` · trigger `validate` · applies to Stock Settings, Item · confidence high

When `clean_description_html` is on in the document being saved and the value still stored in the database is off or empty, a background job is queued to run after commit (run immediately in tests). The job reads the name and description of every Item, passes each non-empty description through the framework HTML cleaner, and writes the result directly to the Item only when it differs from the stored text.

**Conditions**

- The new value converts to a non-zero integer and the stored value converts to zero.

**Edge cases**

- Turning the option off, or saving while it was already on, queues nothing.
- Items with an empty description are skipped.

**Porting notes**

- The job writes the column directly, so Item validation and save hooks do not run.

**Evidence** [stock_settings.py L205–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L205-L212) `StockSettings.validate_clean_description_html`; [stock_settings.py L335–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L335-L340) `clean_all_descriptions`

**Tests cited** `TestStockSettings.test_clean_html`

---

<a id="e-stk-item-181"></a>

### E-STK-ITEM-181 · Stock cannot be frozen up to a date while repost jobs up to that date are pending

`validation` · trigger `validate` · applies to Stock Settings · confidence high

Whenever Stock Settings is saved with `stock_frozen_upto` filled in, the system checks for a Repost Item Valuation record with `docstatus` 1, `status` Queued or In Progress and `posting_date` on or before the freeze date. No company filter is applied. If one exists, the save is refused with an offer to open the pending entries.

**Conditions**

- `stock_frozen_upto` is set. The check runs on every save, not only when the date changes.

**Refused when**

- Saving is refused because backdated entries are still being processed; the user is asked to try again later and offered a link to the pending jobs.

**Edge cases**

- Failed or completed repost jobs do not block the freeze date.

**Evidence** [stock_settings.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L214-L216) `StockSettings.validate_pending_reposts`; [utils.py L786–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L814) `check_pending_reposting`

---

<a id="e-stk-item-182"></a>

### E-STK-ITEM-182 · Stock reservation and negative stock cannot be enabled together

`validation` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings refuses to turn on `allow_negative_stock` while `enable_stock_reservation` is on, and refuses to turn on `enable_stock_reservation` while `allow_negative_stock` is on. Each check runs only when the field concerned has changed. When both are switched on in the same save, the first check refuses it.

**Conditions**

- The code is not running in test mode (`in_test`).
- The changed field is being switched on while the other one is on.

**Refused when**

- Turning on negative stock is refused because stock reservation is enabled.
- Turning on stock reservation is refused because negative stock is allowed.

**Edge cases**

- A stored state where both are already on is not rejected by a save that changes neither field.

**Evidence** [stock_settings.py L224–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L224-L248) `StockSettings.validate_stock_reservation`

---

<a id="e-stk-item-183"></a>

### E-STK-ITEM-183 · Enabling price auto-insertion while the default price list fallback is on raises a warning

`validation` · trigger `validate` · applies to Stock Settings · confidence high

When `auto_insert_price_list_rate_if_missing` is newly switched on and Selling Settings `fallback_to_default_price_list` is on, the user is shown a warning that prices taken from the default price list may be inserted into the price list of the transaction. The save is not blocked.

**Conditions**

- `auto_insert_price_list_rate_if_missing` is on and has changed.
- Selling Settings `fallback_to_default_price_list` is on.

**Settings**

- Selling Settings `fallback_to_default_price_list` controls whether the warning appears.

**Evidence** [stock_settings.py L262–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L262-L277) `StockSettings.validate_auto_insert_price_list_rate_if_missing`

---

<a id="e-stk-item-184"></a>

### E-STK-ITEM-184 · Allowing stock-quantity editing raises the conversion factor precision to 9 decimals

`state` · trigger `validate` · applies to Stock Settings · confidence high

For each of the three switches that allow editing the quantity in stock units (sales, purchase and stock entry), when the switch is on and either has just changed or there is no previous version of the settings, the system overrides the precision of `conversion_factor` to 9 on the related child tables. Sales covers Sales Order, Sales Invoice, Delivery Note and Quotation items. Purchase covers Purchase Order, Purchase Receipt, Purchase Invoice, Request for Quotation, Supplier Quotation and Material Request items. Stock entry covers `Stock Entry Detail`.

**Conditions**

- The relevant one of `allow_to_edit_stock_uom_qty_for_sales`, `allow_to_edit_stock_uom_qty_for_purchase` or `allow_to_edit_stock_uom_qty_for_stock_entry` is on and changed.

**Edge cases**

- Switching an option off does not restore the earlier precision.
- The override is written without re-validating the form definition.

**Evidence** [stock_settings.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L279-L289) `StockSettings.change_precision_for_for_sales`; [stock_settings.py L291–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L291-L308) `StockSettings.change_precision_for_purchase`; [stock_settings.py L310–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L310-L320) `StockSettings.change_precision_for_stock_entry`; [stock_settings.py L323–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L323-L332) `StockSettings.make_property_setter_for_precision`

---

<a id="e-stk-item-185"></a>

### E-STK-ITEM-185 · Forms can read the three stock-quantity editing switches

`integration` · trigger `api:erpnext.stock.doctype.stock_settings.stock_settings.get_enable_stock_uom_editing` · applies to Stock Settings · confidence high

The callable method returns, as one mapping, the Stock Settings values `allow_to_edit_stock_uom_qty_for_sales`, `allow_to_edit_stock_uom_qty_for_purchase` and `allow_to_edit_stock_uom_qty_for_stock_entry`. The transaction form script calls it and enables or disables editing of the `stock_qty` column of the items grid according to the switch it asks for.

**Edge cases**

- The method itself performs no permission check beyond being callable by a signed-in request.

**Open questions**

- The stock entry form script also calls this method; its use of the result was not examined here.

**Evidence** [stock_settings.py L343–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L343-L353) `get_enable_stock_uom_editing`; [transaction.js L378–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L378-L389) `<module>`

---

<a id="e-stk-item-186"></a>

### E-STK-ITEM-186 · A warehouse is named after its title plus the company abbreviation

`naming` · trigger `autoname` · applies to Warehouse · confidence high

A new warehouse with a company takes the name `warehouse_name` followed by a space, a hyphen, a space and the company abbreviation (`abbr`). If `warehouse_name` already ends with that exact suffix it is used unchanged, so the suffix is never doubled. Without a company the name is `warehouse_name` as entered.

**Evidence** [warehouse.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L54-L61) `Warehouse.autoname`

**Tests cited** `TestWarehouse.test_naming`

---

<a id="e-stk-item-187"></a>

### E-STK-ITEM-187 · Opening a warehouse supplies its inventory account, contacts and whether it has stock history

`defaulting` · trigger `onload` · applies to Warehouse · confidence high

When a warehouse form is loaded and its company has perpetual inventory enabled, the system sends the form the inventory account: the warehouse account if set, otherwise the account resolved from parent warehouses, the company default or the single stock account. A failure to resolve does not raise an error and no account is sent. Address and contact data are loaded, and the flag `stock_exists` says whether any uncancelled Stock Ledger Entry exists for the warehouse.

**Conditions**

- The inventory account is sent only when the warehouse has a company with `enable_perpetual_inventory`.

**Evidence** [warehouse.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L63-L70) `Warehouse.onload`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`

**Tests cited** `TestWarehouse.test_warehouse_onload_allows_missing_inventory_account`

---

<a id="e-stk-item-188"></a>

### E-STK-ITEM-188 · An explicit warehouse account must be a stock ledger account of the same company

`validation` · trigger `validate` · applies to Warehouse · confidence high

When a warehouse has its own `account`, saving it checks the account first, before any other warehouse rule. The account is refused if both the warehouse and the account have a company and the two differ. It is also refused if the account is a group or its `account_type` is not Stock.

**Conditions**

- `account` is filled in.

**Refused when**

- Saving is refused when the account belongs to a different company.
- Saving is refused when the account is a group account or is not of type Stock.

**Edge cases**

- The check runs on every save, including unchanged accounts.

**Evidence** [warehouse.py L72–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L72-L81) `Warehouse.validate`; [warehouse.py L180–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L180-L197) `Warehouse.validate_warehouse_account`

**Tests cited** `TestWarehouse.test_warehouse_account_must_be_stock_ledger`, `TestWarehouse.test_warehouse_account_company_validation`

---

<a id="e-stk-item-189"></a>

### E-STK-ITEM-189 · A new leaf warehouse under perpetual inventory must resolve to an inventory account

`validation` · trigger `validate` · applies to Warehouse · confidence high

When a new warehouse is saved and its company has perpetual inventory enabled, the system must be able to resolve an inventory account for it. It takes the warehouse account; otherwise, if there is a parent, the account of the closest same-company ancestor that has one (searched with the left and right tree bounds of the parent, so the parent itself counts); otherwise the company `default_inventory_account`; otherwise the company stock account, but only when exactly one non-group account of type Stock exists. If nothing resolves and the warehouse is not a group, the save is refused.

**Conditions**

- The warehouse is new and has a company.
- The flag `ignore_inventory_account_validation` is not set.
- The company has `enable_perpetual_inventory` on.

**Steps**

1. Copy the warehouse data into a temporary record.
2. Without an own account and with a parent, copy the `lft` and `rgt` of the parent into that record.
3. Resolve the account in the order: own account, nearest ancestor account ordered by highest `lft`, company default, single stock account.
4. Raise an error if nothing resolved and the warehouse is a leaf.

**Refused when**

- Saving is refused, asking for an account on the warehouse or a default inventory account on the company.

**Edge cases**

- Existing warehouses are never re-checked by this rule.
- Group warehouses may be created without any resolvable account.

**Evidence** [warehouse.py L199–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L199-L216) `Warehouse.validate_inventory_account`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Tests cited** `TestWarehouse.test_new_warehouse_requires_inventory_account`, `TestWarehouse.test_new_warehouse_can_inherit_inventory_account`, `TestWarehouse.test_new_warehouse_inherits_from_parent_created_in_same_transaction`

---

<a id="e-stk-item-190"></a>

### E-STK-ITEM-190 · Switching a warehouse between group and ledger on save is restricted

`validation` · trigger `validate` · applies to Warehouse · confidence high

When an existing warehouse is saved with a changed `is_group` value, conversion to a group is refused, in this order, if any Stock Ledger Entry exists for it (cancelled entries count), if any of its stock balance records (Bin) has a non-zero actual, reserved, ordered, indented, projected or planned quantity, or if any Item Default row uses it as `default_warehouse`. Conversion to a ledger (non-group) warehouse is refused if it has child warehouses.

**Conditions**

- The warehouse is not new and `is_group` changed.

**Refused when**

- Conversion to group is refused when stock ledger history exists.
- Conversion to group is refused when a quantity exists for an item, and the first such item is named.
- Conversion to group is refused when the warehouse is the default warehouse of an item.
- Conversion to ledger is refused when child warehouses exist.

**Edge cases**

- New warehouses are not checked.

**Evidence** [warehouse.py L156–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L156-L178) `Warehouse.validate_group_conversion`; [warehouse.py L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L242-L253) `Warehouse.get_bin_with_quantity`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`

**Tests cited** `TestWarehouse.test_group_flag_cannot_be_flipped_by_save`, `TestWarehouse.test_convert_to_group_refused_with_open_orders_or_item_default`

---

<a id="e-stk-item-191"></a>

### E-STK-ITEM-191 · The company of a warehouse cannot change once it has stock records or children

`validation` · trigger `validate` · applies to Warehouse · confidence high

When an existing warehouse is saved with a different `company`, the change is refused if any Stock Ledger Entry (cancelled ones included) or any stock balance record (Bin) exists for it, even one with zero quantity. It is also refused if the warehouse has child warehouses.

**Conditions**

- The warehouse is not new and `company` changed.

**Refused when**

- The change is refused because the warehouse has stock transactions.
- The change is refused because the warehouse has child warehouses.

**Evidence** [warehouse.py L127–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L127-L143) `Warehouse.validate_company_change`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`

**Tests cited** `TestWarehouse.test_company_cannot_change_with_stock`, `TestWarehouse.test_company_cannot_change_on_group_with_children`

---

<a id="e-stk-item-192"></a>

### E-STK-ITEM-192 · The customer of a warehouse cannot be changed once it has uncancelled stock history

`validation` · trigger `validate` · applies to Warehouse · confidence high

When an existing warehouse that already had a `customer` is saved with a different value, including an empty one, the change is refused if any uncancelled Stock Ledger Entry exists for the warehouse. Assigning a customer to a warehouse that had none is allowed.

**Conditions**

- The warehouse is not new, `customer` changed and the previous customer was filled in.

**Refused when**

- The change is refused because the warehouse has stock transactions.

**Edge cases**

- Cancelled ledger entries do not block the change.

**Evidence** [warehouse.py L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L145-L154) `Warehouse.validate_customer_change`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`

**Tests cited** `TestWarehouse.test_customer_is_locked_after_stock_transactions`

---

<a id="e-stk-item-193"></a>

### E-STK-ITEM-193 · A parent warehouse must be a group of a compatible company

`validation` · trigger `validate` · applies to Warehouse · confidence high

On every save, a filled `parent_warehouse` must be a group warehouse. The parent company must be empty or equal to the company of this warehouse. A warehouse without a parent is allowed.

**Conditions**

- `parent_warehouse` is filled in.

**Refused when**

- Saving is refused, saying the parent must be a group warehouse of the company.

**Evidence** [warehouse.py L113–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L113-L125) `Warehouse.validate_parent_warehouse`

**Tests cited** `TestWarehouse.test_parent_warehouse_must_be_group_of_same_company`

---

<a id="e-stk-item-194"></a>

### E-STK-ITEM-194 · A warehouse holding stock cannot be disabled

`validation` · trigger `validate` · applies to Warehouse · confidence high

When an existing warehouse is changed to `disabled`, the save is refused if any stock balance record (Bin) for it has a non-zero `actual_qty`, and one such item is named. Negative balances block the change as well as positive ones.

**Conditions**

- The warehouse is not new and `disabled` changed to on.

**Refused when**

- Saving is refused because stock exists for the named item.

**Edge cases**

- Reserved or ordered quantities with zero actual quantity do not block disabling.
- A new warehouse can be created disabled.
- Child warehouses are not examined.

**Evidence** [warehouse.py L100–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L100-L111) `Warehouse.validate_disable_with_stock`

**Tests cited** `TestWarehouse.test_warehouse_with_stock_cannot_be_disabled`

---

<a id="e-stk-item-195"></a>

### E-STK-ITEM-195 · The default in-transit warehouse must be a transit ledger of the same company

`validation` · trigger `validate` · applies to Warehouse · confidence high

On every save, a filled `default_in_transit_warehouse` must refer to a warehouse whose `warehouse_type` is Transit, which is not a group, and whose company equals the company of this warehouse.

**Conditions**

- `default_in_transit_warehouse` is filled in.

**Refused when**

- Saving is refused, saying the value must be a Transit ledger warehouse of the company.

**Edge cases**

- Whether the transit warehouse is disabled is not checked.
- A blank company on the transit warehouse does not match a filled company.

**Evidence** [warehouse.py L83–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L83-L98) `Warehouse.validate_default_in_transit_warehouse`

**Tests cited** `TestWarehouse.test_default_in_transit_warehouse_must_be_transit_ledger`

---

<a id="e-stk-item-196"></a>

### E-STK-ITEM-196 · Warning when the inventory account of a used warehouse changes or is blank

`validation` · trigger `validate` · applies to Warehouse · confidence high

At the end of validation of an existing warehouse that has at least one Stock Ledger Entry (cancelled ones count), the user is warned that warehouse and account balances may diverge unless the warehouse has a non-empty `account` equal to the previously saved one. The save is not blocked. An account that is empty before and after therefore also triggers the warning on every save.

**Conditions**

- At least one ledger entry exists for the warehouse.
- The warehouse is not new.
- `account` is empty or differs from the saved value.

**Evidence** [warehouse.py L255–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L255-L274) `Warehouse.warn_about_multiple_warehouse_account`

---

<a id="e-stk-item-197"></a>

### E-STK-ITEM-197 · Deleting a warehouse requires no quantity, history or children, then removes bins and item defaults

`state` · trigger `on_trash` · applies to Warehouse · confidence medium

Deleting a warehouse is refused, in this order, if a stock balance record (Bin) has a non-zero actual, reserved, ordered, indented, projected or planned quantity, if any Stock Ledger Entry exists for it (cancelled ones included), or if it has child warehouses. Otherwise all its Bin rows are deleted, the tree maintenance routine is run, and every Item Default row naming it as `default_warehouse` has that field set to empty.

**Conditions**

- Runs when a warehouse is deleted.

**Refused when**

- Deletion is refused because a quantity exists for the named item.
- Deletion is refused because stock ledger entries exist.
- Deletion is refused because child warehouses exist.

**Edge cases**

- The tree routine only moves a node when it has no bounds or its parent changed; on deletion neither normally holds, so the left and right numbers of other warehouses appear not to be compacted.

**Porting notes**

- The Warehouse deletion handler replaces the generic tree handler, which would have cleared the parent before updating the tree.

**Evidence** [warehouse.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L224-L240) `Warehouse.on_trash`; [warehouse.py L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L242-L253) `Warehouse.get_bin_with_quantity`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`; [warehouse.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L221-L222) `Warehouse.update_nsm_model`; [warehouse.py L309–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L309-L310) `Warehouse.unlink_from_items`; [nestedset.py L41–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L41-L65) `update_nsm`; [nestedset.py L325–350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L325-L350) `NestedSet.on_trash`

**Tests cited** `TestWarehouse.test_unlinking_warehouse_from_item_defaults`

---

<a id="e-stk-item-198"></a>

### E-STK-ITEM-198 · The group/ledger conversion action checks write permission and history, then saves

`state` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.convert_to_group_or_ledger` · applies to Warehouse · confidence high

The POST-only method takes the warehouse name from the `docname` argument or from the request form, loads it and requires write permission on it. A group warehouse is converted to a ledger warehouse unless it has children or any Stock Ledger Entry. A ledger warehouse is converted to a group unless any Stock Ledger Entry exists. The new `is_group` value is then saved, so all normal warehouse validation also runs.

**Conditions**

- The caller has write permission on the warehouse.

**Steps**

1. Load the warehouse and check write permission.
2. Toggle according to the current `is_group` value, after the history and child checks.
3. Save the warehouse and return 1.

**Refused when**

- A caller without write permission is refused.
- Group to ledger is refused when child warehouses exist.
- Group to ledger is refused when stock transactions exist.
- Ledger to group is refused when stock transactions exist.

**Edge cases**

- Cancelled ledger entries also block both directions.
- The saved document can still be refused by validation, for example for a remaining quantity or item default when converting to group.

**Evidence** [warehouse.py L346–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L346-L356) `convert_to_group_or_ledger`; [warehouse.py L285–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L285-L289) `Warehouse.convert_to_group_or_ledger`; [warehouse.py L291–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L291-L299) `Warehouse.convert_to_ledger`; [warehouse.py L301–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L301-L307) `Warehouse.convert_to_group`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`

**Tests cited** `TestWarehouse.test_group_non_group_conversion`

---

<a id="e-stk-item-199"></a>

### E-STK-ITEM-199 · The warehouse tree lists the permitted children of a node for a company

`integration` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.get_children` · applies to Warehouse · confidence high

The method returns the warehouses whose parent (an empty parent counting as an empty string) equals the requested parent, and whose company is the requested company, empty or null. For the root request the parent is forced to an empty string. Disabled warehouses are left out unless `include_disabled` is true. It returns each name and group flag, ordered by name, using a permission-filtered list query.

**Conditions**

- A text value of `include_disabled` is parsed as JSON before use.
- The disabled filter is applied only when the table has a `disabled` column.

**Edge cases**

- `is_root` is tested for truth only, so any non-empty value means root.

**Evidence** [warehouse.py L313–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L313-L331) `get_children`

**Tests cited** `TestWarehouse.test_get_children`

---

<a id="e-stk-item-200"></a>

### E-STK-ITEM-200 · Adding a node from the warehouse tree inserts a new warehouse

`state` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.add_node` · applies to Warehouse · confidence high

The POST-only method builds the new document from the request form using the framework tree helper, which turns the text `is_root` into a boolean and copies the chosen `parent` into `parent_warehouse`. When `is_root` converts to a non-zero integer, the parent is cleared. The document is then inserted with normal permission checks and validation.

**Edge cases**

- The warehouse tree view is the caller of this method.

**Evidence** [warehouse.py L334–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L334-L343) `add_node`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`; [warehouse_tree.js L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse_tree.js#L3-L3) `<module>`

---

<a id="e-stk-item-201"></a>

### E-STK-ITEM-201 · A warehouse selection expands to all its descendants plus itself

`integration` · trigger `called-by:get_child_warehouses` · applies to Warehouse · confidence high

The helper returns every warehouse lying strictly inside the left and right tree bounds of the given warehouse, ordered by the left number and ignoring user permissions, and then appends the given warehouse itself at the end. When the bounds show no descendants (right minus left is at most 1) only the warehouse itself is returned. The result is cached for the duration of the request.

**Edge cases**

- Disabled descendants are not filtered out.

**Porting notes**

- Callers include item stock lookups, pricing rule warehouse filters and several reports.

**Evidence** [warehouse.py L359–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L359-L364) `get_child_warehouses`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

**Tests cited** `TestItem.test_reorder_group_change_is_checked`

---

<a id="e-stk-item-202"></a>

### E-STK-ITEM-202 · Warehouses of an inventory account are found by their effective account

`integration` · trigger `called-by:get_warehouses_based_on_account` · applies to Warehouse · confidence high

Given an account and optionally a company, the system builds a map from warehouse to effective inventory account and returns the names of the non-group warehouses whose effective account equals the given account. If none match, the operation is refused.

**Conditions**

- A company, when given, limits which warehouses enter the map.

**Refused when**

- The request fails with a message that no warehouse was found against the account.

**Edge cases**

- Warehouses without a resolvable account are absent from the map and therefore never returned.

**Evidence** [warehouse.py L367–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L367-L378) `get_warehouses_based_on_account`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`

**Tests cited** `TestWarehouse.test_warehouses_based_on_account_follow_effective_account`

---

<a id="e-stk-item-203"></a>

### E-STK-ITEM-203 · Stock reports filter the ledger by the selected warehouses and their descendants

`report` · trigger `called-by:apply_warehouse_filter` · applies to Warehouse · confidence high

When the report filter contains a warehouse, or a list of warehouses, the ledger query is restricted to rows whose warehouse lies within the left and right bounds (inclusive) of at least one selected warehouse. Without a warehouse filter the query is returned unchanged.

**Conditions**

- The `warehouse` filter is non-empty.

**Edge cases**

- Unknown names among known ones are ignored.
- If none of the given names exists, the code indexes an empty condition list, which would raise an error.

**Porting notes**

- Used by the stock ledger, stock balance, stock ageing, stock analytics and batch-wise balance history reports.

**Evidence** [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`

---

<a id="e-stk-item-204"></a>

### E-STK-ITEM-204 · The reorder warehouse-group picker offers enabled groups and the row warehouse

`permission` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.get_warehouses_for_reorder` · applies to Warehouse, Item · confidence high

The search method used for the warehouse group of an item reorder row requires read access to Warehouse, then returns the names of enabled warehouses that are either groups or equal to the warehouse passed in the `warehouse` filter, ordered by name, using a permission-filtered list query.

**Conditions**

- A passed `warehouse` filter must name an existing warehouse.

**Refused when**

- A caller without Warehouse permission is refused.
- The search is refused when the given warehouse does not exist.

**Edge cases**

- The typed search text and the paging arguments are ignored, so the whole matching list is returned.
- A disabled warehouse passed in the filter is not returned.

**Evidence** [warehouse.py L417–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L417-L439) `get_warehouses_for_reorder`; [item.js L611–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L611-L622) `<module>`

**Tests cited** `TestItem.test_group_warehouse_for_reorder_item`

---

<a id="e-stk-item-205"></a>

### E-STK-ITEM-205 · The public item-details lookup validates the context, the item and the warehouses

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_details` · applies to all transactions · confidence high

The public lookup first validates the pricing context, then computes the item details, parsing `for_validate` and `overwrite_warehouse` as JSON. The caller must have permission on the Item. After the details are computed, the caller must pass the warehouse user-permission check for the warehouse in the result and for the warehouse in the supplied context, each when filled.

**Conditions**

- The item permission check is skipped only when the passed document is a Supplier Quotation document object whose `ignore_permissions` flag is set.

**Steps**

1. Validate the transaction type, parties and price lists named in the context.
2. Load the Item from cache and check permission on it.
3. Compute the details.
4. Check user permissions on the result warehouse and the context warehouse.

**Refused when**

- A caller without permission on the item is refused with a permission error.
- A caller restricted away from either warehouse is refused with a permission error.

**Edge cases**

- A document passed as a text string can never qualify for the portal exemption, because it is tested before it is parsed.

**Porting notes**

- The server-side transaction paths call the internal lookup directly, so they get the item check but not the two warehouse checks of this endpoint.

**Evidence** [get_item_details.py L87–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L87-L101) `get_item_details`; [get_item_details.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L132-L142) `_get_item_details`

**Tests cited** `TestItem.test_get_item_details`

---

<a id="e-stk-item-206"></a>

### E-STK-ITEM-206 · Lookup inputs are completed with a price list and an item code

`defaulting` · trigger `called-by:_preprocess_ctx` · applies to all transactions · confidence high

Before an item lookup, price application or service end date calculation, an empty `price_list` is filled from `selling_price_list`, else from `buying_price_list`. When `item_code` is empty, it is looked up from `barcode` (the parent item of the Item Barcode row) if a barcode is given, otherwise from `serial_no` (the item of that Serial No). The transaction type is then determined.

**Conditions**

- Barcode and serial lookups run only when no item code was supplied.

**Refused when**

- The lookup is refused when the barcode matches no item; the serial number is not tried as a fallback.
- The lookup is refused when the serial number is unknown.

**Evidence** [get_item_details.py L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L75-L84) `_preprocess_ctx`; [get_item_details.py L549–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L549-L559) `get_item_code`; [get_item_details.py L1135–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1135-L1135) `calculate_service_end_date`; [get_item_details.py L2029–2029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2029-L2029) `_apply_price_list`

---

<a id="e-stk-item-207"></a>

### E-STK-ITEM-207 · An item must be usable for the transaction before details are returned

`validation` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

The lookup requires a company. The item must not be past its end of life (an `end_of_life` date on or before today) and must not be disabled. An item with variants (`has_variants`) is refused. Except on Material Request, a subcontracted context under the old flow needs an item with `is_sub_contracted_item` equal to 1, and under the current flow needs a non-stock item.

**Conditions**

- Checks run in the order company, end of life, disabled, template, subcontracting.
- Subcontracting checks apply only when `is_subcontracted` is set.

**Refused when**

- No company: the user is asked to specify one.
- The item has reached its end of life.
- The item is disabled.
- The item is a template; a variant must be selected.
- Old subcontracting flow: the item must be a sub-contracted item.
- Current subcontracting flow: the item must not be a stock item.

**Edge cases**

- An end of life value of 0000-00-00 is treated as none.
- When the cached end of life is empty, the end of life and disabled values are read again from the database.

**Evidence** [get_item_details.py L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L562-L582) `validate_item_details`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-stk-item-208"></a>

### E-STK-ITEM-208 · The lookup adds basic details, tax template, party codes and order references in a fixed order

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

When a document is supplied, the context transaction date becomes the document `transaction_date` or, failing that, `posting_date`, and for a Purchase Invoice the `bill_date` is copied. The lookup then builds the basic details, selects the item tax template and serialises the tax rate map using the selected template or else the context template, adds party item codes, adds the withholding category for Sales Invoice and Purchase Invoice, adds the valuation rate for Sales Order and Quotation, and adds blanket order details.

**Conditions**

- A document given as text is parsed first.
- The tax map is built from the document when supplied, otherwise from the context.

**Edge cases**

- A supplied document without either date overwrites the context date with an empty value.
- Blanket order data is changed only when the result is flagged `against_blanket_order`; see the blanket order selection rule [E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276) and the write-or-clear rule [E-STK-ITEM-520](/kb/rules/e-stk-item-5/#e-stk-item-520).

**Evidence** [get_item_details.py L144–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L144-L171) `_get_item_details`; [get_item_details.py L2205–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2205-L2207) `update_party_blanket_order`

**Tests cited** `TestItem.test_get_item_details`, `TestItem.test_get_asset_item_details`, `TestItem.test_item_tax_template`

---

<a id="e-stk-item-209"></a>

### E-STK-ITEM-209 · List prices are looked up without the customer on purchases and fall back to the default selling list

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

For Purchase Order, Purchase Receipt and Purchase Invoice the customer is removed from the context while prices are looked up, then restored. A row locked to a source document takes the source pricing; any other row takes the price list rate. If that rate is zero or missing, the transaction is selling and Selling Settings `fallback_to_default_price_list` is on, the lookup is repeated on a copy of the context using Selling Settings `selling_price_list` with `price_list_uom_dependant` cleared. Finally, for a customer with `is_pos` set, the POS Profile overrides are applied.

**Conditions**

- The fallback never applies to locked rows.

**Settings**

- Selling Settings `fallback_to_default_price_list` enables the second lookup, on the list named in Selling Settings `selling_price_list`.

**Edge cases**

- The fallback result overwrites the first result, including any other values the price lookup returns.
- POS overrides are applied to locked rows as well.

**Evidence** [get_item_details.py L172–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L172-L196) `_get_item_details`

---

<a id="e-stk-item-210"></a>

### E-STK-ITEM-210 · Stock balances and pricing rules are added after the price lookup

`state` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

For a stock item, stock balance figures are added to the result. Every result value is then copied into the context when the context has no value (absent or null) for that key, and a zero or missing context `price_list_rate` is replaced by the result rate. Pricing rules are applied, with the document and the validation flag, unless the row is locked to a source document.

**Conditions**

- Balance figures are added only when the item has `is_stock_item`.
- Pricing rules are skipped for rate-locked rows.

**Edge cases**

- A context value of zero or empty text is kept, except for the price list rate.
- See [E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500) to [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505) for the pricing rule sequence.

**Evidence** [get_item_details.py L198–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L198-L210) `_get_item_details`

---

<a id="e-stk-item-211"></a>

### E-STK-ITEM-211 · Lead-time dates are set and framework fields are removed from the result

`calculation` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

When the context has a transaction date and the item has a non-zero `lead_time_days`, both `schedule_date` and `lead_time_date` are set to the transaction date plus that number of days. Before returning, all standard document fields and child table fields are removed from the result.

**Conditions**

- Dates are set only when both the transaction date and the lead time are present.

**Evidence** [get_item_details.py L219–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L219-L230) `_get_item_details`; [get_item_details.py L233–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L233-L236) `remove_standard_fields`

---

<a id="e-stk-item-212"></a>

### E-STK-ITEM-212 · Mapped rows read their locked price from the saved source row the user may read

`permission` · trigger `called-by:get_rate_locked_source_row` · applies to all transactions · confidence high

For a mapped transaction row the system reads the pricing from the saved source row in the database, not from the editable target row. The row examined is the document item whose name equals `child_docname`, or the context itself when no name is given. The link fields are tried in order and the first filled one decides: the source values are returned only if the source row exists and the user may read its parent document; otherwise nothing is returned and later links are not tried.

**Conditions**

- A document is supplied and the context is not a return (`is_return`).
- The maintain-same-rate setting applies (see [E-STK-ITEM-213](/kb/rules/e-stk-item-2/#e-stk-item-213)).
- The type, taken from `parenttype` or else `doctype`, has a link mapping.

**Steps**

1. Purchase Order follows `supplier_quotation_item`.
2. Purchase Receipt follows `purchase_order_item`.
3. Purchase Invoice tries `po_detail` then `pr_detail`.
4. Sales Order follows `quotation_item`.
5. Delivery Note tries `so_detail` then `si_detail`.
6. Sales Invoice tries `so_detail` then `dn_detail`.

**Edge cases**

- A named row that is not in the document yields no locked price.
- When nothing is returned, normal price lookup and pricing rules apply to the row.
- The permission answer is cached for the request.

**Porting notes**

- Both item lookup and bulk price application use this function.

**Evidence** [get_item_details.py L244–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L244-L276) `get_rate_locked_source_row`; [get_item_details.py L239–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L239-L241) `has_source_doc_permission`; [get_item_details.py L56–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L56-L72) `<module>`; [get_item_details.py L2070–2070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2070-L2070) `apply_price_list_on_item`

---

<a id="e-stk-item-213"></a>

### E-STK-ITEM-213 · Which setting switches rate locking on, and the internal transfer exemption

`validation` · trigger `called-by:get_rate_locked_source_row` · applies to all transactions · confidence high

For Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, rate locking follows Buying Settings `maintain_same_rate`, except that an internal supplier transaction whose `represents_company` equals its `company` is exempt. For every other type it follows Selling Settings `maintain_same_sales_rate`, with the same exemption for an internal customer.

**Conditions**

- The settings value is converted to an integer; zero or empty means off.

**Settings**

- Buying Settings `maintain_same_rate` controls the buying types.
- Selling Settings `maintain_same_sales_rate` controls all other types.

**Edge cases**

- Equality of the two company fields is a plain comparison, so two empty values also count as equal.

**Evidence** [get_item_details.py L279–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L279-L290) `maintain_same_rate_enabled`; [get_item_details.py L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L42-L48) `<module>`

---

<a id="e-stk-item-214"></a>

### E-STK-ITEM-214 · A locked row copies the complete pricing block of its source row

`state` · trigger `called-by:lock_source_rate` · applies to all transactions · confidence high

A locked row receives `rate`, `discount_percentage`, `discount_amount` and `margin_rate_or_amount` from the source row as numbers (missing values become zero), and `margin_type` unchanged. Its `price_list_rate` is the source list rate, or the source rate when the list rate is zero or missing. No currency conversion or rounding is applied here.

**Edge cases**

- Pricing rules are not applied to the locked row, so the source discount or margin is preserved.

**Evidence** [get_item_details.py L293–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L293-L303) `lock_source_rate`

---

<a id="e-stk-item-215"></a>

### E-STK-ITEM-215 · Sales Orders and Quotations value a product bundle from its components

`calculation` · trigger `called-by:_get_item_details` · applies to Sales Order, Quotation · confidence high

If an enabled Product Bundle exists whose name equals the item code, the valuation rate is the sum over its component rows of the component valuation rate (for the company and the result warehouse) multiplied by the component quantity in stock units per bundle unit. That quantity is the component quantity times the conversion factor of its unit for that item, taken as 1 when no unit is given or the factor is zero. Other items use their own valuation rate (see [E-STK-ITEM-274](/kb/rules/e-stk-item-3/#e-stk-item-274)).

**Conditions**

- The context type is Sales Order or Quotation.

**Edge cases**

- No rounding is applied to the sum.
- Component valuation lookups make no permission check on the individual components.

**Formula**

rate = sum(component rate * component quantity * unit conversion factor)

**Evidence** [get_item_details.py L306–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L306-L324) `set_valuation_rate`; [get_item_details.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L167-L168) `_get_item_details`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`; [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`

---

<a id="e-stk-item-216"></a>

### E-STK-ITEM-216 · When outward serial and batch auto-selection runs in the item lookup

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

The lookup auto-selects serial or batch numbers only when Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is on, the context has no `serial_and_batch_bundle`, and either `use_serial_batch_fields` is set or the type is POS Invoice. Selection then runs only for Delivery Note, POS Invoice, or a Sales Invoice with `update_stock`, with a result warehouse and a result `stock_qty` greater than zero. The quantity is rounded to the `stock_qty` precision of the child table and the request asks for reserved stock first.

**Conditions**

- Negative or zero quantities, such as return rows, select nothing.

**Steps**

1. Round `stock_qty`.
2. Build the request with item, context warehouse, the Stock Settings picking order `pick_serial_and_batch_based_on`, document name, row name, type and quantity.
3. For a Delivery Note pass `against_sales_order`; for a Sales Invoice pass `sales_order` as the order reference.
4. Pass `so_detail` as the order row, and any `ignore_serial_nos` given.
5. Choose a batch, then serial numbers.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` enables the selection.
- Stock Settings `pick_serial_and_batch_based_on` sets the picking order.

**Edge cases**

- The warehouse used for picking is the context warehouse, while the guard tests the result warehouse.

**Evidence** [get_item_details.py L212–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L212-L217) `_get_item_details`; [get_item_details.py L327–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L327-L362) `update_stock`

---

<a id="e-stk-item-217"></a>

### E-STK-ITEM-217 · A batch chosen during lookup also supplies its batch price

`state` · trigger `called-by:update_stock` · applies to all transactions · confidence high

For a batch-tracked item with no batch in the context, a batch that covers the requested quantity is chosen; if one is found, the result `batch_no` is set and `actual_batch_qty` is set to the requested stock quantity (not the batch balance). Unless the row is rate locked, the batch price is then looked up for the `selling_price_list` of the document, or the context `price_list` when there is no document, in the result unit. A non-zero batch price overwrites both `rate` and `price_list_rate`.

**Conditions**

- `has_batch_no` is true on the result and the context has no `batch_no`.

**Edge cases**

- The batch price is written as stored in the price list; no exchange rate conversion is applied at this step.
- The batch price applies only when the Item Price unit equals the row unit (see [E-STK-ITEM-254](/kb/rules/e-stk-item-3/#e-stk-item-254)).
- When no batch covers the quantity, nothing is set.

**Evidence** [get_item_details.py L363–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L363-L380) `update_stock`; [get_item_details.py L1595–1607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1595-L1607) `_get_batch_based_item_price`

---

<a id="e-stk-item-218"></a>

### E-STK-ITEM-218 · When serial numbers are selected and how they are written to the row

`state` · trigger `called-by:update_stock` · applies to all transactions · confidence high

For a serial-tracked item without batches, serial numbers are selected only when the context has none. For an item with both batches and serials, nothing is selected when `use_serial_batch_fields` is set; otherwise selection happens when the context serial text is empty or its count differs from the result `stock_qty`. Selection is limited to the chosen batch, excludes serials already used by rows of the document, and writes at most the whole-number stock quantity of serials, one per line.

**Conditions**

- The result marks the item as serial tracked.

**Steps**

1. Take the batch from the context or the result and restrict to it for batch items.
2. Add the serials used by the document rows to the ignore list.
3. Fetch the outward serial numbers (see [E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453) and [E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454)).
4. Join the first `stock_qty` of them, truncated to an integer, with newlines.

**Edge cases**

- When fewer serials are available than requested, the shorter list is written without an error.
- When none are available, `serial_no` becomes an empty string.
- Serial text is split on commas and newlines, trimmed and blank entries dropped.

**Evidence** [get_item_details.py L383–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L383-L390) `needs_serial_nos`; [get_item_details.py L393–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L393-L403) `set_serial_nos_for_outward`; [get_item_details.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L406-L416) `has_incorrect_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L315–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L315-L325) `get_serial_nos_for_outward`; [get_item_details.py L379–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L379-L380) `update_stock`

---

<a id="e-stk-item-219"></a>

### E-STK-ITEM-219 · Only the first available batch is tested against the requested quantity

`calculation` · trigger `called-by:update_stock` · applies to all transactions · confidence high

The system asks for all available batches, then, when a document is supplied, deducts the quantities its own rows already take. It looks only at the first batch remaining in picking order and returns it if its balance is at least the requested quantity rounded at the Serial and Batch Entry `qty` precision. Otherwise it returns no batch, even if a later batch could cover the quantity.

**Conditions**

- Called for batch-tracked rows without a batch.

**Evidence** [get_item_details.py L419–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L419-L430) `get_batch_no_covering_qty`

---

<a id="e-stk-item-220"></a>

### E-STK-ITEM-220 · Quantities already taken by rows of the same document reduce batch balances

`calculation` · trigger `called-by:filter_batches` · applies to all transactions · confidence high

The rows considered are the document items plus the current packed items whose warehouse is empty or equals the picking warehouse. A row with a `batch_no` takes its recalculated stock quantity; a row without one but with a bundle takes the absolute quantity of each batch entry of that bundle. Each taken quantity is rounded, subtracted and the remainder rounded again at the Serial and Batch Entry `qty` precision; a batch left at zero or below is removed.

**Edge cases**

- Rows are not filtered by item code, but only batches present in the balance list are affected.
- Stock quantities of batch rows are recalculated with the item being looked up (see [E-STK-ITEM-222](/kb/rules/e-stk-item-2/#e-stk-item-222)).

**Formula**

balance = round(balance - round(taken))

**Evidence** [get_item_details.py L433–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L433-L439) `filter_batches`; [get_item_details.py L442–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L442-L465) `get_batch_qty_taken_by_rows`

---

<a id="e-stk-item-221"></a>

### E-STK-ITEM-221 · Packed item quantities are recomputed as the save would set them

`calculation` · trigger `called-by:get_current_packed_items` · applies to all transactions · confidence high

When a document has packed items, only the packed rows that rebuilding the packing list would keep are returned, each with its quantity set to the component stock quantity per bundle unit times the stock quantity of its bundle row, rounded at the Packed Item `qty` precision. Packed rows of removed bundle rows are left out. The bundle row stock quantity is recalculated, and rounded to its `stock_qty` precision when Stock Settings `allow_to_edit_stock_uom_qty_for_sales` is on.

**Conditions**

- The document has packed items; otherwise the result is empty.

**Steps**

1. Consider each item row whose item code is the parent of some packed row.
2. For each bundle component take the first matching old packed row.
3. Compute quantity per unit as component quantity times unit conversion factor.
4. Use the ratio stored on a Sales Order packed row instead when the newly computed ordered quantity differs from the ordered packed quantity.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_sales` adds rounding of the bundle row stock quantity.

**Formula**

qty = round(qty_per_unit * bundle_row_stock_qty, Packed Item qty precision)

**Evidence** [get_item_details.py L468–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L468-L485) `get_current_packed_items`; [get_item_details.py L488–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L488-L494) `get_bundle_row_stock_qty`; [packed_item.py L156–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L156-L181) `get_kept_packed_items`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`; [packed_item.py L416–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L416-L426) `get_ordered_qty_per_unit`

---

<a id="e-stk-item-222"></a>

### E-STK-ITEM-222 · A row stock quantity is recalculated from quantity and unit

`calculation` · trigger `called-by:get_row_stock_qty` · applies to all transactions · confidence high

The unit is the row `uom`, else the item `sales_uom`, else its `stock_uom`. In the stock unit the stock quantity is the row quantity. Otherwise it is the quantity times the row `conversion_factor`, or, when that is zero or missing, the factor of that unit for the item. Missing quantities count as zero and no rounding is applied.

**Edge cases**

- The item lookup of the factor is cached for the request; its fallback when no factor exists is stated in [E-STK-ITEM-265](/kb/rules/e-stk-item-3/#e-stk-item-265).

**Formula**

stock_qty = qty * conversion_factor

**Evidence** [get_item_details.py L497–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L497-L506) `get_row_stock_qty`; [get_item_details.py L509–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L509-L511) `get_uom_conversion_factor`

---

<a id="e-stk-item-223"></a>

### E-STK-ITEM-223 · Serial numbers already used on the document are excluded from new selection

`integration` · trigger `called-by:get_used_serial_nos` · applies to all transactions · confidence high

The used set is the union of the serial numbers parsed from the `serial_no` text of the rows of a named child table, or, when no table is named, of all items and current packed items. The filtering helper returns the offered serials that are not in this set, keeping their order. Subcontracting passes the `supplied_items` table to the same collector.

**Edge cases**

- Rows without serial text contribute nothing.

**Evidence** [get_item_details.py L514–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L514-L516) `get_filtered_serial_nos`; [get_item_details.py L519–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L519-L529) `get_used_serial_nos`; [subcontracting_controller.py L1306–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1306-L1306) `SubcontractingController.set_batch_for_supplied_items`

---

<a id="e-stk-item-224"></a>

### E-STK-ITEM-224 · Which warehouse balances the item lookup returns

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

For a Material Request of type Material Transfer, balances come from the source warehouse (`from_warehouse`) only, and only if the user is permitted to see it; otherwise the three figures are zero. For other rows with a result warehouse, the figures sum that warehouse and all its descendants, and a company-wide actual total is added when the context has no child table type or that table has a `company_total_stock` field. Without a warehouse no figures are added.

**Conditions**

- The item is a stock item.

**Edge cases**

- The source warehouse of a transfer request is not expanded to child warehouses.
- See [E-STK-ITEM-267](/kb/rules/e-stk-item-3/#e-stk-item-267) for how the figures are summed.
- For a Material Request without a type in the context, the type is read from the saved request before this step.

**Evidence** [get_item_details.py L198–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L198-L199) `_get_item_details`; [get_item_details.py L532–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L532-L542) `update_bin_details`; [get_item_details.py L545–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L545-L546) `needs_company_total_stock`; [get_item_details.py L643–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L643-L646) `get_basic_details`

---

<a id="e-stk-item-225"></a>

### E-STK-ITEM-225 · Loading item, masters and template tables for row defaults

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Row defaulting uses the item passed in, or reads the cached Item of the row's item code. When that item is a variant with no tax rows of its own and its template has at least one Item Tax row, the template's tax rows are appended to the in-memory item, and the template's reorder rows (warehouse, reorder level, reorder quantity, request type) are copied only if the variant has none. Company-specific default rows are then read for the item, its item group and its brand, and the warehouse is resolved ([E-STK-ITEM-235](/kb/rules/e-stk-item-2/#e-stk-item-235)). For a Material Request whose context lacks the request type, the type is read from the saved document with that name.

**Conditions**

- no item object was passed
- the item is a variant, has no tax rows and the template has Item Tax rows
- the doctype is Material Request and material_request_type is empty

**Steps**

1. load the Item
2. borrow the template's taxes (and reorder rows when empty)
3. read item, group and brand defaults for the company
4. resolve the warehouse
5. fill material_request_type from the saved Material Request

**Edge cases**

- A variant with any tax row of its own inherits none of the template rows.
- Template reorder rows are only borrowed together with tax rows; a template without tax rows causes no copy at all.

**Porting notes**

- The borrowed rows are appended to the cached item object in memory and are not saved; a port should build a merged view instead of mutating a shared cached record.

**Evidence** [get_item_details.py L623–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L623-L646) `get_basic_details`; [item.py L509–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L509-L527) `Item.update_template_tables`

---

<a id="e-stk-item-226"></a>

### E-STK-ITEM-226 · Expense account for fixed asset rows

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For a fixed asset item the expense account is chosen before the ordinary expense chain. If the item's asset category has capital-work-in-progress accounting enabled, the account is the capital_work_in_progress_account of the category for the company, falling back to the same field on Company; if neither has one the request is refused. Otherwise, only on Purchase Invoice, Purchase Receipt, Purchase Order and Material Request, the account is the fixed_asset_account of the item's category for the company. When this yields nothing the ordinary expense selection ([E-STK-ITEM-245](/kb/rules/e-stk-item-3/#e-stk-item-245)) applies.

**Conditions**

- the item is a fixed asset
- for the construction account: enable_cwip_accounting of the category is non-zero
- for the fixed asset account: the doctype is one of the four purchase-side documents

**Steps**

1. read enable_cwip_accounting of the category as an integer
2. look up the category account row for the company
3. for the construction account only, fall back to Company
4. otherwise fall through to the normal expense account

**Settings**

- Asset Category enable_cwip_accounting
- Company capital_work_in_progress_account

**Refused when**

- Construction account missing and no asset category given: the user is told to set it on the company.
- Construction account missing on both the category and the company: the user is told to set it in the asset category or the company.

**Edge cases**

- The fixed_asset_account lookup has no Company fallback and does not fail when empty.
- With capital-work-in-progress accounting enabled the construction account is used on sales documents too.

**Evidence** [get_item_details.py L648–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L648-L669) `get_basic_details`; [get_item_details.py L700–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L700-L701) `get_basic_details`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`; [asset.py L1486–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1486-L1509) `get_asset_account`; [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `get_asset_category_account`

**Tests cited** `TestItem.test_get_asset_item_details`

---

<a id="e-stk-item-227"></a>

### E-STK-ITEM-227 · Default transaction unit and batch ownership check

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

A unit already on the row is kept. Otherwise Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice take the item's sales unit; Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation and a Material Request of type Purchase take the item's purchase unit; every other document takes the stock unit, which is also the fallback when the sales or purchase unit is blank. The item's stock unit is always written into the context. A batch on the row that belongs to a different item is silently cleared.

**Conditions**

- uom is empty
- batch_no is set and the Batch record's item differs from this item

**Steps**

1. pick the unit by document group
2. write stock_uom to the context
3. blank a foreign batch_no

**Edge cases**

- A Material Request of any type other than Purchase uses the stock unit.
- Documents such as Stock Entry or Request for Quotation are in neither list and use the stock unit.
- Clearing the batch raises no message.

**Evidence** [get_item_details.py L671–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L671-L688) `get_basic_details`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

---

<a id="e-stk-item-228"></a>

### E-STK-ITEM-228 · Initial values of a new item row

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

The row result is built with item code and name, description and image as trimmed text, the resolved warehouse, the accounts and cost center, serial and batch flags, batch, unit and stock unit, fixed asset flag, transaction date, blanket-order flag, default bill of materials and the commission flag. Quantity and stock quantity start at the requested quantity converted to a number, or 1.0 when that is zero or missing. Price list rate, rate, amount, their base-currency counterparts, net rate, net amount and discount percentage start at zero; discount amount carries the context value. Minimum order quantity is returned only on Material Request (otherwise an empty text), the update-stock flag only on Sales Invoice and Purchase Invoice, delivered-by-supplier only on Sales Order and Sales Invoice, and the item's stored last purchase rate only on Purchase Order; otherwise these three are zero. Weight per unit and weight unit prefer the context and fall back to the item. Item name, item group, brand and stock unit are copied from the item again at the end.

**Steps**

1. build the result with zeroed money fields
2. apply the document-type switches
3. re-copy item_name, item_group, brand and stock_uom from the item

**Edge cases**

- A requested quantity of zero becomes 1.0; negative quantities are kept.

**Formula**

qty = stock_qty = number(context qty) or 1.0 (stock_qty is recomputed with the conversion factor afterwards)

**Evidence** [get_item_details.py L690–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L690-L740) `get_basic_details`; [get_item_details.py L797–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L797-L798) `get_basic_details`

**Tests cited** `TestItem.test_get_item_details`

---

<a id="e-stk-item-229"></a>

### E-STK-ITEM-229 · Service account, default supplier and deferral details on a row

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For a non-stock item that still has no expense account, the company's service_expense_account is used. The default supplier is added to the row only when one is found, taking the item default first, then item group, then brand. When the item has deferred revenue or deferred expense enabled, the service dates, deferral flag and deferral account ([E-STK-ITEM-242](/kb/rules/e-stk-item-3/#e-stk-item-242)) are merged into the row.

**Conditions**

- the item is not a stock item and expense_account is empty
- a default_supplier exists on item, group or brand defaults
- enable_deferred_revenue or enable_deferred_expense is set on the item

**Settings**

- Company service_expense_account

**Edge cases**

- On Sales Invoice and Delivery Note the company cost of goods default is found first, so the service account is normally not reached there.

**Evidence** [get_item_details.py L742–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L742-L750) `get_basic_details`; [get_item_details.py L1288–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1288-L1289) `get_default_supplier`

---

<a id="e-stk-item-230"></a>

### E-STK-ITEM-230 · Row conversion factor and stock quantity

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

When the row unit is the stock unit the conversion factor is 1.0. Otherwise a non-empty factor already in the context is kept, and failing that the item conversion lookup ([E-STK-ITEM-265](/kb/rules/e-stk-item-3/#e-stk-item-265)) is run in strict mode, which refuses a stock item whose unit has no factor. The factor and the resulting stock quantity are written back to the context; stock quantity is quantity times factor rounded to the stock_qty precision of the child doctype named after the parent doctype plus Item.

**Conditions**

- uom equals stock_uom gives factor 1.0
- otherwise a truthy context conversion_factor wins over the lookup

**Refused when**

- Stock item with no conversion factor for the unit: the request is refused naming the unit and item (raised by the conversion lookup).

**Edge cases**

- A non-stock item with no factor gets 1.0.
- A client-supplied factor is trusted even if it differs from the item's table.

**Formula**

stock_qty = round(qty x conversion_factor, precision of &lt;doctype&gt; Item stock_qty)

**Evidence** [get_item_details.py L753–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L753-L764) `get_basic_details`

---

<a id="e-stk-item-231"></a>

### E-STK-ITEM-231 · Last purchase rate on purchase-side rows

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Unless Buying Settings disable_last_purchase_rate is on, rows of Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice get last_purchase_rate recomputed. The latest purchase history of the item (excluding the current document) gives a base net rate per stock unit, which is multiplied by the row conversion factor and divided by the exchange rate. With no history the Item's stored last_purchase_rate is used the same way; if that is zero too the result is empty. The factor and exchange rate each count as 1.0 when zero or missing.

**Conditions**

- the doctype is in the purchase document list
- disable_last_purchase_rate is off

**Steps**

1. read latest purchase details
2. else read Item last_purchase_rate
3. convert to the row unit and transaction currency

**Settings**

- Buying Settings disable_last_purchase_rate

**Edge cases**

- No history and no stored rate overwrites the initial value with an empty value.
- No rounding is applied.

**Porting notes**

- The helper is cached for the request by its arguments.

**Formula**

last_purchase_rate = base net rate per stock unit x (conversion_factor or 1) / (conversion_rate or 1)

**Evidence** [get_item_details.py L767–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L767-L774) `get_basic_details`; [get_item_details.py L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L42-L48) `<module>`; [purchase_order.py L844–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L844-L859) `item_last_purchase_rate`

---

<a id="e-stk-item-232"></a>

### E-STK-ITEM-232 · Company fallbacks for missing accounts, cost center and warehouse

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

After item, group and brand defaults, any still-empty value is taken from Company: the income account from default_income_account, the expense account from default_expense_account, and the cost center from the company cost_center. For a stock item under perpetual inventory on a Purchase Receipt, or a Purchase Invoice that updates stock, the expense fallback is stock_received_but_not_billed instead. An empty warehouse is normalised to no value.

**Conditions**

- the value is still empty
- for the alternate expense field: stock item, perpetual inventory enabled, and Purchase Receipt or Purchase Invoice with update_stock

**Settings**

- Company default_income_account
- Company default_expense_account
- Company stock_received_but_not_billed
- Company cost_center
- Company perpetual inventory switch

**Edge cases**

- If an earlier step already chose an expense account, the stock-received account does not replace it.

**Evidence** [get_item_details.py L776–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L776-L795) `get_basic_details`

---

<a id="e-stk-item-233"></a>

### E-STK-ITEM-233 · Manufacturer and part number on a row

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

When the row names a manufacturer, the Item Manufacturer record matching the context item code and manufacturer supplies the part number. If that record has no part number or does not exist, both the manufacturer and the part number are cleared. When no manufacturer was given, the item's default manufacturer and default part number are copied.

**Conditions**

- manufacturer is set in the context, or not

**Edge cases**

- A manufacturer link with a blank part number is treated the same as no link: the manufacturer is removed from the row.

**Evidence** [get_item_details.py L800–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L800-L818) `get_basic_details`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`

**Tests cited** `TestItemManufacturer.test_purchase_order_part_no_follows_manufacturer`

---

<a id="e-stk-item-234"></a>

### E-STK-ITEM-234 · Single barcode and row weight

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions, Stock Entry · confidence high

If the child doctype (parent doctype plus Item) has a barcode field, all Item Barcode rows of the item are read without permission filtering and the row barcode is set only when there is exactly one. Stock Entry item details apply the same exactly-one rule. When weight per unit is non-zero, total weight is weight per unit times stock quantity, with no rounding.

**Conditions**

- the child doctype has a barcode field
- exactly one barcode exists
- weight_per_unit is truthy

**Edge cases**

- Two or more barcodes leave the row barcode empty; no choice is made between them.

**Formula**

total_weight = weight_per_unit x stock_qty

**Evidence** [get_item_details.py L820–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L820-L828) `get_basic_details`; [get_item_details.py L881–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L881-L886) `update_barcode_value`; [get_item_details.py L889–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L889-L912) `get_barcode_data`; [stock_entry.py L4220–4222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4220-L4222) `StockEntry.get_item_details`

---

<a id="e-stk-item-235"></a>

### E-STK-ITEM-235 · Item row warehouse priority

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Item, group and brand company defaults are loaded if not supplied. When overwrite is requested or the row has no warehouse, the choice is: the document-level set_warehouse; else the first of the item, item group and brand default warehouses the user may access; else the row's existing warehouse. Without overwrite an existing row warehouse is kept. If nothing results and a company is known, the company's default_warehouse is used if accessible. A set_warehouse or an existing row warehouse is not permission-filtered here.

**Conditions**

- overwrite_warehouse is true or the context has no warehouse
- for the company fallback: no warehouse so far and company set

**Steps**

1. set_warehouse
2. accessible item, group, brand default
3. existing row warehouse
4. accessible company default

**Settings**

- Company default_warehouse

**Edge cases**

- Also used when Update Items adds a child row (dialog warehouse first), by barcode scanning, and by asset capitalization, the first two and the last with overwrite on.
- The public item-details call separately refuses a resulting or supplied warehouse outside the user's warehouse permissions.

**Evidence** [get_item_details.py L835–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L835-L862) `get_item_warehouse_`; [get_item_details.py L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L101) `get_item_details`; [accounts_controller.py L4645–4645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4645-L4645) `get_new_child_item_warehouse`; [utils.py L911–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L911-L914) `_update_item_info`; [asset_capitalization.py L800–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L800-L800) `_get_consumed_stock_item_details`

---

<a id="e-stk-item-236"></a>

### E-STK-ITEM-236 · Bulk re-selection of item tax templates

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_tax_info` · applies to all transactions · confidence high

The bulk tax call takes the document, tax category, item code and row key pairs, and per-row base net rates and current templates. A pair is skipped when it is empty, its row key was already processed, or the row has no current template; so this call never assigns a template to a row that has none. For the rest, the template is selected again from the document company, the tax category, the row's base net rate and its current template, and the row's tax-rate map is built from the document taxes and that selection. After all rows, select permission is required on every distinct selected template, otherwise the whole call fails. No permission on the item or document is checked. The client calls it when the tax category changes (not for a return against another document) and applies a returned row only when a template was selected.

**Conditions**

- pair non-empty, row key not yet done and a current template supplied
- item code is text

**Steps**

1. parse the arguments, treating missing maps as empty
2. select the template per row ([E-STK-ITEM-237](/kb/rules/e-stk-item-2/#e-stk-item-237))
3. build item_tax_rate ([E-STK-ITEM-241](/kb/rules/e-stk-item-3/#e-stk-item-241))
4. check select permission on the selected templates

**Refused when**

- Item code that is not text: refused as an invalid item code.
- No select permission on a selected template: permission refusal.

**Edge cases**

- No bill, posting or transaction date is passed, so template validity is judged as of today even for a back-dated document.
- A row for which nothing qualifies gets no template in the response and the client leaves it unchanged.

**Evidence** [get_item_details.py L916–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L916-L958) `get_item_tax_info`; [get_item_details.py L1050–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1051) `get_applicable_item_taxes`; [transaction.js L2781–2835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2781-L2835) `TransactionController.tax_category`

---

<a id="e-stk-item-237"></a>

### E-STK-ITEM-237 · Item tax template from item, then item group chain

`defaulting` · trigger `api:erpnext.stock.get_item_details.get_item_tax_template` · applies to all transactions · confidence high

The template is looked for first among the item's own tax rows and, if none qualifies, among the rows of its item group and then each parent group up to the root; the first level that yields a template wins. When no item object is passed, a textual item code is required. If a result collector already holds values, a child doctype is given and a template was found, the fields fetched from the template are merged into it. Nothing is returned when no level qualifies. The same item-then-group search fills the template and rate map of rows added or changed through Update Items on an order, using the order date as posting date.

**Conditions**

- without an item object: item_code present and text
- fetched values are merged only when the collector is non-empty, child_doctype is set and a template was found

**Steps**

1. try item taxes ([E-STK-ITEM-238](/kb/rules/e-stk-item-2/#e-stk-item-238))
2. walk the item group ancestors
3. return the template

**Refused when**

- Missing or non-text item code without an item object: the user is told the item is required to get the tax template.

**Edge cases**

- Item rows that exist but are all ineligible still fall through to the item group rows.

**Evidence** [get_item_details.py L963–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L963-L997) `get_item_tax_template`; [get_item_details.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1000-L1008) `_get_item_tax_template_from_item_group`; [accounts_controller.py L4532–4553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4532-L4553) `set_child_tax_template_and_map`

**Tests cited** `TestItem.test_item_tax_template`, `TestItem.test_item_follows_item_group_tax_changes`

---

<a id="e-stk-item-238"></a>

### E-STK-ITEM-238 · Choice of template among eligible rows by tax category

`defaulting` · trigger `called-by:_get_item_tax_template` · applies to all transactions · confidence high

Among the rows that pass eligibility ([E-STK-ITEM-239](/kb/rules/e-stk-item-2/#e-stk-item-239)) and priority ([E-STK-ITEM-240](/kb/rules/e-stk-item-2/#e-stk-item-240)), those whose tax category equals the document's (blank equals blank) form the category list. In validation mode that list is returned. Otherwise the current template is kept if it is in the category list, or, only when the category list is empty, if it is any eligible template of any category. Failing that the first category template is chosen. The choice is written to the collector; with no choice nothing is written and no value is returned. Document validation uses validation mode over item and group rows together, and replaces a row template that is not in a non-empty list.

**Conditions**

- categories compared as text
- a current template is preserved only under the rule above

**Steps**

1. filter and prioritise rows
2. collect category matches
3. keep the current template or take the first match

**Edge cases**

- With no row for the document's category, a current template from another category survives but an empty row gets none.
- When category matches exist, a current template outside them is replaced.

**Evidence** [get_item_details.py L1012–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1012-L1047) `_get_item_tax_template`; [taxes_and_totals.py L132–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L132-L147) `calculate_taxes_and_totals.validate_item_tax_template`

---

<a id="e-stk-item-239"></a>

### E-STK-ITEM-239 · Which item tax rows are eligible

`validation` · trigger `called-by:_get_item_tax_template` · applies to all transactions · confidence high

The reference date is the bill date, else the posting date, else the transaction date, else today. A row is eligible when its template is not disabled, the template company equals the document company, its valid_from is not after the reference date (a blank one counts as the earliest date) and its net rate range fits. A zero or blank maximum net rate means no range at all; otherwise the base net rate (blank counts as zero) must lie between minimum and maximum inclusive.

**Conditions**

- template enabled and of the same company
- valid_from &lt;= reference date
- maximum_net_rate zero, or minimum &lt;= base_net_rate &lt;= maximum

**Edge cases**

- A minimum net rate with no maximum is ignored.
- There is no end-of-validity date; a later row supersedes through priority.

**Evidence** [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`; [get_item_details.py L1089–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1089-L1103) `is_within_valid_range`

---

<a id="e-stk-item-240"></a>

### E-STK-ITEM-240 · Latest-effective tax rows per source and category

`calculation` · trigger `called-by:_get_item_tax_template` · applies to all transactions · confidence high

Eligible rows are sorted descending by effective start date and then by having a positive maximum net rate, so a rate-banded row outranks an open one of the same date. For each combination of parent type, parent record and tax category only the rows with the best priority are kept; ties are all kept, in their original order.

**Conditions**

- grouping key: parenttype, parent, tax category as text

**Edge cases**

- An older row is dropped even if the newer one has a different rate band, once the newer one is eligible.

**Formula**

priority = (valid_from or earliest date, maximum_net_rate &gt; 0)

**Evidence** [get_item_details.py L1068–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1077) `get_latest_item_taxes`; [get_item_details.py L1080–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1080-L1081) `get_item_tax_priority`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`

---
