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

### E-STK-ITEM-124 · Index availability

`validation` · trigger `called-by:has_trigram_tokenizer` · applies to Item · confidence high

Enable search only for SQLite at least major version 3, minor 34, patch zero and Global Defaults `enable_item_search_index` set. Explicit version validation rejects older installations and reports required and current versions.

**Conditions**

- Enable search only for SQLite at least major version 3, minor 34, patch zero and Global Defaults `enable_item_search_index` set.
- Explicit version validation rejects older installations and reports required and current versions.

**Settings**

- Enable search only for SQLite at least major version 3, minor 34, patch zero and Global Defaults `enable_item_search_index` set.

**Refused when**

- Explicit version validation rejects older installations and reports required and current versions.

**Edge cases**

- Enable search only for SQLite at least major version 3, minor 34, patch zero and Global Defaults `enable_item_search_index` set.

**Evidence** [item_search.py L22–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L22-L23) `has_trigram_tokenizer`; [item_search.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L40-L46) `validate_sqlite_version`; [item_search.py L156–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L156-L161) `ItemSearch.is_search_enabled`; [item_search.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L14-L14) `<module>`

**Tests cited** `TestItemSearchSetting.test_the_global_defaults_checkbox_drives_the_index`, `TestItemSearchSetting.test_old_sqlite_keeps_the_index_off`, `TestItemSearchSetting.test_old_sqlite_blocks_enabling_the_index`

---

<a id="e-stk-item-125"></a>

### E-STK-ITEM-125 · Unicode folding

`calculation` · trigger `called-by:fold_text` · applies to Item · confidence high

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

### E-STK-ITEM-126 · Search schema

`data-model` · trigger `called-by:get_searched_fieldnames` · applies to Item · confidence high

Start with cached item search fields then append absent code, group and name fields and keep only metadata fields. Include document name, mapping code to title and item name to content. Index enabled nontemplates using trigram text columns for title, content, barcodes and remaining searched fields. Disable vocabulary and return empty search filters.

**Conditions**

- Start with cached item search fields then append absent code, group and name fields and keep only metadata fields.
- Index enabled nontemplates using trigram text columns for title, content, barcodes and remaining searched fields.

**Steps**

1. Start with cached item search fields then append absent code, group and name fields and keep only metadata fields.
2. Include document name, mapping code to title and item name to content.
3. Index enabled nontemplates using trigram text columns for title, content, barcodes and remaining searched fields.
4. Disable vocabulary and return empty search filters.

**Evidence** [item_search.py L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L49-L55) `get_searched_fieldnames`; [item_search.py L68–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L68-L89) `ItemSearch.__init__`; [item_search.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L92-L93) `ItemSearch._extra_text_fields`; [item_search.py L65–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L65-L66) `<module>`; [item_search.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L13-L13) `<module>`; [item_search.py L163–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L163-L164) `ItemSearch.get_search_filters`; [hooks.py L427–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L427-L427) `<module>`

**Tests cited** `TestItemSearchIndex.test_vocabulary_is_not_built`

---

<a id="e-stk-item-127"></a>

### E-STK-ITEM-127 · Index drift

`validation` · trigger `called-by:ItemSearch.index_exists` · applies to Item · confidence high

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

`integration` · trigger `called-by:ItemSearch.get_documents_paginated` · applies to Item · confidence high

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

`calculation` · trigger `called-by:build_match_query` · applies to Item · confidence high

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

### E-STK-ITEM-130 · Candidate fallback

`integration` · trigger `called-by:ItemSearch.get_candidate_item_codes` · applies to Item · confidence high

Return no restriction for disabled or absent indexes, fields outside indexed names or unusable terms. Read matching names without ordering up to 25000 and close the connection. Log failures and fall back to scanning on exceptions or reaching the limit. Preserve an empty answer as no matches and require database rechecking for candidates.

**Conditions**

- Return no restriction for disabled or absent indexes, fields outside indexed names or unusable terms.
- Read matching names without ordering up to 25000 and close the connection.
- Preserve an empty answer as no matches and require database rechecking for candidates.

**Steps**

1. Return no restriction for disabled or absent indexes, fields outside indexed names or unusable terms.
2. Read matching names without ordering up to 25000 and close the connection.
3. Log failures and fall back to scanning on exceptions or reaching the limit.
4. Preserve an empty answer as no matches and require database rechecking for candidates.

**Edge cases**

- Return no restriction for disabled or absent indexes, fields outside indexed names or unusable terms.
- Preserve an empty answer as no matches and require database rechecking for candidates.

**Evidence** [item_search.py L166–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L166-L188) `ItemSearch.get_candidate_item_codes`; [item_search.py L190–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L190-L204) `ItemSearch.run_match`; [item_search.py L285–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L285-L290) `get_item_search_candidates`; [item_search.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L11-L11) `<module>`

**Tests cited** `TestItemSearchIndex.test_a_broken_index_falls_back_to_the_scan`, `TestItemSearchIndex.test_a_search_field_outside_the_index_is_refused`, `TestItemSearchIndex.test_candidates_are_a_superset_of_the_scan`, `TestItemSearchIndex.test_no_candidates_returns_no_rows`

---

<a id="e-stk-item-131"></a>

### E-STK-ITEM-131 · Search maintenance

`automation` · trigger `on_update` · applies to Item · confidence high

On every item save including barcode-only changes and after renaming, skip disabled or missing indexes. Index the current name before removing any old name. Log write failure and attempt to drop the index, logging drop failure too without blocking the save.

**Conditions**

- On every item save including barcode-only changes and after renaming, skip disabled or missing indexes.
- Index the current name before removing any old name.
- Log write failure and attempt to drop the index, logging drop failure too without blocking the save.

**Steps**

1. On every item save including barcode-only changes and after renaming, skip disabled or missing indexes.
2. Index the current name before removing any old name.
3. Log write failure and attempt to drop the index, logging drop failure too without blocking the save.

**Edge cases**

- On every item save including barcode-only changes and after renaming, skip disabled or missing indexes.

**Porting notes**

- Hosts using separate files may have inconsistent results.

**Evidence** [item_search.py L244–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L244-L250) `reindex_item`; [item_search.py L253–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L253-L256) `reindex_renamed_item`; [item_search.py L259–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L259-L282) `queue_item`; [hooks.py L440–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L440-L443) `<module>`

**Tests cited** `TestItemSearchIndex.test_item_search_is_registered_for_the_lifecycle`, `TestItemSearchIndex.test_a_barcode_added_after_the_build_is_searchable`, `TestItemSearchIndex.test_a_new_item_is_searchable_immediately`, `TestItemSearchIndex.test_a_renamed_item_is_searchable_under_the_new_name`, `TestItemSearchIndex.test_an_index_write_failure_saves_the_item_and_drops_the_index`

---

<a id="e-stk-item-132"></a>

### E-STK-ITEM-132 · Alternative compatibility

`validation` · trigger `validate` · applies to Item Alternative · confidence high

Skip controller checks when either item is absent. Reject a source that disallows alternatives. Reject self substitution. Reject different stock classification, naming both items. Warn separately about differing manufacturing inclusion, serial, batch and alternative flags.

**Conditions**

- Skip controller checks when either item is absent.
- Reject a source that disallows alternatives.
- Reject self substitution.
- Reject different stock classification, naming both items.

**Steps**

1. Skip controller checks when either item is absent.
2. Reject a source that disallows alternatives.
3. Reject self substitution.
4. Reject different stock classification, naming both items.
5. Warn separately about differing manufacturing inclusion, serial, batch and alternative flags.

**Refused when**

- Reject a source that disallows alternatives.
- Reject self substitution.
- Reject different stock classification, naming both items.

**Edge cases**

- Skip controller checks when either item is absent.

**Evidence** [item_alternative.py L28–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L28-L34) `ItemAlternative.validate`; [item_alternative.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L36-L38) `ItemAlternative.has_alternative_item`; [item_alternative.py L40–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L40-L68) `ItemAlternative.validate_alternative_item`

**Tests cited** `TestItemAlternative.test_item_and_alternative_item_are_mandatory`

---

<a id="e-stk-item-133"></a>

### E-STK-ITEM-133 · Direction approval

`validation` · trigger `validate` · applies to Item Alternative · confidence high

Recheck that the source permits alternatives and reject otherwise. For two-way substitution require the alternative's approval too. Reject another record with the same ordered pair, excluding the current name.

**Conditions**

- Recheck that the source permits alternatives and reject otherwise.
- For two-way substitution require the alternative's approval too.
- Reject another record with the same ordered pair, excluding the current name.

**Steps**

1. Recheck that the source permits alternatives and reject otherwise.
2. For two-way substitution require the alternative's approval too.
3. Reject another record with the same ordered pair, excluding the current name.

**Refused when**

- Recheck that the source permits alternatives and reject otherwise.
- For two-way substitution require the alternative's approval too.
- Reject another record with the same ordered pair, excluding the current name.

**Edge cases**

- Recheck that the source permits alternatives and reject otherwise.

**Evidence** [item_alternative.py L70–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L70-L75) `ItemAlternative.validate_alternative_item`; [item_alternative.py L77–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L77-L86) `ItemAlternative.validate_duplicate`

---

<a id="e-stk-item-134"></a>

### E-STK-ITEM-134 · Pair expansion

`integration` · trigger `called-by:get_alternative_item_pairs` · applies to Item Alternative · confidence high

For a nonempty code set select rows whose source belongs or whose alternative belongs and direction is bilateral. Include each forward pair and both directions for bilateral rows in a distinct set. Empty input gives an empty set.

**Conditions**

- For a nonempty code set select rows whose source belongs or whose alternative belongs and direction is bilateral.
- Include each forward pair and both directions for bilateral rows in a distinct set.

**Steps**

1. For a nonempty code set select rows whose source belongs or whose alternative belongs and direction is bilateral.
2. Include each forward pair and both directions for bilateral rows in a distinct set.
3. Empty input gives an empty set.

**Edge cases**

- Empty input gives an empty set.

**Evidence** [item_alternative.py L89–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L89-L109) `get_alternative_item_pairs`

---

<a id="e-stk-item-135"></a>

### E-STK-ITEM-135 · Substitute picker

`permission` · trigger `api:erpnext.stock.doctype.item_alternative.item_alternative.get_alternative_items` · applies to Item Alternative · confidence high

Require access to the filtered Item before searching. Union distinct forward alternative codes and bilateral reverse source codes containing the text. Apply offset and limit without explicit ordering.

**Conditions**

- Require access to the filtered Item before searching.
- Apply offset and limit without explicit ordering.

**Steps**

1. Require access to the filtered Item before searching.
2. Union distinct forward alternative codes and bilateral reverse source codes containing the text.
3. Apply offset and limit without explicit ordering.

**Refused when**

- Require access to the filtered Item before searching. If access is missing, deny the operation with a permission error.

**Evidence** [item_alternative.py L114–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_alternative/item_alternative.py#L114-L125) `get_alternative_items`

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

### E-STK-ITEM-139 · Recheck existing variants

`state` · trigger `on_update` · applies to Item Attribute · confidence high

Invoke value rename propagation then abbreviation-driven code changes. Join attribute rows to Items with nonblank template, returning names and values with optional limit. Validate numeric increments for every such variant, otherwise check only values removed from the prior set against current choices in nonvariant mode. With no prior record or changed disabled flag write that flag to all matching variant attribute rows. Apply [E-STK-ITEM-462](/kb/rules/e-stk-item-4/#e-stk-item-462) and [E-STK-ITEM-463](/kb/rules/e-stk-item-4/#e-stk-item-463) before rechecking.

**Conditions**

- Validate numeric increments for every such variant, otherwise check only values removed from the prior set against current choices in nonvariant mode.
- Apply [E-STK-ITEM-462](/kb/rules/e-stk-item-4/#e-stk-item-462) and [E-STK-ITEM-463](/kb/rules/e-stk-item-4/#e-stk-item-463) before rechecking.
- Join attribute rows to Items with nonblank template, returning names and values with optional limit.
- With no prior record or changed disabled flag write that flag to all matching variant attribute rows.

**Steps**

1. Invoke value rename propagation then abbreviation-driven code changes.
2. Join attribute rows to Items with nonblank template, returning names and values with optional limit.
3. Validate numeric increments for every such variant, otherwise check only values removed from the prior set against current choices in nonvariant mode.
4. With no prior record or changed disabled flag write that flag to all matching variant attribute rows.
5. Apply [E-STK-ITEM-462](/kb/rules/e-stk-item-4/#e-stk-item-462) and [E-STK-ITEM-463](/kb/rules/e-stk-item-4/#e-stk-item-463) before rechecking.

**Edge cases**

- Validate numeric increments for every such variant, otherwise check only values removed from the prior set against current choices in nonvariant mode.
- With no prior record or changed disabled flag write that flag to all matching variant attribute rows.

**Evidence** [item_attribute.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L53) `ItemAttribute.on_update`; [item_attribute.py L55–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L55-L65) `ItemAttribute.set_enabled_disabled_in_items`; [item_attribute.py L80–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L80-L91) `ItemAttribute.validate_exising_items`; [item_attribute.py L93–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L93-L98) `ItemAttribute.get_removed_attribute_values`; [item_attribute.py L67–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L67-L78) `ItemAttribute.get_variants_using_attribute`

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

**Evidence** [item_manufacturer.py L52–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L52-L61) `ItemManufacturer.manage_default_item_manufacturer`; [item_manufacturer.py L63–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L63-L65) `ItemManufacturer.has_default_changed`; [item_manufacturer.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L67-L72) `ItemManufacturer.clear_item_default`; [item_manufacturer.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L74-L80) `ItemManufacturer.set_item_default`; [item_manufacturer.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L33-L35) `ItemManufacturer.on_trash`; [__init__.py L26–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L26-L35) `set_default`

**Tests cited** `TestItemManufacturer.test_editing_default_row_clears_old_item_default`, `TestItemManufacturer.test_moving_default_row_clears_only_old_item_default`, `TestItemManufacturer.test_moving_row_as_default_updates_both_items`, `TestItemManufacturer.test_deleting_default_row_clears_item_default`, `TestItemManufacturer.test_default_needs_item_write_permission`

---

<a id="e-stk-item-143"></a>

### E-STK-ITEM-143 · Part lookup

`permission` · trigger `api:erpnext.stock.doctype.item_manufacturer.item_manufacturer.get_item_manufacturer_part_no` · applies to Item Manufacturer · confidence high

The endpoint requires permission for the supplied item. The internal lookup returns one part number matching item and manufacturer without filtering for default or imposing a tie order.

**Conditions**

- The endpoint requires permission for the supplied item.
- The internal lookup returns one part number matching item and manufacturer without filtering for default or imposing a tie order.

**Refused when**

- The endpoint requires permission for the supplied item. If access is missing, deny the operation with a permission error.

**Edge cases**

- The internal lookup returns one part number matching item and manufacturer without filtering for default or imposing a tie order.

**Evidence** [item_manufacturer.py L84–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L84-L86) `get_item_manufacturer_part_no`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`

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

- Reject a missing item and identify it.
- Reject a supplied unit without an Item conversion row for this item and unit.
- Reject reversed validity and request an end after the start.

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

`integration` · trigger `validate` · applies to Item Standard Cost · confidence high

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

`defaulting` · trigger `validate` · applies to Item Standard Cost · confidence high

Take the first populated `purchase_price_variance_account` from item, group and brand company defaults in order. Fall back to Company `default_purchase_price_variance_account`. If none exists reject and request an item or company purchase variance account.

**Conditions**

- Fall back to Company `default_purchase_price_variance_account`.
- If none exists reject and request an item or company purchase variance account.

**Steps**

1. Take the first populated `purchase_price_variance_account` from item, group and brand company defaults in order.
2. Fall back to Company `default_purchase_price_variance_account`.
3. If none exists reject and request an item or company purchase variance account.

**Settings**

- Fall back to Company `default_purchase_price_variance_account`.

**Refused when**

- If none exists reject and request an item or company purchase variance account.

**Edge cases**

- If none exists reject and request an item or company purchase variance account.

**Evidence** [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`

**Tests cited** `TestItemStandardCost.test_pr_books_variance_to_ppv_account`, `TestItemStandardCost.test_pr_throws_without_ppv_account`

---

<a id="e-stk-item-162"></a>

### E-STK-ITEM-162 · Manufacturing variance account

`defaulting` · trigger `validate` · applies to Item Standard Cost · confidence high

Take the first populated `manufacturing_variance_account` from item, group and brand company defaults in order. Fall back to Company `default_manufacturing_variance_account`. Reject missing configuration and request a manufacturing variance account.

**Conditions**

- Fall back to Company `default_manufacturing_variance_account`.
- Reject missing configuration and request a manufacturing variance account.

**Steps**

1. Take the first populated `manufacturing_variance_account` from item, group and brand company defaults in order.
2. Fall back to Company `default_manufacturing_variance_account`.
3. Reject missing configuration and request a manufacturing variance account.

**Settings**

- Fall back to Company `default_manufacturing_variance_account`.

**Refused when**

- Reject missing configuration and request a manufacturing variance account.

**Edge cases**

- Reject missing configuration and request a manufacturing variance account.

**Evidence** [item_standard_cost.py L405–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L405-L419) `get_manufacturing_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`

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

- Require Item Standard Cost access for the lookup. If access is missing, deny the operation with a permission error.
- Reject a supplied company outside applicable user company limits.

**Edge cases**

- Select enabled stock nontemplates explicitly using Standard Cost and include blank or null methods only for that default.

**Evidence** [item_standard_cost.py L438–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L438-L489) `get_standard_cost_items`

**Tests cited** `TestItemStandardCost.test_item_link_query_lists_only_standard_cost_items`

---

<a id="e-stk-item-164"></a>

### E-STK-ITEM-164 · Default copy set

`defaulting` · trigger `called-by:ItemVariantSettings.set_default_fields` · applies to Item Variant Settings · confidence high

Rebuild the list from Item metadata in order, skipping `no_copy`, HTML, section and column breaks, buttons and Read Only fields. Exclude series, code, name, website publication, standard rate, opening stock, image, description, template reference, valuation rate, barcodes, template flag and attributes.

**Conditions**

- Rebuild the list from Item metadata in order, skipping `no_copy`, HTML, section and column breaks, buttons and Read Only fields.

**Evidence** [item_variant_settings.py L34–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L34-L59) `ItemVariantSettings.set_default_fields`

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

`integration` · trigger `called-by:get_price_list_details` · applies to Price List · confidence high

Use a truthy hash cache entry unchanged. On miss read currency, unit independence and enabled flag. Reject absent or disabled lists and cache valid results. The boolean helper instead returns false for blank names or falsy cached enabled values.

**Conditions**

- Reject absent or disabled lists and cache valid results.
- The boolean helper instead returns false for blank names or falsy cached enabled values.
- On miss read currency, unit independence and enabled flag.

**Steps**

1. Use a truthy hash cache entry unchanged.
2. On miss read currency, unit independence and enabled flag.
3. Reject absent or disabled lists and cache valid results.
4. The boolean helper instead returns false for blank names or falsy cached enabled values.

**Refused when**

- Reject absent or disabled lists and cache valid results.

**Edge cases**

- Use a truthy hash cache entry unchanged.
- Reject absent or disabled lists and cache valid results.
- The boolean helper instead returns false for blank names or falsy cached enabled values.

**Evidence** [price_list.py L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L128-L141) `get_price_list_details`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`

---

<a id="e-stk-item-172"></a>

### E-STK-ITEM-172 · Default direction

`validation` · trigger `validate` · applies to Price List · confidence high

For a populated default list reject a falsy integer side flag and identify the required direction, labeling selling explicitly and all other inputs as buying.

**Conditions**

- For a populated default list reject a falsy integer side flag and identify the required direction, labeling selling explicitly and all other inputs as buying.

**Refused when**

- For a populated default list reject a falsy integer side flag and identify the required direction, labeling selling explicitly and all other inputs as buying.

**Edge cases**

- For a populated default list reject a falsy integer side flag and identify the required direction, labeling selling explicitly and all other inputs as buying.

**Evidence** [price_list.py L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L148-L154) `validate_default_price_list_side`; [price_list.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L157-L158) `get_price_list_side_label`

**Tests cited** `TestPriceList.test_buying_list_cannot_be_customer_default`

---

<a id="e-stk-item-173"></a>

### E-STK-ITEM-173 · Geographic availability

`validation` · trigger `validate` · applies to Price List · confidence high

Skip when list or country is absent. Fetch countries by parent list and Price List parent type. Reject a country outside a nonempty selection and identify list and country. Empty selections impose no restriction.

**Conditions**

- Skip when list or country is absent.
- Reject a country outside a nonempty selection and identify list and country.

**Steps**

1. Skip when list or country is absent.
2. Fetch countries by parent list and Price List parent type.
3. Reject a country outside a nonempty selection and identify list and country.
4. Empty selections impose no restriction.

**Refused when**

- Reject a country outside a nonempty selection and identify list and country.

**Edge cases**

- Skip when list or country is absent.
- Empty selections impose no restriction.

**Evidence** [price_list.py L161–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L161-L173) `validate_price_list_country`

**Tests cited** `TestPriceList.test_price_list_restricted_to_other_country_is_refused`

---

<a id="e-stk-item-174"></a>

### E-STK-ITEM-174 · Site defaults

`state` · trigger `validate` · applies to Stock Settings · confidence high

Persist `item_naming_by`, `item_group`, `stock_uom`, `allow_negative_stock`, `use_serial_batch_fields`, `enable_serial_and_batch_no_for_item` and `set_serial_and_batch_bundle_naming_based_on_naming_series` as database defaults, replacing null with empty text. Request Item series mode exactly for Naming Series with code hiding requested and mandatory argument zero. Apply barcode, tracking, valuation, cleaning, repost, reservation, price, quantity precision and batch valuation checks in order. In series mode show the optional series field, fill null or empty series from the first nonempty metadata option, tolerate a missing-series exception and hide the optional item code. Outside series mode hide the optional series, show and require the code and fill missing or empty codes from document names.

**Conditions**

- Request Item series mode exactly for Naming Series with code hiding requested and mandatory argument zero.
- In series mode show the optional series field, fill null or empty series from the first nonempty metadata option, tolerate a missing-series exception and hide the optional item code. Outside series mode hide the optional series, show and require the code and fill missing or empty codes from document names.
- Persist `item_naming_by`, `item_group`, `stock_uom`, `allow_negative_stock`, `use_serial_batch_fields`, `enable_serial_and_batch_no_for_item` and `set_serial_and_batch_bundle_naming_based_on_naming_series` as database defaults, replacing null with empty text.
- In series mode show the optional series field, fill null or empty series from the first nonempty metadata option, tolerate a missing-series exception and hide the optional item code.
- Outside series mode hide the optional series, show and require the code and fill missing or empty codes from document names.

**Steps**

1. Persist `item_naming_by`, `item_group`, `stock_uom`, `allow_negative_stock`, `use_serial_batch_fields`, `enable_serial_and_batch_no_for_item` and `set_serial_and_batch_bundle_naming_based_on_naming_series` as database defaults, replacing null with empty text.
2. Request Item series mode exactly for Naming Series with code hiding requested and mandatory argument zero.
3. Apply barcode, tracking, valuation, cleaning, repost, reservation, price, quantity precision and batch valuation checks in order.
4. In series mode show the optional series field, fill null or empty series from the first nonempty metadata option, tolerate a missing-series exception and hide the optional item code. Outside series mode hide the optional series, show and require the code and fill missing or empty codes from document names.

**Edge cases**

- Persist `item_naming_by`, `item_group`, `stock_uom`, `allow_negative_stock`, `use_serial_batch_fields`, `enable_serial_and_batch_no_for_item` and `set_serial_and_batch_bundle_naming_based_on_naming_series` as database defaults, replacing null with empty text.
- Request Item series mode exactly for Naming Series with code hiding requested and mandatory argument zero.
- In series mode show the optional series field, fill null or empty series from the first nonempty metadata option, tolerate a missing-series exception and hide the optional item code.
- Outside series mode hide the optional series, show and require the code and fill missing or empty codes from document names.

**Evidence** [stock_settings.py L77–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L77-L110) `StockSettings.validate`; [naming.py L9–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L48) `set_by_naming_series`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`

---

<a id="e-stk-item-175"></a>

### E-STK-ITEM-175 · Boot cache

`automation` · trigger `on_update` · applies to Stock Settings · confidence high

On change to `disable_serial_no_and_batch_selector` or `pick_serial_and_batch_based_on` evict bootinfo immediately and again after commit to cover concurrent reads. Leave it alone otherwise.

**Conditions**

- On change to `disable_serial_no_and_batch_selector` or `pick_serial_and_batch_based_on` evict bootinfo immediately and again after commit to cover concurrent reads.
- Leave it alone otherwise.

**Settings**

- On change to `disable_serial_no_and_batch_selector` or `pick_serial_and_batch_based_on` evict bootinfo immediately and again after commit to cover concurrent reads.

**Edge cases**

- Leave it alone otherwise.

**Evidence** [stock_settings.py L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L112-L113) `StockSettings.on_update`; [stock_settings.py L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L115-L120) `StockSettings.clear_boot_cache`; [stock_settings.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L16-L16) `<module>`

**Tests cited** `TestStockSettings.test_boot_cache_cleared_when_boot_setting_changes`, `TestStockSettings.test_unchanged_save_keeps_site_cache`

---

<a id="e-stk-item-176"></a>

### E-STK-ITEM-176 · Barcode visibility

`state` · trigger `validate` · applies to Stock Settings · confidence high

Only on change to `show_barcode_field` find standard `scan_barcode` fields and their child table types with barcode fields. Set hidden to zero when enabled and one otherwise through property overrides without field validation. Leave item barcode rows intact.

**Conditions**

- Only on change to `show_barcode_field` find standard `scan_barcode` fields and their child table types with barcode fields.
- Set hidden to zero when enabled and one otherwise through property overrides without field validation.

**Steps**

1. Only on change to `show_barcode_field` find standard `scan_barcode` fields and their child table types with barcode fields.
2. Set hidden to zero when enabled and one otherwise through property overrides without field validation.
3. Leave item barcode rows intact.

**Settings**

- Only on change to `show_barcode_field` find standard `scan_barcode` fields and their child table types with barcode fields.

**Edge cases**

- Set hidden to zero when enabled and one otherwise through property overrides without field validation.

**Evidence** [stock_settings.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L122-L135) `StockSettings.update_barcode_field_visibility`; [stock_settings.py L356–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L356-L364) `get_transaction_barcode_fields`

**Tests cited** `TestStockSettings.test_hiding_barcode_field_keeps_item_barcodes`

---

<a id="e-stk-item-177"></a>

### E-STK-ITEM-177 · Batchwise valuation lock

`validation` · trigger `validate` · applies to Stock Settings · confidence high

With previous settings and at least one submitted Serial and Batch Bundle reject turning off `do_not_use_batchwise_valuation` because of valuation risk. Other transitions pass.

**Conditions**

- With previous settings and at least one submitted Serial and Batch Bundle reject turning off `do_not_use_batchwise_valuation` because of valuation risk.

**Refused when**

- With previous settings and at least one submitted Serial and Batch Bundle reject turning off `do_not_use_batchwise_valuation` because of valuation risk.

**Evidence** [stock_settings.py L137–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L137-L150) `StockSettings.validate_do_not_use_batchwise_valuation`

---

<a id="e-stk-item-178"></a>

### E-STK-ITEM-178 · Tracking switch

`validation` · trigger `validate` · applies to Stock Settings · confidence high

Only when switching `enable_serial_and_batch_no_for_item` off from a saved enabled state check dependencies. Reject if any submitted tracking bundle remains. Reject if any item still tracks serials or batches.

**Conditions**

- Only when switching `enable_serial_and_batch_no_for_item` off from a saved enabled state check dependencies.
- Reject if any submitted tracking bundle remains.
- Reject if any item still tracks serials or batches.

**Steps**

1. Only when switching `enable_serial_and_batch_no_for_item` off from a saved enabled state check dependencies.
2. Reject if any submitted tracking bundle remains.
3. Reject if any item still tracks serials or batches.

**Refused when**

- Reject if any submitted tracking bundle remains.
- Reject if any item still tracks serials or batches.

**Evidence** [stock_settings.py L152–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L152-L179) `StockSettings.validate_serial_and_batch_no_settings`

**Tests cited** `TestStockSettings.test_cannot_disable_serial_and_batch_with_tracked_items`

---

<a id="e-stk-item-179"></a>

### E-STK-ITEM-179 · Global valuation lock

`validation` · trigger `validate` · applies to Stock Settings · confidence high

When replacing a populated prior method reject if any uncancelled ledger entry references an item with null or empty valuation method, explaining the dependence on defaults. One match suffices.

**Conditions**

- When replacing a populated prior method reject if any uncancelled ledger entry references an item with null or empty valuation method, explaining the dependence on defaults.

**Refused when**

- When replacing a populated prior method reject if any uncancelled ledger entry references an item with null or empty valuation method, explaining the dependence on defaults.

**Edge cases**

- When replacing a populated prior method reject if any uncancelled ledger entry references an item with null or empty valuation method, explaining the dependence on defaults.

**Evidence** [stock_settings.py L181–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L181-L203) `StockSettings.cant_change_valuation_method`

---

<a id="e-stk-item-180"></a>

### E-STK-ITEM-180 · Description cleanup

`automation` · trigger `validate` · applies to Stock Settings · confidence high

When `clean_description_html` changes from integer false in storage to true, enqueue cleanup after commit, immediately in tests. Scan all items and directly write only changed nonempty descriptions after framework HTML cleaning.

**Conditions**

- When `clean_description_html` changes from integer false in storage to true, enqueue cleanup after commit, immediately in tests.
- Scan all items and directly write only changed nonempty descriptions after framework HTML cleaning.

**Settings**

- When `clean_description_html` changes from integer false in storage to true, enqueue cleanup after commit, immediately in tests.

**Evidence** [stock_settings.py L205–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L205-L212) `StockSettings.validate_clean_description_html`; [stock_settings.py L335–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L335-L340) `clean_all_descriptions`

**Tests cited** `TestStockSettings.test_clean_html`

---

<a id="e-stk-item-181"></a>

### E-STK-ITEM-181 · Freeze date

`validation` · trigger `validate` · applies to Stock Settings · confidence high

Only when `stock_frozen_upto` is populated invoke the pending repost check for that cutoff. Reject any submitted Repost Item Valuation in Queued or In Progress state dated on or before the cutoff across companies. Offer a link to pending work.

**Conditions**

- Only when `stock_frozen_upto` is populated invoke the pending repost check for that cutoff.
- Reject any submitted Repost Item Valuation in Queued or In Progress state dated on or before the cutoff across companies. Offer a link to pending work.
- Reject any submitted Repost Item Valuation in Queued or In Progress state dated on or before the cutoff across companies.

**Settings**

- Only when `stock_frozen_upto` is populated invoke the pending repost check for that cutoff.

**Refused when**

- Reject freezing while qualifying backdated work is pending and request a later retry.

**Evidence** [stock_settings.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L214-L216) `StockSettings.validate_pending_reposts`; [utils.py L786–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L814) `check_pending_reposting`

---

<a id="e-stk-item-182"></a>

### E-STK-ITEM-182 · Reservation conflicts

`validation` · trigger `validate` · applies to Stock Settings · confidence high

Clear automatic reservation when reservation is off, then bypass remaining checks in tests. Reject newly allowing negative stock while reservation is enabled. Reject enabling reservation while negative stock is allowed. Reject disabling reservation with any submitted reservation having positive remaining quantity and report outstanding stock.

**Conditions**

- Clear automatic reservation when reservation is off, then bypass remaining checks in tests.
- Reject newly allowing negative stock while reservation is enabled.
- Reject enabling reservation while negative stock is allowed.
- Reject disabling reservation with any submitted reservation having positive remaining quantity and report outstanding stock.

**Steps**

1. Clear automatic reservation when reservation is off, then bypass remaining checks in tests.
2. Reject newly allowing negative stock while reservation is enabled.
3. Reject enabling reservation while negative stock is allowed.
4. Reject disabling reservation with any submitted reservation having positive remaining quantity and report outstanding stock.

**Refused when**

- Reject newly allowing negative stock while reservation is enabled.
- Reject enabling reservation while negative stock is allowed.
- Reject disabling reservation with any submitted reservation having positive remaining quantity and report outstanding stock.

**Edge cases**

- Reject newly allowing negative stock while reservation is enabled.
- Reject enabling reservation while negative stock is allowed.

**Formula**

Remaining = `reserved_qty` − `delivered_qty` − `transferred_qty` − `consumed_qty`.

**Evidence** [stock_settings.py L218–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L218-L260) `StockSettings.validate_stock_reservation`; [stock_settings.py L367–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L367-L378) `has_open_stock_reservation`

---

<a id="e-stk-item-183"></a>

### E-STK-ITEM-183 · Price fallback warning

`validation` · trigger `validate` · applies to Stock Settings · confidence high

When newly enabling `auto_insert_price_list_rate_if_missing` while Selling Settings `fallback_to_default_price_list` is on, warn that fallback prices may be stored on the transaction list. Do not block saving.

**Conditions**

- When newly enabling `auto_insert_price_list_rate_if_missing` while Selling Settings `fallback_to_default_price_list` is on, warn that fallback prices may be stored on the transaction list.

**Settings**

- When newly enabling `auto_insert_price_list_rate_if_missing` while Selling Settings `fallback_to_default_price_list` is on, warn that fallback prices may be stored on the transaction list.

**Edge cases**

- When newly enabling `auto_insert_price_list_rate_if_missing` while Selling Settings `fallback_to_default_price_list` is on, warn that fallback prices may be stored on the transaction list.

**Evidence** [stock_settings.py L262–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L262-L277) `StockSettings.validate_auto_insert_price_list_rate_if_missing`

---

<a id="e-stk-item-184"></a>

### E-STK-ITEM-184 · Editing precision

`state` · trigger `validate` · applies to Stock Settings · confidence high

On initial activation or change to enabled for stock unit quantity editing, set `conversion_factor` precision to 9 using Float property overrides without field validation. Sales covers Sales Order, Sales Invoice, Delivery Note and Quotation items. Purchase covers Purchase Order, Purchase Receipt, Purchase Invoice, Request for Quotation, Supplier Quotation and Material Request items. Stock entry covers Stock Entry Detail. Disabling does not restore precision.

**Conditions**

- On initial activation or change to enabled for stock unit quantity editing, set `conversion_factor` precision to 9 using Float property overrides without field validation.
- Purchase covers Purchase Order, Purchase Receipt, Purchase Invoice, Request for Quotation, Supplier Quotation and Material Request items.

**Steps**

1. On initial activation or change to enabled for stock unit quantity editing, set `conversion_factor` precision to 9 using Float property overrides without field validation.
2. Sales covers Sales Order, Sales Invoice, Delivery Note and Quotation items.
3. Purchase covers Purchase Order, Purchase Receipt, Purchase Invoice, Request for Quotation, Supplier Quotation and Material Request items.
4. Stock entry covers Stock Entry Detail.
5. Disabling does not restore precision.

**Settings**

- On initial activation or change to enabled for stock unit quantity editing, set `conversion_factor` precision to 9 using Float property overrides without field validation.

**Evidence** [stock_settings.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L279-L289) `StockSettings.change_precision_for_for_sales`; [stock_settings.py L291–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L291-L308) `StockSettings.change_precision_for_purchase`; [stock_settings.py L310–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L310-L320) `StockSettings.change_precision_for_stock_entry`; [stock_settings.py L323–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L323-L332) `StockSettings.make_property_setter_for_precision`

---

<a id="e-stk-item-185"></a>

### E-STK-ITEM-185 · Editing flags

`integration` · trigger `api:erpnext.stock.doctype.stock_settings.stock_settings.get_enable_stock_uom_editing` · applies to Stock Settings · confidence high

Return a mapping of the three Stock Settings permissions to edit stock unit quantity for sales, purchase and stock entry.

**Conditions**

- Return a mapping of the three Stock Settings permissions to edit stock unit quantity for sales, purchase and stock entry.

**Settings**

- Return a mapping of the three Stock Settings permissions to edit stock unit quantity for sales, purchase and stock entry.

**Evidence** [stock_settings.py L344–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L344-L353) `get_enable_stock_uom_editing`

---

<a id="e-stk-item-186"></a>

### E-STK-ITEM-186 · Warehouse identity

`naming` · trigger `autoname` · applies to Warehouse · confidence high

Use warehouse name unchanged unless company exists and the name lacks the exact ending consisting of space, hyphen, space and cached company abbreviation. In that case append that suffix once.

**Conditions**

- Use warehouse name unchanged unless company exists and the name lacks the exact ending consisting of space, hyphen, space and cached company abbreviation.

**Edge cases**

- Use warehouse name unchanged unless company exists and the name lacks the exact ending consisting of space, hyphen, space and cached company abbreviation.

**Evidence** [warehouse.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L54-L61) `Warehouse.autoname`

**Tests cited** `TestWarehouse.test_naming`

---

<a id="e-stk-item-187"></a>

### E-STK-ITEM-187 · Warehouse context

`defaulting` · trigger `onload` · applies to Warehouse · confidence high

With perpetual inventory enabled for the company expose an explicit or resolved account if available, suppressing missing account errors. Load address and contacts and expose existence of uncancelled ledger activity.

**Conditions**

- With perpetual inventory enabled for the company expose an explicit or resolved account if available, suppressing missing account errors.

**Edge cases**

- With perpetual inventory enabled for the company expose an explicit or resolved account if available, suppressing missing account errors.

**Evidence** [warehouse.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L63-L70) `Warehouse.onload`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`

**Tests cited** `TestWarehouse.test_warehouse_onload_allows_missing_inventory_account`

---

<a id="e-stk-item-188"></a>

### E-STK-ITEM-188 · Direct account

`validation` · trigger `validate` · applies to Warehouse · confidence high

Check the explicit account before inventory coverage and structural changes. Reject a company mismatch when both companies are populated. Reject a group or any type other than Stock and request a stock ledger account.

**Conditions**

- Check the explicit account before inventory coverage and structural changes.
- Reject a company mismatch when both companies are populated.
- Reject a group or any type other than Stock and request a stock ledger account.

**Steps**

1. Check the explicit account before inventory coverage and structural changes.
2. Reject a company mismatch when both companies are populated.
3. Reject a group or any type other than Stock and request a stock ledger account.

**Refused when**

- Reject a company mismatch when both companies are populated.
- Reject a group or any type other than Stock and request a stock ledger account.

**Evidence** [warehouse.py L72–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L72-L81) `Warehouse.validate`; [warehouse.py L180–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L180-L197) `Warehouse.validate_warehouse_account`

**Tests cited** `TestWarehouse.test_warehouse_account_must_be_stock_ledger`, `TestWarehouse.test_warehouse_account_company_validation`

---

<a id="e-stk-item-189"></a>

### E-STK-ITEM-189 · Inventory coverage

`validation` · trigger `validate` · applies to Warehouse · confidence high

For new company warehouses with Company `enable_perpetual_inventory` and without `ignore_inventory_account_validation` resolve an inventory account. Without an explicit account copy any parent nested set bounds to the lookup object for inheritance. Reject missing inventory coverage through the account resolver. Use the explicit account or, with parent, the nearest same-company enclosing warehouse with populated account, including equal bounds and taking highest left boundary. Then use company default inventory account or the sole company Stock leaf if exactly one exists. Only a leaf with company requires resolution.

**Conditions**

- For new company warehouses with Company `enable_perpetual_inventory` and without `ignore_inventory_account_validation` resolve an inventory account.
- Without an explicit account copy any parent nested set bounds to the lookup object for inheritance.
- Reject missing inventory coverage through the account resolver.
- Use the explicit account or, with parent, the nearest same-company enclosing warehouse with populated account, including equal bounds and taking highest left boundary. Then use company default inventory account or the sole company Stock leaf if exactly one exists. Only a leaf with company requires resolution.
- Use the explicit account or, with parent, the nearest same-company enclosing warehouse with populated account, including equal bounds and taking highest left boundary.
- Then use company default inventory account or the sole company Stock leaf if exactly one exists.
- Only a leaf with company requires resolution.

**Steps**

1. For new company warehouses with Company `enable_perpetual_inventory` and without `ignore_inventory_account_validation` resolve an inventory account.
2. Without an explicit account copy any parent nested set bounds to the lookup object for inheritance.
3. Reject missing inventory coverage through the account resolver.
4. Use the explicit account or, with parent, the nearest same-company enclosing warehouse with populated account, including equal bounds and taking highest left boundary. Then use company default inventory account or the sole company Stock leaf if exactly one exists. Only a leaf with company requires resolution.

**Settings**

- For new company warehouses with Company `enable_perpetual_inventory` and without `ignore_inventory_account_validation` resolve an inventory account.

**Refused when**

- Reject an unresolved company leaf account and request warehouse or company configuration.

**Edge cases**

- Reject missing inventory coverage through the account resolver.

**Evidence** [warehouse.py L199–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L199-L216) `Warehouse.validate_inventory_account`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Tests cited** `TestWarehouse.test_new_warehouse_requires_inventory_account`, `TestWarehouse.test_new_warehouse_can_inherit_inventory_account`, `TestWarehouse.test_new_warehouse_inherits_from_parent_created_in_same_transaction`

---

<a id="e-stk-item-190"></a>

### E-STK-ITEM-190 · Structural edits

`validation` · trigger `validate` · applies to Warehouse · confidence high

On existing group flag changes apply these safeguards. Reject conversion to group with any ledger history including cancelled rows. Reject grouping if any bin has nonzero actual, reserved, ordered, indented, projected or planned quantity, naming the first item. Reject grouping a warehouse referenced as an Item Default warehouse. Reject conversion to ledger with direct children.

**Conditions**

- Reject conversion to group with any ledger history including cancelled rows.
- Reject grouping if any bin has nonzero actual, reserved, ordered, indented, projected or planned quantity, naming the first item.
- Reject grouping a warehouse referenced as an Item Default warehouse.
- Reject conversion to ledger with direct children.

**Steps**

1. On existing group flag changes apply these safeguards.
2. Reject conversion to group with any ledger history including cancelled rows.
3. Reject grouping if any bin has nonzero actual, reserved, ordered, indented, projected or planned quantity, naming the first item.
4. Reject grouping a warehouse referenced as an Item Default warehouse.
5. Reject conversion to ledger with direct children.

**Refused when**

- Reject conversion to group with any ledger history including cancelled rows.
- Reject grouping if any bin has nonzero actual, reserved, ordered, indented, projected or planned quantity, naming the first item.
- Reject grouping a warehouse referenced as an Item Default warehouse.
- Reject conversion to ledger with direct children.

**Edge cases**

- Reject conversion to group with any ledger history including cancelled rows.

**Evidence** [warehouse.py L156–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L156-L178) `Warehouse.validate_group_conversion`; [warehouse.py L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L242-L253) `Warehouse.get_bin_with_quantity`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`

**Tests cited** `TestWarehouse.test_group_flag_cannot_be_flipped_by_save`, `TestWarehouse.test_convert_to_group_refused_with_open_orders_or_item_default`

---

<a id="e-stk-item-191"></a>

### E-STK-ITEM-191 · Company ownership

`validation` · trigger `validate` · applies to Warehouse · confidence high

On edits changing company apply two checks. Reject any ledger history including cancellations or any bin, reporting stock dependencies. Reject direct child warehouses because ownership cannot change under them.

**Conditions**

- Reject any ledger history including cancellations or any bin, reporting stock dependencies.
- Reject direct child warehouses because ownership cannot change under them.

**Steps**

1. On edits changing company apply two checks.
2. Reject any ledger history including cancellations or any bin, reporting stock dependencies.
3. Reject direct child warehouses because ownership cannot change under them.

**Refused when**

- Reject any ledger history including cancellations or any bin, reporting stock dependencies.
- Reject direct child warehouses because ownership cannot change under them.

**Evidence** [warehouse.py L127–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L127-L143) `Warehouse.validate_company_change`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`

**Tests cited** `TestWarehouse.test_company_cannot_change_with_stock`, `TestWarehouse.test_company_cannot_change_on_group_with_children`

---

<a id="e-stk-item-192"></a>

### E-STK-ITEM-192 · Warehouse customer

`validation` · trigger `validate` · applies to Warehouse · confidence high

On edits changing an existing nonempty customer reject any uncancelled stock history and identify the warehouse. Assigning a first customer bypasses this check.

**Conditions**

- On edits changing an existing nonempty customer reject any uncancelled stock history and identify the warehouse.

**Refused when**

- On edits changing an existing nonempty customer reject any uncancelled stock history and identify the warehouse.

**Evidence** [warehouse.py L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L145-L154) `Warehouse.validate_customer_change`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`

**Tests cited** `TestWarehouse.test_customer_is_locked_after_stock_transactions`

---

<a id="e-stk-item-193"></a>

### E-STK-ITEM-193 · Parent selection

`validation` · trigger `validate` · applies to Warehouse · confidence high

Reject a supplied parent unless it is a group and its company is blank or matches this warehouse. A missing parent is allowed.

**Conditions**

- Reject a supplied parent unless it is a group and its company is blank or matches this warehouse.
- A missing parent is allowed.

**Refused when**

- Reject a supplied parent unless it is a group and its company is blank or matches this warehouse.

**Edge cases**

- Reject a supplied parent unless it is a group and its company is blank or matches this warehouse.
- A missing parent is allowed.

**Evidence** [warehouse.py L113–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L113-L125) `Warehouse.validate_parent_warehouse`

**Tests cited** `TestWarehouse.test_parent_warehouse_must_be_group_of_same_company`

---

<a id="e-stk-item-194"></a>

### E-STK-ITEM-194 · Disable warehouse

`validation` · trigger `validate` · applies to Warehouse · confidence high

Only on edits switching to disabled reject a bin with nonzero actual quantity and name one item holding stock. Negative stock also blocks disabling.

**Conditions**

- Only on edits switching to disabled reject a bin with nonzero actual quantity and name one item holding stock.

**Refused when**

- Only on edits switching to disabled reject a bin with nonzero actual quantity and name one item holding stock.

**Edge cases**

- Only on edits switching to disabled reject a bin with nonzero actual quantity and name one item holding stock.
- Negative stock also blocks disabling.

**Evidence** [warehouse.py L100–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L100-L111) `Warehouse.validate_disable_with_stock`

**Tests cited** `TestWarehouse.test_warehouse_with_stock_cannot_be_disabled`

---

<a id="e-stk-item-195"></a>

### E-STK-ITEM-195 · Transit destination

`validation` · trigger `validate` · applies to Warehouse · confidence high

When populated reject the default transit warehouse unless its type is Transit, it is a leaf and its company matches. No enabled filter is applied here.

**Conditions**

- When populated reject the default transit warehouse unless its type is Transit, it is a leaf and its company matches.
- No enabled filter is applied here.

**Refused when**

- When populated reject the default transit warehouse unless its type is Transit, it is a leaf and its company matches.

**Edge cases**

- No enabled filter is applied here.

**Evidence** [warehouse.py L83–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L83-L98) `Warehouse.validate_default_in_transit_warehouse`

**Tests cited** `TestWarehouse.test_default_in_transit_warehouse_must_be_transit_ledger`

---

<a id="e-stk-item-196"></a>

### E-STK-ITEM-196 · Account change alert

`validation` · trigger `validate` · applies to Warehouse · confidence high

For existing warehouses with any ledger entries warn about divergence between warehouse and account balances unless the current account is nonempty and unchanged. Even an unchanged empty account can trigger this warning.

**Conditions**

- For existing warehouses with any ledger entries warn about divergence between warehouse and account balances unless the current account is nonempty and unchanged.

**Edge cases**

- For existing warehouses with any ledger entries warn about divergence between warehouse and account balances unless the current account is nonempty and unchanged.
- Even an unchanged empty account can trigger this warning.

**Evidence** [warehouse.py L255–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L255-L274) `Warehouse.warn_about_multiple_warehouse_account`

---

<a id="e-stk-item-197"></a>

### E-STK-ITEM-197 · Warehouse removal

`state` · trigger `on_trash` · applies to Warehouse · confidence high

Reject deletion if a bin has nonzero actual, reserved, ordered, indented, projected or planned quantity and identify the item. Reject any ledger history even cancelled. Reject direct children. Otherwise delete bins, refresh nested set structure and null all matching Item Default warehouse links.

**Conditions**

- Reject deletion if a bin has nonzero actual, reserved, ordered, indented, projected or planned quantity and identify the item.
- Reject any ledger history even cancelled.
- Reject direct children.
- Otherwise delete bins, refresh nested set structure and null all matching Item Default warehouse links.

**Steps**

1. Reject deletion if a bin has nonzero actual, reserved, ordered, indented, projected or planned quantity and identify the item.
2. Reject any ledger history even cancelled.
3. Reject direct children.
4. Otherwise delete bins, refresh nested set structure and null all matching Item Default warehouse links.

**Refused when**

- Reject deletion if a bin has nonzero actual, reserved, ordered, indented, projected or planned quantity and identify the item.
- Reject any ledger history even cancelled.
- Reject direct children.

**Edge cases**

- Reject any ledger history even cancelled.
- Otherwise delete bins, refresh nested set structure and null all matching Item Default warehouse links.

**Evidence** [warehouse.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L224-L240) `Warehouse.on_trash`; [warehouse.py L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L242-L253) `Warehouse.get_bin_with_quantity`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`; [warehouse.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L221-L222) `Warehouse.update_nsm_model`; [warehouse.py L309–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L309-L310) `Warehouse.unlink_from_items`

**Tests cited** `TestWarehouse.test_unlinking_warehouse_from_item_defaults`

---

<a id="e-stk-item-198"></a>

### E-STK-ITEM-198 · Conversion command

`state` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.convert_to_group_or_ledger` · applies to Warehouse · confidence high

On POST use the argument or form document name. Require write permission before toggling. Reject group to ledger conversion with children. Reject conversion to ledger with any ledger history. Reject conversion to group with any ledger history. Otherwise toggle the flag and save with normal validation. The instance dispatcher discards the success value.

**Conditions**

- Require write permission before toggling.
- Reject group to ledger conversion with children.
- Reject conversion to ledger with any ledger history.
- Reject conversion to group with any ledger history.
- Otherwise toggle the flag and save with normal validation.

**Steps**

1. On POST use the argument or form document name.
2. Require write permission before toggling.
3. Reject group to ledger conversion with children.
4. Reject conversion to ledger with any ledger history.
5. Reject conversion to group with any ledger history.
6. Otherwise toggle the flag and save with normal validation.
7. The instance dispatcher discards the success value.

**Refused when**

- Require write permission before toggling. If access is missing, deny the operation with a permission error.
- Reject group to ledger conversion with children.
- Reject conversion to ledger with any ledger history.
- Reject conversion to group with any ledger history.

**Edge cases**

- Otherwise toggle the flag and save with normal validation.

**Evidence** [warehouse.py L347–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L347-L356) `convert_to_group_or_ledger`; [warehouse.py L285–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L285-L289) `Warehouse.convert_to_group_or_ledger`; [warehouse.py L291–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L291-L299) `Warehouse.convert_to_ledger`; [warehouse.py L301–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L301-L307) `Warehouse.convert_to_group`; [warehouse.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L276-L280) `Warehouse.check_if_sle_exists`; [warehouse.py L282–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L282-L283) `Warehouse.check_if_child_exists`

**Tests cited** `TestWarehouse.test_group_non_group_conversion`

---

<a id="e-stk-item-199"></a>

### E-STK-ITEM-199 · Tree children

`integration` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.get_children` · applies to Warehouse · confidence high

For root force empty parent and parse string inclusion flags as JSON. Match null-coalesced parent and filter companies by supplied company, null and empty string. Exclude disabled rows when the column exists unless requested. Return permission-filtered name as value and group as expandable ordered by name.

**Conditions**

- For root force empty parent and parse string inclusion flags as JSON.
- Exclude disabled rows when the column exists unless requested.

**Steps**

1. For root force empty parent and parse string inclusion flags as JSON.
2. Match null-coalesced parent and filter companies by supplied company, null and empty string.
3. Exclude disabled rows when the column exists unless requested.
4. Return permission-filtered name as value and group as expandable ordered by name.

**Edge cases**

- For root force empty parent and parse string inclusion flags as JSON.
- Match null-coalesced parent and filter companies by supplied company, null and empty string.
- Exclude disabled rows when the column exists unless requested.

**Evidence** [warehouse.py L314–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L314-L331) `get_children`

**Tests cited** `TestWarehouse.test_get_children`

---

<a id="e-stk-item-200"></a>

### E-STK-ITEM-200 · Tree insertion

`state` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.add_node` · applies to Warehouse · confidence high

On POST construct tree arguments from form data, clear parent for integer-truthy root flag and insert the resulting document.

**Conditions**

- On POST construct tree arguments from form data, clear parent for integer-truthy root flag and insert the resulting document.

**Evidence** [warehouse.py L335–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L335-L343) `add_node`

---

<a id="e-stk-item-201"></a>

### E-STK-ITEM-201 · Descendant selection

`integration` · trigger `validate` · applies to Warehouse · confidence high

Cache for this request all Warehouse descendants ordered by left boundary ignoring permissions and append the requested warehouse itself last.

**Evidence** [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Tests cited** `TestItem.test_reorder_group_change_is_checked`

---

<a id="e-stk-item-202"></a>

### E-STK-ITEM-202 · Effective account selection

`integration` · trigger `validate` · applies to Warehouse · confidence high

Filter the optionally company-scoped warehouse account map for leaves whose resolved account matches. Reject an empty result and identify the account. Build the map in left then right boundary order, preloading stock leaf accounts once per company missing any assignment. Use explicit account then resolved parent from the populated map or inclusive ancestor lookup when empty, then company default then a sole Stock leaf. Skip unresolved entries and cache account currencies. Reuse nonempty per-company maps outside tests.

**Conditions**

- Filter the optionally company-scoped warehouse account map for leaves whose resolved account matches.
- Reject an empty result and identify the account.
- Build the map in left then right boundary order, preloading stock leaf accounts once per company missing any assignment. Use explicit account then resolved parent from the populated map or inclusive ancestor lookup when empty, then company default then a sole Stock leaf. Skip unresolved entries and cache account currencies. Reuse nonempty per-company maps outside tests.
- Build the map in left then right boundary order, preloading stock leaf accounts once per company missing any assignment.
- Use explicit account then resolved parent from the populated map or inclusive ancestor lookup when empty, then company default then a sole Stock leaf.
- Skip unresolved entries and cache account currencies.
- Reuse nonempty per-company maps outside tests.

**Refused when**

- Reject an empty result and identify the account.
- The shared resolver rejects an unresolved company leaf only in strict mode, which map building disables.

**Edge cases**

- Reject an empty result and identify the account.
- Build the map in left then right boundary order, preloading stock leaf accounts once per company missing any assignment.
- Use explicit account then resolved parent from the populated map or inclusive ancestor lookup when empty, then company default then a sole Stock leaf.

**Evidence** [warehouse.py L367–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L367-L378) `get_warehouses_based_on_account`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Tests cited** `TestWarehouse.test_warehouses_based_on_account_follow_effective_account`

---

<a id="e-stk-item-203"></a>

### E-STK-ITEM-203 · Ledger tree filter

`integration` · trigger `validate` · applies to Warehouse · confidence high

Leave the query unchanged without a warehouse filter. Wrap a single string as a list, obtain selected bounds, then require existence of the ledger warehouse inside at least one inclusive nested set range.

**Conditions**

- Leave the query unchanged without a warehouse filter.
- Wrap a single string as a list, obtain selected bounds, then require existence of the ledger warehouse inside at least one inclusive nested set range.

**Edge cases**

- Leave the query unchanged without a warehouse filter.

**Porting notes**

- An entirely unmatched nonempty list leaves no first interval and risks an indexing error.

**Evidence** [warehouse.py L382–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L382-L414) `apply_warehouse_filter`

---

<a id="e-stk-item-204"></a>

### E-STK-ITEM-204 · Reorder picker

`permission` · trigger `api:erpnext.stock.doctype.warehouse.warehouse.get_warehouses_for_reorder` · applies to Warehouse · confidence high

Require warehouse access. Reject a specified nonexistent warehouse and identify it. Return permitted enabled groups plus the enabled specified warehouse sorted by name as rows. Search text and supplied paging are unused.

**Conditions**

- Require warehouse access.
- Reject a specified nonexistent warehouse and identify it.
- Return permitted enabled groups plus the enabled specified warehouse sorted by name as rows.

**Steps**

1. Require warehouse access.
2. Reject a specified nonexistent warehouse and identify it.
3. Return permitted enabled groups plus the enabled specified warehouse sorted by name as rows.
4. Search text and supplied paging are unused.

**Refused when**

- Require warehouse access. If access is missing, deny the operation with a permission error.
- Reject a specified nonexistent warehouse and identify it.

**Evidence** [warehouse.py L419–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L419-L439) `get_warehouses_for_reorder`

**Tests cited** `TestItem.test_group_warehouse_for_reorder_item`

---

<a id="e-stk-item-205"></a>

### E-STK-ITEM-205 · Transaction lookup boundary

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_details` · applies to all transactions · confidence high

Validate pricing context before internal lookup and parse validation and warehouse overwrite switches as JSON. Require cached item permission unless passed a Supplier Quotation document object with `ignore_permissions`. Before returning enforce user warehouse permissions for both populated result and context warehouses.

**Conditions**

- Validate pricing context before internal lookup and parse validation and warehouse overwrite switches as JSON.
- Require cached item permission unless passed a Supplier Quotation document object with `ignore_permissions`.
- Before returning enforce user warehouse permissions for both populated result and context warehouses.

**Steps**

1. Validate pricing context before internal lookup and parse validation and warehouse overwrite switches as JSON.
2. Require cached item permission unless passed a Supplier Quotation document object with `ignore_permissions`.
3. Before returning enforce user warehouse permissions for both populated result and context warehouses.

**Refused when**

- Require cached item permission unless passed a Supplier Quotation document object with `ignore_permissions`. If access is missing, deny the operation with a permission error.
- Before returning enforce user warehouse permissions for both populated result and context warehouses. If access is missing, deny the operation with a permission error.

**Evidence** [get_item_details.py L89–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L89-L101) `get_item_details`; [get_item_details.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L132-L142) `_get_item_details`

**Tests cited** `TestItem.test_get_item_details`

---

<a id="e-stk-item-206"></a>

### E-STK-ITEM-206 · Resolve transaction inputs

`defaulting` · trigger `called-by:_preprocess_ctx` · applies to all transactions · confidence high

Fill absent price list from selling then buying list. Without item code prefer barcode parent lookup over serial record item lookup. Reject an unknown barcode and identify it without serial fallback. Reject an unknown serial number and identify it. Then establish transaction type.

**Conditions**

- Without item code prefer barcode parent lookup over serial record item lookup.
- Reject an unknown barcode and identify it without serial fallback.
- Reject an unknown serial number and identify it.
- Fill absent price list from selling then buying list.

**Steps**

1. Fill absent price list from selling then buying list.
2. Without item code prefer barcode parent lookup over serial record item lookup.
3. Reject an unknown barcode and identify it without serial fallback.
4. Reject an unknown serial number and identify it.
5. Then establish transaction type.

**Refused when**

- Reject an unknown barcode and identify it without serial fallback.
- Reject an unknown serial number and identify it.

**Edge cases**

- Fill absent price list from selling then buying list.
- Reject an unknown barcode and identify it without serial fallback.

**Evidence** [get_item_details.py L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L75-L84) `_preprocess_ctx`; [get_item_details.py L549–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L549-L559) `get_item_code`

---

<a id="e-stk-item-207"></a>

### E-STK-ITEM-207 · Lookup eligibility

`validation` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

Require company before checking expiry and disabled state. Reject templates and request a variant. Except on Material Request, check subcontracted contexts. For the old flow reject items without subcontract classification. For the new flow reject stock items and request nonstock.

**Conditions**

- Require company before checking expiry and disabled state.
- Reject templates and request a variant.
- Except on Material Request, check subcontracted contexts.
- For the old flow reject items without subcontract classification.
- For the new flow reject stock items and request nonstock.

**Steps**

1. Require company before checking expiry and disabled state.
2. Reject templates and request a variant.
3. Except on Material Request, check subcontracted contexts.
4. For the old flow reject items without subcontract classification.
5. For the new flow reject stock items and request nonstock.

**Refused when**

- Reject lookup without a company and request a company selection.
- Reject templates and request a variant.
- For the old flow reject items without subcontract classification.
- For the new flow reject stock items and request nonstock.

**Edge cases**

- Require company before checking expiry and disabled state.

**Evidence** [get_item_details.py L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L562-L582) `validate_item_details`

---

<a id="e-stk-item-208"></a>

### E-STK-ITEM-208 · Transaction enrichment

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

After eligibility parse string documents and replace transaction date with document transaction date or posting date, copying bill date for Purchase Invoice. Build basic details, select tax template and serialize the tax map from document or context and selected or input template. Add party references, withholding only for Sales Invoice and Purchase Invoice, valuation only for Sales Order and Quotation, then blanket order details.

**Conditions**

- After eligibility parse string documents and replace transaction date with document transaction date or posting date, copying bill date for Purchase Invoice.
- Add party references, withholding only for Sales Invoice and Purchase Invoice, valuation only for Sales Order and Quotation, then blanket order details.

**Steps**

1. After eligibility parse string documents and replace transaction date with document transaction date or posting date, copying bill date for Purchase Invoice.
2. Build basic details, select tax template and serialize the tax map from document or context and selected or input template.
3. Add party references, withholding only for Sales Invoice and Purchase Invoice, valuation only for Sales Order and Quotation, then blanket order details.

**Evidence** [get_item_details.py L144–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L144-L171) `_get_item_details`

**Tests cited** `TestItem.test_get_item_details`, `TestItem.test_get_asset_item_details`, `TestItem.test_item_tax_template`

---

<a id="e-stk-item-209"></a>

### E-STK-ITEM-209 · Selling fallback

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

Temporarily remove customer during Purchase Order, Purchase Receipt and Purchase Invoice pricing. Use locked source prices when available, otherwise look up list rate. When the resulting rate is falsy for selling with Selling Settings `fallback_to_default_price_list` enabled retry on a context copy using `selling_price_list` and clearing `price_list_uom_dependant`. Restore customer and apply point of sale overrides for a populated customer with integer-truthy point of sale flag.

**Conditions**

- Use locked source prices when available, otherwise look up list rate.
- When the resulting rate is falsy for selling with Selling Settings `fallback_to_default_price_list` enabled retry on a context copy using `selling_price_list` and clearing `price_list_uom_dependant`.
- Restore customer and apply point of sale overrides for a populated customer with integer-truthy point of sale flag.
- Temporarily remove customer during Purchase Order, Purchase Receipt and Purchase Invoice pricing.

**Steps**

1. Temporarily remove customer during Purchase Order, Purchase Receipt and Purchase Invoice pricing.
2. Use locked source prices when available, otherwise look up list rate.
3. When the resulting rate is falsy for selling with Selling Settings `fallback_to_default_price_list` enabled retry on a context copy using `selling_price_list` and clearing `price_list_uom_dependant`.
4. Restore customer and apply point of sale overrides for a populated customer with integer-truthy point of sale flag.

**Settings**

- When the resulting rate is falsy for selling with Selling Settings `fallback_to_default_price_list` enabled retry on a context copy using `selling_price_list` and clearing `price_list_uom_dependant`.

**Edge cases**

- Use locked source prices when available, otherwise look up list rate.
- When the resulting rate is falsy for selling with Selling Settings `fallback_to_default_price_list` enabled retry on a context copy using `selling_price_list` and clearing `price_list_uom_dependant`.

**Evidence** [get_item_details.py L172–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L172-L196) `_get_item_details`

---

<a id="e-stk-item-210"></a>

### E-STK-ITEM-210 · Pricing and allocation order

`state` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

Refresh bins for stock items. Copy each output field into context only if its current value is absent or null, then replace a falsy list rate from output. Apply pricing rules with document and validation switch only without a locked source. When Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is enabled and no bundle exists, run outward selection for explicit serial and batch fields or POS Invoice, passing the lock state. See [E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500) through [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505) for the pricing sequence.

**Conditions**

- Refresh bins for stock items.
- Copy each output field into context only if its current value is absent or null, then replace a falsy list rate from output.
- Apply pricing rules with document and validation switch only without a locked source.
- When Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is enabled and no bundle exists, run outward selection for explicit serial and batch fields or POS Invoice, passing the lock state.

**Steps**

1. Refresh bins for stock items.
2. Copy each output field into context only if its current value is absent or null, then replace a falsy list rate from output.
3. Apply pricing rules with document and validation switch only without a locked source.
4. When Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is enabled and no bundle exists, run outward selection for explicit serial and batch fields or POS Invoice, passing the lock state.

**Settings**

- When Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is enabled and no bundle exists, run outward selection for explicit serial and batch fields or POS Invoice, passing the lock state.

**Edge cases**

- Copy each output field into context only if its current value is absent or null, then replace a falsy list rate from output.
- When Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is enabled and no bundle exists, run outward selection for explicit serial and batch fields or POS Invoice, passing the lock state.

**Evidence** [get_item_details.py L198–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L198-L217) `_get_item_details`

---

<a id="e-stk-item-211"></a>

### E-STK-ITEM-211 · Final row values

`calculation` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

With transaction date and nonzero lead days set schedule and lead time dates to that date plus lead days. For subcontracting set supplied BOM or resolve a default. For Material Request choose truthy context rate or output list rate and multiply floating context quantity by floating rate without explicit rounding. Remove all framework child and standard fields before returning.

**Conditions**

- For subcontracting set supplied BOM or resolve a default.
- For Material Request choose truthy context rate or output list rate and multiply floating context quantity by floating rate without explicit rounding.
- Remove all framework child and standard fields before returning.
- With transaction date and nonzero lead days set schedule and lead time dates to that date plus lead days.

**Steps**

1. With transaction date and nonzero lead days set schedule and lead time dates to that date plus lead days.
2. For subcontracting set supplied BOM or resolve a default.
3. For Material Request choose truthy context rate or output list rate and multiply floating context quantity by floating rate without explicit rounding.
4. Remove all framework child and standard fields before returning.

**Formula**

Material Request amount = quantity × selected rate.

**Evidence** [get_item_details.py L219–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L219-L230) `_get_item_details`; [get_item_details.py L233–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L233-L236) `remove_standard_fields`

---

<a id="e-stk-item-212"></a>

### E-STK-ITEM-212 · Source pricing links

`permission` · trigger `called-by:get_rate_locked_source_row` · applies to all transactions · confidence high

Parse string documents and use parent type before document type. Skip absent document, return, unmapped type or inactive lock. For `child_docname` use the first matching document item or skip if missing, otherwise use context. Purchase Order follows `supplier_quotation_item`, Purchase Receipt follows `purchase_order_item` and Purchase Invoice tries `po_detail` then `pr_detail`. Sales Order follows `quotation_item`, Delivery Note tries `so_detail` then `si_detail` and Sales Invoice tries `so_detail` then `dn_detail`. For the first populated link read stored pricing and parent identity and return only if the source exists and request-cached parent permission passes for this user. Failure stops further link attempts.

**Conditions**

- Parse string documents and use parent type before document type.
- Skip absent document, return, unmapped type or inactive lock.
- For `child_docname` use the first matching document item or skip if missing, otherwise use context.
- For the first populated link read stored pricing and parent identity and return only if the source exists and request-cached parent permission passes for this user.

**Steps**

1. Parse string documents and use parent type before document type.
2. Skip absent document, return, unmapped type or inactive lock.
3. For `child_docname` use the first matching document item or skip if missing, otherwise use context.
4. Purchase Order follows `supplier_quotation_item`, Purchase Receipt follows `purchase_order_item` and Purchase Invoice tries `po_detail` then `pr_detail`.
5. Sales Order follows `quotation_item`, Delivery Note tries `so_detail` then `si_detail` and Sales Invoice tries `so_detail` then `dn_detail`.
6. For the first populated link read stored pricing and parent identity and return only if the source exists and request-cached parent permission passes for this user.
7. Failure stops further link attempts.

**Edge cases**

- Skip absent document, return, unmapped type or inactive lock.
- For `child_docname` use the first matching document item or skip if missing, otherwise use context.

**Evidence** [get_item_details.py L244–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L244-L276) `get_rate_locked_source_row`; [get_item_details.py L240–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L240-L241) `has_source_doc_permission`; [get_item_details.py L56–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L56-L72) `<module>`

---

<a id="e-stk-item-213"></a>

### E-STK-ITEM-213 · Lock activation

`validation` · trigger `called-by:get_rate_locked_source_row` · applies to all transactions · confidence high

For Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice use integer Buying Settings `maintain_same_rate` unless internal supplier and represented company equals company. For other types use integer Selling Settings `maintain_same_sales_rate` unless internal customer with that equality. Exempt transfers have no lock.

**Conditions**

- For Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice use integer Buying Settings `maintain_same_rate` unless internal supplier and represented company equals company.
- For other types use integer Selling Settings `maintain_same_sales_rate` unless internal customer with that equality.

**Steps**

1. For Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice use integer Buying Settings `maintain_same_rate` unless internal supplier and represented company equals company.
2. For other types use integer Selling Settings `maintain_same_sales_rate` unless internal customer with that equality.
3. Exempt transfers have no lock.

**Settings**

- For Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice use integer Buying Settings `maintain_same_rate` unless internal supplier and represented company equals company.
- For other types use integer Selling Settings `maintain_same_sales_rate` unless internal customer with that equality.

**Edge cases**

- Exempt transfers have no lock.

**Evidence** [get_item_details.py L279–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L279-L290) `maintain_same_rate_enabled`; [get_item_details.py L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L42-L48) `<module>`

---

<a id="e-stk-item-214"></a>

### E-STK-ITEM-214 · Restore persisted pricing

`state` · trigger `called-by:lock_source_rate` · applies to all transactions · confidence high

Copy floating source rate, discount percentage, discount amount and margin amount or rate, preserving margin type. Use floating source list rate or floating source rate when the list rate is falsy.

**Conditions**

- Use floating source list rate or floating source rate when the list rate is falsy.

**Edge cases**

- Use floating source list rate or floating source rate when the list rate is falsy.

**Evidence** [get_item_details.py L293–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L293-L303) `lock_source_rate`

---

<a id="e-stk-item-215"></a>

### E-STK-ITEM-215 · Bundle valuation

`calculation` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

For Sales Order and Quotation with an enabled Product Bundle named for the code sum floating products of each component valuation in the output warehouse and its stock quantity per bundle unit. Otherwise use the item's own valuation lookup. Component quantity is floating bundle component quantity times its item conversion factor, using one for absent unit or falsy factor.

**Conditions**

- For Sales Order and Quotation with an enabled Product Bundle named for the code sum floating products of each component valuation in the output warehouse and its stock quantity per bundle unit.
- Component quantity is floating bundle component quantity times its item conversion factor, using one for absent unit or falsy factor.
- Otherwise use the item's own valuation lookup.

**Edge cases**

- Otherwise use the item's own valuation lookup.
- Component quantity is floating bundle component quantity times its item conversion factor, using one for absent unit or falsy factor.

**Formula**

Bundle rate = sum(component rate × component stock quantity per unit).

**Evidence** [get_item_details.py L306–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L306-L324) `set_valuation_rate`; [get_item_details.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L167-L168) `_get_item_details`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`; [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`

---

<a id="e-stk-item-216"></a>

### E-STK-ITEM-216 · Outward selection context

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

With automatic outward creation enabled, no bundle and explicit tracking fields or POS Invoice, process only Delivery Note, POS Invoice and stock-updating Sales Invoice with output warehouse and positive stock quantity. Round that quantity to child stock precision. Request reserved items with context item and warehouse, Stock Settings `pick_serial_and_batch_based_on`, document name if present, child name, type and quantity. Supply `against_sales_order` on deliveries or `sales_order` on invoices, plus `so_detail` and any ignored serials.

**Conditions**

- With automatic outward creation enabled, no bundle and explicit tracking fields or POS Invoice, process only Delivery Note, POS Invoice and stock-updating Sales Invoice with output warehouse and positive stock quantity.
- Request reserved items with context item and warehouse, Stock Settings `pick_serial_and_batch_based_on`, document name if present, child name, type and quantity.

**Steps**

1. With automatic outward creation enabled, no bundle and explicit tracking fields or POS Invoice, process only Delivery Note, POS Invoice and stock-updating Sales Invoice with output warehouse and positive stock quantity.
2. Round that quantity to child stock precision.
3. Request reserved items with context item and warehouse, Stock Settings `pick_serial_and_batch_based_on`, document name if present, child name, type and quantity.
4. Supply `against_sales_order` on deliveries or `sales_order` on invoices, plus `so_detail` and any ignored serials.

**Settings**

- With automatic outward creation enabled, no bundle and explicit tracking fields or POS Invoice, process only Delivery Note, POS Invoice and stock-updating Sales Invoice with output warehouse and positive stock quantity.
- Request reserved items with context item and warehouse, Stock Settings `pick_serial_and_batch_based_on`, document name if present, child name, type and quantity.

**Edge cases**

- With automatic outward creation enabled, no bundle and explicit tracking fields or POS Invoice, process only Delivery Note, POS Invoice and stock-updating Sales Invoice with output warehouse and positive stock quantity.

**Evidence** [get_item_details.py L327–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L327-L362) `update_stock`; [get_item_details.py L212–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L212-L217) `_get_item_details`

---

<a id="e-stk-item-217"></a>

### E-STK-ITEM-217 · Outward batch price

`state` · trigger `called-by:update_stock` · applies to all transactions · confidence high

For batch items without a context batch set a covering batch if found and report requested stock quantity as actual batch quantity. Unless rate locked, request the batch price with document selling list if document exists, otherwise context list, using output unit and code. A truthy rate overwrites both actual and list rates. Then consider serial selection for serialized items.

**Conditions**

- For batch items without a context batch set a covering batch if found and report requested stock quantity as actual batch quantity.
- Unless rate locked, request the batch price with document selling list if document exists, otherwise context list, using output unit and code.
- Then consider serial selection for serialized items.

**Steps**

1. For batch items without a context batch set a covering batch if found and report requested stock quantity as actual batch quantity.
2. Unless rate locked, request the batch price with document selling list if document exists, otherwise context list, using output unit and code.
3. A truthy rate overwrites both actual and list rates.
4. Then consider serial selection for serialized items.

**Edge cases**

- Unless rate locked, request the batch price with document selling list if document exists, otherwise context list, using output unit and code.

**Evidence** [get_item_details.py L363–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L363-L380) `update_stock`

---

<a id="e-stk-item-218"></a>

### E-STK-ITEM-218 · Outward serial assignment

`state` · trigger `called-by:update_stock` · applies to all transactions · confidence high

Without batch tracking select only if no context serial exists. With batches skip explicit tracking field mode and otherwise select if serial text is missing or parsed count differs from output stock quantity. Restrict tracked batches to context then output batch when available. Append document-used serials to exclusions, fetch outward numbers and join at most the integer stock quantity with newlines. Pass serial lists through unchanged or split text on commas and newlines and trim and discard blanks. Apply [E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453) and [E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454).

**Conditions**

- Without batch tracking select only if no context serial exists.
- With batches skip explicit tracking field mode and otherwise select if serial text is missing or parsed count differs from output stock quantity.
- Restrict tracked batches to context then output batch when available.
- Pass serial lists through unchanged or split text on commas and newlines and trim and discard blanks. Apply [E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453) and [E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454).
- Append document-used serials to exclusions, fetch outward numbers and join at most the integer stock quantity with newlines.

**Steps**

1. Without batch tracking select only if no context serial exists.
2. With batches skip explicit tracking field mode and otherwise select if serial text is missing or parsed count differs from output stock quantity.
3. Restrict tracked batches to context then output batch when available.
4. Append document-used serials to exclusions, fetch outward numbers and join at most the integer stock quantity with newlines.
5. Pass serial lists through unchanged or split text on commas and newlines and trim and discard blanks. Apply [E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453) and [E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454).

**Edge cases**

- Without batch tracking select only if no context serial exists.
- With batches skip explicit tracking field mode and otherwise select if serial text is missing or parsed count differs from output stock quantity.
- Pass serial lists through unchanged or split text on commas and newlines and trim and discard blanks.

**Evidence** [get_item_details.py L383–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L383-L390) `needs_serial_nos`; [get_item_details.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L406-L416) `has_incorrect_serial_nos`; [get_item_details.py L393–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L393-L403) `set_serial_nos_for_outward`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-stk-item-219"></a>

### E-STK-ITEM-219 · Covering batch

`calculation` · trigger `called-by:update_stock` · applies to all transactions · confidence high

Ask for available batches with quantity zero. With a document deduct each matching taken quantity rounded to Serial and Batch Entry quantity precision and round the remainder again, deleting nonpositive balances. Only consider the first remaining batch and require its floating availability to cover requested quantity rounded at that precision. Otherwise return none.

**Conditions**

- Ask for available batches with quantity zero.
- Only consider the first remaining batch and require its floating availability to cover requested quantity rounded at that precision.
- With a document deduct each matching taken quantity rounded to Serial and Batch Entry quantity precision and round the remainder again, deleting nonpositive balances.
- Otherwise return none.

**Steps**

1. Ask for available batches with quantity zero.
2. With a document deduct each matching taken quantity rounded to Serial and Batch Entry quantity precision and round the remainder again, deleting nonpositive balances.
3. Only consider the first remaining batch and require its floating availability to cover requested quantity rounded at that precision.
4. Otherwise return none.

**Edge cases**

- Ask for available batches with quantity zero.
- With a document deduct each matching taken quantity rounded to Serial and Batch Entry quantity precision and round the remainder again, deleting nonpositive balances.
- Otherwise return none.

**Formula**

Remaining = round(previous − round(taken)).

**Evidence** [get_item_details.py L419–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L419-L430) `get_batch_no_covering_qty`; [get_item_details.py L433–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L433-L439) `filter_batches`

---

<a id="e-stk-item-220"></a>

### E-STK-ITEM-220 · Existing batch usage

`calculation` · trigger `called-by:filter_batches` · applies to all transactions · confidence high

Combine item and current packed rows with missing, blank or matching warehouse. For explicit batches take the recomputed stock quantity using the requested item code. For other rows with bundles query all entries under those bundle names with batch set and append absolute quantities. Neither the row selection nor the bundle query adds an item filter.

**Conditions**

- For explicit batches take the recomputed stock quantity using the requested item code.
- For other rows with bundles query all entries under those bundle names with batch set and append absolute quantities.
- Combine item and current packed rows with missing, blank or matching warehouse.

**Steps**

1. Combine item and current packed rows with missing, blank or matching warehouse.
2. For explicit batches take the recomputed stock quantity using the requested item code.
3. For other rows with bundles query all entries under those bundle names with batch set and append absolute quantities.
4. Neither the row selection nor the bundle query adds an item filter.

**Edge cases**

- Combine item and current packed rows with missing, blank or matching warehouse.

**Formula**

Bundle usage per entry = absolute quantity.

**Evidence** [get_item_details.py L442–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L442-L465) `get_batch_qty_taken_by_rows`

---

<a id="e-stk-item-221"></a>

### E-STK-ITEM-221 · Packed quantity

`calculation` · trigger `called-by:get_current_packed_items` · applies to all transactions · confidence high

Without packed items return no rows. Convert mappings to documents and copy each retained packed row with quantity recomputed at Packed Item quantity precision. If Stock Settings `allow_to_edit_stock_uom_qty_for_sales` is enabled first round parent stock quantity to the parent row stock precision. For each surviving parent item and component consume the first matching old packed row. Multiply component quantity by its unit conversion or one for missing or matching unit. Prefer a supplied sales order ratio only if this factor-adjusted amount times order stock quantity rounded to packed quantity precision differs from stored packed quantity.

**Conditions**

- Without packed items return no rows.
- If Stock Settings `allow_to_edit_stock_uom_qty_for_sales` is enabled first round parent stock quantity to the parent row stock precision.
- For each surviving parent item and component consume the first matching old packed row. Multiply component quantity by its unit conversion or one for missing or matching unit. Prefer a supplied sales order ratio only if this factor-adjusted amount times order stock quantity rounded to packed quantity precision differs from stored packed quantity.
- Convert mappings to documents and copy each retained packed row with quantity recomputed at Packed Item quantity precision.
- Multiply component quantity by its unit conversion or one for missing or matching unit.
- Prefer a supplied sales order ratio only if this factor-adjusted amount times order stock quantity rounded to packed quantity precision differs from stored packed quantity.

**Steps**

1. Without packed items return no rows.
2. Convert mappings to documents and copy each retained packed row with quantity recomputed at Packed Item quantity precision.
3. If Stock Settings `allow_to_edit_stock_uom_qty_for_sales` is enabled first round parent stock quantity to the parent row stock precision.
4. For each surviving parent item and component consume the first matching old packed row. Multiply component quantity by its unit conversion or one for missing or matching unit. Prefer a supplied sales order ratio only if this factor-adjusted amount times order stock quantity rounded to packed quantity precision differs from stored packed quantity.

**Settings**

- If Stock Settings `allow_to_edit_stock_uom_qty_for_sales` is enabled first round parent stock quantity to the parent row stock precision.

**Edge cases**

- Without packed items return no rows.
- Multiply component quantity by its unit conversion or one for missing or matching unit.

**Formula**

Packed quantity = round(component quantity per unit × bundle row stock quantity).

**Evidence** [get_item_details.py L468–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L468-L485) `get_current_packed_items`; [get_item_details.py L488–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L488-L494) `get_bundle_row_stock_qty`; [packed_item.py L156–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L156-L181) `get_kept_packed_items`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`; [packed_item.py L416–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L416-L426) `get_ordered_qty_per_unit`; [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`

---

<a id="e-stk-item-222"></a>

### E-STK-ITEM-222 · Recalculate row stock

`calculation` · trigger `called-by:get_row_stock_qty` · applies to all transactions · confidence high

Choose row unit then cached item sales then stock unit. For stock unit return floating quantity directly, otherwise multiply by floating row factor or request-cached item factor when absent or zero.

**Conditions**

- For stock unit return floating quantity directly, otherwise multiply by floating row factor or request-cached item factor when absent or zero.

**Edge cases**

- For stock unit return floating quantity directly, otherwise multiply by floating row factor or request-cached item factor when absent or zero.

**Formula**

Stock quantity = quantity × applicable factor.

**Evidence** [get_item_details.py L497–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L497-L506) `get_row_stock_qty`; [get_item_details.py L510–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L510-L511) `get_uom_conversion_factor`

---

<a id="e-stk-item-223"></a>

### E-STK-ITEM-223 · Used serial exclusion

`integration` · trigger `called-by:get_filtered_serial_nos` · applies to all transactions · confidence high

Collect a set of parsed nonempty serial fields from a specified table or from items and current packed items. The filtering caller returns the supplied serials outside that set in input order.

**Conditions**

- Collect a set of parsed nonempty serial fields from a specified table or from items and current packed items.
- The filtering caller returns the supplied serials outside that set in input order.

**Edge cases**

- The filtering caller returns the supplied serials outside that set in input order.

**Evidence** [get_item_details.py L514–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L514-L516) `get_filtered_serial_nos`; [get_item_details.py L519–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L519-L529) `get_used_serial_nos`

---

<a id="e-stk-item-224"></a>

### E-STK-ITEM-224 · Stock lookup scope

`defaulting` · trigger `called-by:_get_item_details` · applies to all transactions · confidence high

For stock items on Material Transfer requests query only the source warehouse if permitted and use no warehouse otherwise. For other rows with output warehouse include children and request company totals only if child type is unspecified or contains `company_total_stock`.

**Conditions**

- For stock items on Material Transfer requests query only the source warehouse if permitted and use no warehouse otherwise.
- For other rows with output warehouse include children and request company totals only if child type is unspecified or contains `company_total_stock`.

**Edge cases**

- For stock items on Material Transfer requests query only the source warehouse if permitted and use no warehouse otherwise.

**Evidence** [get_item_details.py L532–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L532-L542) `update_bin_details`; [get_item_details.py L545–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L545-L546) `needs_company_total_stock`; [get_item_details.py L198–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L198-L199) `_get_item_details`

---

<a id="e-stk-item-225"></a>

### E-STK-ITEM-225 · Basic defaults

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Load the cached item when absent. For variants without taxes when template tax rows exist, append template taxes and copy replenishment rows only if missing. Load company defaults for item, group and brand and resolve warehouse. On Material Request recover missing request type from the saved document.

**Conditions**

- Load the cached item when absent.
- For variants without taxes when template tax rows exist, append template taxes and copy replenishment rows only if missing.
- Load company defaults for item, group and brand and resolve warehouse.
- On Material Request recover missing request type from the saved document.

**Steps**

1. Load the cached item when absent.
2. For variants without taxes when template tax rows exist, append template taxes and copy replenishment rows only if missing.
3. Load company defaults for item, group and brand and resolve warehouse.
4. On Material Request recover missing request type from the saved document.

**Edge cases**

- Load the cached item when absent.
- For variants without taxes when template tax rows exist, append template taxes and copy replenishment rows only if missing.
- On Material Request recover missing request type from the saved document.

**Evidence** [get_item_details.py L623–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L623-L646) `get_basic_details`; [item.py L509–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L509-L527) `Item.update_template_tables`

---

<a id="e-stk-item-226"></a>

### E-STK-ITEM-226 · Asset expense

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For fixed assets with construction in progress accounting use the category and company `capital_work_in_progress_account`. Otherwise on Purchase Invoice, Purchase Receipt, Purchase Order and Material Request seek the item category `fixed_asset_account`. Fall back to ordinary expense selection for a falsy result. Use the integer Asset Category switch `enable_cwip_accounting`. For either category account read one Asset Category Account matching the category parent and `company_name`, taking the category from the saved fixed asset item for ordinary fixed asset purchases. The construction account lookup tries Company after a missing category account and refuses to proceed if neither provides one.

**Conditions**

- For fixed assets with construction in progress accounting use the category and company `capital_work_in_progress_account`.
- Fall back to ordinary expense selection for a falsy result.
- Use the integer Asset Category switch `enable_cwip_accounting`. For either category account read one Asset Category Account matching the category parent and `company_name`, taking the category from the saved fixed asset item for ordinary fixed asset purchases. The construction account lookup tries Company after a missing category account and refuses to proceed if neither provides one.
- Otherwise on Purchase Invoice, Purchase Receipt, Purchase Order and Material Request seek the item category `fixed_asset_account`.
- The construction account lookup tries Company after a missing category account and refuses to proceed if neither provides one.

**Steps**

1. For fixed assets with construction in progress accounting use the category and company `capital_work_in_progress_account`.
2. Otherwise on Purchase Invoice, Purchase Receipt, Purchase Order and Material Request seek the item category `fixed_asset_account`.
3. Fall back to ordinary expense selection for a falsy result.
4. Use the integer Asset Category switch `enable_cwip_accounting`. For either category account read one Asset Category Account matching the category parent and `company_name`, taking the category from the saved fixed asset item for ordinary fixed asset purchases. The construction account lookup tries Company after a missing category account and refuses to proceed if neither provides one.

**Refused when**

- When no category is available and the company lacks the construction account, request company configuration.
- When a category exists but neither it nor Company supplies the construction account, identify both places to configure it.

**Edge cases**

- Otherwise on Purchase Invoice, Purchase Receipt, Purchase Order and Material Request seek the item category `fixed_asset_account`.
- Fall back to ordinary expense selection for a falsy result.
- The construction account lookup tries Company after a missing category account and refuses to proceed if neither provides one.

**Evidence** [get_item_details.py L648–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L648-L669) `get_basic_details`; [get_item_details.py L700–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L700-L701) `get_basic_details`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`; [asset.py L1493–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1493-L1509) `get_asset_account`; [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `get_asset_category_account`

**Tests cited** `TestItem.test_get_asset_item_details`

---

<a id="e-stk-item-227"></a>

### E-STK-ITEM-227 · Transaction units and batch

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Preserve a supplied unit. For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice default to sales unit. For Purchase Order, Purchase Receipt, Purchase Invoice, purchase Material Requests and Supplier Quotation prefer purchase unit. Otherwise or when absent use stock unit. Always set context stock unit and blank a batch belonging to another item.

**Conditions**

- For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice default to sales unit.
- For Purchase Order, Purchase Receipt, Purchase Invoice, purchase Material Requests and Supplier Quotation prefer purchase unit.
- Otherwise or when absent use stock unit.

**Steps**

1. Preserve a supplied unit.
2. For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice default to sales unit.
3. For Purchase Order, Purchase Receipt, Purchase Invoice, purchase Material Requests and Supplier Quotation prefer purchase unit.
4. Otherwise or when absent use stock unit.
5. Always set context stock unit and blank a batch belonging to another item.

**Edge cases**

- Otherwise or when absent use stock unit.
- Always set context stock unit and blank a batch belonging to another item.

**Evidence** [get_item_details.py L671–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L671-L688) `get_basic_details`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

---

<a id="e-stk-item-228"></a>

### E-STK-ITEM-228 · Initialize row

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Populate code, name, group, brand, trimmed description and image, warehouse, accounts, cost center, tracking flags, batch, units, fixed asset status, transaction date, blanket flag, default bill of materials and commission. Start quantity and stock quantity at floating requested quantity or one. Initialize list, actual and base rates and amounts, net rate and amount and discount percentage to zero and carry floating discount amount or zero. Return minimum order quantity only on Material Request else blank, stock update flag only on sales or purchase invoices, supplier delivery only on Sales Order or Sales Invoice and last purchase rate only on Purchase Order, otherwise zero.

**Conditions**

- Return minimum order quantity only on Material Request else blank, stock update flag only on sales or purchase invoices, supplier delivery only on Sales Order or Sales Invoice and last purchase rate only on Purchase Order, otherwise zero.

**Steps**

1. Populate code, name, group, brand, trimmed description and image, warehouse, accounts, cost center, tracking flags, batch, units, fixed asset status, transaction date, blanket flag, default bill of materials and commission.
2. Start quantity and stock quantity at floating requested quantity or one.
3. Initialize list, actual and base rates and amounts, net rate and amount and discount percentage to zero and carry floating discount amount or zero.
4. Return minimum order quantity only on Material Request else blank, stock update flag only on sales or purchase invoices, supplier delivery only on Sales Order or Sales Invoice and last purchase rate only on Purchase Order, otherwise zero.

**Edge cases**

- Initialize list, actual and base rates and amounts, net rate and amount and discount percentage to zero and carry floating discount amount or zero.
- Return minimum order quantity only on Material Request else blank, stock update flag only on sales or purchase invoices, supplier delivery only on Sales Order or Sales Invoice and last purchase rate only on Purchase Order, otherwise zero.

**Evidence** [get_item_details.py L690–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L690-L740) `get_basic_details`; [get_item_details.py L797–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L797-L798) `get_basic_details`

**Tests cited** `TestItem.test_get_item_details`

---

<a id="e-stk-item-229"></a>

### E-STK-ITEM-229 · Service and supply defaults

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For nonstock items lacking an expense account take company service expense account. Set supplier only if found in item, group then brand order. With either deferred flag include service dates and selected deferral details.

**Conditions**

- For nonstock items lacking an expense account take company service expense account.
- Set supplier only if found in item, group then brand order.
- With either deferred flag include service dates and selected deferral details.

**Steps**

1. For nonstock items lacking an expense account take company service expense account.
2. Set supplier only if found in item, group then brand order.
3. With either deferred flag include service dates and selected deferral details.

**Evidence** [get_item_details.py L742–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L742-L750) `get_basic_details`; [get_item_details.py L1288–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1288-L1289) `get_default_supplier`

---

<a id="e-stk-item-230"></a>

### E-STK-ITEM-230 · Stock quantity

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Force factor one for stock unit, otherwise use truthy context factor or strict item conversion lookup. Copy factor to context, multiply output quantity by it and round to transaction child stock quantity precision, storing on output and context.

**Conditions**

- Force factor one for stock unit, otherwise use truthy context factor or strict item conversion lookup.

**Edge cases**

- Force factor one for stock unit, otherwise use truthy context factor or strict item conversion lookup.

**Formula**

Stock quantity = round(quantity × factor, child stock quantity precision).

**Evidence** [get_item_details.py L753–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L753-L764) `get_basic_details`

---

<a id="e-stk-item-231"></a>

### E-STK-ITEM-231 · Last purchase override

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Unless Buying Settings `disable_last_purchase_rate` is on, replace last purchase rate for Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice using the purchase order helper with document name, exchange rate, item and unit factor. Exclude the current document from purchase history and use the last base net rate per stock unit, falling back without history to a truthy cached item purchase rate, otherwise no result. Multiply by conversion factor then divide by exchange rate, each floating input defaulting to one when falsy.

**Conditions**

- Unless Buying Settings `disable_last_purchase_rate` is on, replace last purchase rate for Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice using the purchase order helper with document name, exchange rate, item and unit factor.
- Exclude the current document from purchase history and use the last base net rate per stock unit, falling back without history to a truthy cached item purchase rate, otherwise no result. Multiply by conversion factor then divide by exchange rate, each floating input defaulting to one when falsy.
- Exclude the current document from purchase history and use the last base net rate per stock unit, falling back without history to a truthy cached item purchase rate, otherwise no result.
- Multiply by conversion factor then divide by exchange rate, each floating input defaulting to one when falsy.

**Settings**

- Unless Buying Settings `disable_last_purchase_rate` is on, replace last purchase rate for Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice using the purchase order helper with document name, exchange rate, item and unit factor.

**Edge cases**

- Exclude the current document from purchase history and use the last base net rate per stock unit, falling back without history to a truthy cached item purchase rate, otherwise no result.
- Multiply by conversion factor then divide by exchange rate, each floating input defaulting to one when falsy.

**Evidence** [get_item_details.py L767–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L767-L774) `get_basic_details`; [get_item_details.py L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L42-L48) `<module>`; [purchase_order.py L845–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L845-L859) `item_last_purchase_rate`

---

<a id="e-stk-item-232"></a>

### E-STK-ITEM-232 · Missing company accounts

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Fill absent income, expense and cost center with company defaults and normalize absent warehouse to null. For perpetual inventory stock items on Purchase Receipt or stock-updating Purchase Invoice use `stock_received_but_not_billed` instead of regular company expense fallback.

**Conditions**

- For perpetual inventory stock items on Purchase Receipt or stock-updating Purchase Invoice use `stock_received_but_not_billed` instead of regular company expense fallback.
- Fill absent income, expense and cost center with company defaults and normalize absent warehouse to null.

**Edge cases**

- Fill absent income, expense and cost center with company defaults and normalize absent warehouse to null.
- For perpetual inventory stock items on Purchase Receipt or stock-updating Purchase Invoice use `stock_received_but_not_billed` instead of regular company expense fallback.

**Evidence** [get_item_details.py L776–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L776-L795) `get_basic_details`

---

<a id="e-stk-item-233"></a>

### E-STK-ITEM-233 · Manufacturer on transactions

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For a supplied manufacturer find one matching item and manufacturer part. Set the part when found, otherwise clear both fields. Without manufacturer copy cached item default manufacturer and part when data exists.

**Conditions**

- For a supplied manufacturer find one matching item and manufacturer part.
- Set the part when found, otherwise clear both fields.
- Without manufacturer copy cached item default manufacturer and part when data exists.

**Steps**

1. For a supplied manufacturer find one matching item and manufacturer part.
2. Set the part when found, otherwise clear both fields.
3. Without manufacturer copy cached item default manufacturer and part when data exists.

**Edge cases**

- Set the part when found, otherwise clear both fields.

**Evidence** [get_item_details.py L800–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L800-L818) `get_basic_details`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `_get_item_manufacturer_part_no`

**Tests cited** `TestItemManufacturer.test_purchase_order_part_no_follows_manufacturer`

---

<a id="e-stk-item-234"></a>

### E-STK-ITEM-234 · Barcode and weight

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

When child metadata includes barcode, query all barcode rows by each item parent, grouping strings by code, accepting a single code in lieu of a list. Populate only for exactly one barcode. Prefer truthy context weight and unit independently to item defaults. For nonzero unit weight compute total without further rounding.

**Conditions**

- When child metadata includes barcode, query all barcode rows by each item parent, grouping strings by code, accepting a single code in lieu of a list.
- Populate only for exactly one barcode.
- For nonzero unit weight compute total without further rounding.

**Steps**

1. When child metadata includes barcode, query all barcode rows by each item parent, grouping strings by code, accepting a single code in lieu of a list.
2. Populate only for exactly one barcode.
3. Prefer truthy context weight and unit independently to item defaults.
4. For nonzero unit weight compute total without further rounding.

**Formula**

Total weight = weight per unit × stock quantity.

**Evidence** [get_item_details.py L820–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L820-L828) `get_basic_details`; [get_item_details.py L736–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L736-L737) `get_basic_details`; [get_item_details.py L881–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L881-L886) `update_barcode_value`; [get_item_details.py L889–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L889-L912) `get_barcode_data`

---

<a id="e-stk-item-235"></a>

### E-STK-ITEM-235 · Warehouse priority

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Load missing defaults from item, group and brand by company. Preserve a supplied warehouse when overwrite is false. Otherwise prefer `set_warehouse`, then first nonempty accessible item, group or brand warehouse then context warehouse. If still absent with company try its accessible default. Accessibility accepts the first populated choice without Warehouse user permissions, otherwise the first passing them.

**Conditions**

- Preserve a supplied warehouse when overwrite is false.
- If still absent with company try its accessible default.
- Accessibility accepts the first populated choice without Warehouse user permissions, otherwise the first passing them.
- Load missing defaults from item, group and brand by company.
- Otherwise prefer `set_warehouse`, then first nonempty accessible item, group or brand warehouse then context warehouse.

**Steps**

1. Load missing defaults from item, group and brand by company.
2. Preserve a supplied warehouse when overwrite is false.
3. Otherwise prefer `set_warehouse`, then first nonempty accessible item, group or brand warehouse then context warehouse.
4. If still absent with company try its accessible default.
5. Accessibility accepts the first populated choice without Warehouse user permissions, otherwise the first passing them.

**Edge cases**

- Load missing defaults from item, group and brand by company.
- Otherwise prefer `set_warehouse`, then first nonempty accessible item, group or brand warehouse then context warehouse.
- If still absent with company try its accessible default.
- Accessibility accepts the first populated choice without Warehouse user permissions, otherwise the first passing them.

**Evidence** [get_item_details.py L835–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L835-L862) `get_item_warehouse_`; [get_item_details.py L865–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L878) `get_accessible_warehouse`

---

<a id="e-stk-item-236"></a>

### E-STK-ITEM-236 · Bulk tax lookup

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_tax_info` · applies to all transactions · confidence high

Parse the document and item pairs. Read the optional rate and template mappings, treating omitted mappings as empty. Skip empty pairs, processed row keys and keys without a supplied template. Reject a nonstring item code. Resolve each cached item's template from company, category, keyed base net rate and template then serialize the document tax map for that selection. Require select permission on each distinct resulting template before returning the row map.

**Conditions**

- Skip empty pairs, processed row keys and keys without a supplied template.
- Reject a nonstring item code.
- Resolve each cached item's template from company, category, keyed base net rate and template then serialize the document tax map for that selection.
- Require select permission on each distinct resulting template before returning the row map.

**Steps**

1. Parse the document and item pairs. Read the optional rate and template mappings, treating omitted mappings as empty.
2. Skip empty pairs, processed row keys and keys without a supplied template.
3. Reject a nonstring item code.
4. Resolve each cached item's template from company, category, keyed base net rate and template then serialize the document tax map for that selection.
5. Require select permission on each distinct resulting template before returning the row map.

**Refused when**

- Reject a nonstring item code.
- Require select permission on each distinct resulting template before returning the row map. If access is missing, deny the operation with a permission error.

**Edge cases**

- Read the optional rate and template mappings, treating omitted mappings as empty.
- Skip empty pairs, processed row keys and keys without a supplied template.

**Evidence** [get_item_details.py L916–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L916-L958) `get_item_tax_info`

---

<a id="e-stk-item-237"></a>

### E-STK-ITEM-237 · Tax hierarchy

`defaulting` · trigger `api:erpnext.stock.get_item_details.get_item_tax_template` · applies to all transactions · confidence high

Without an item require a nonempty string code to load it. Try item taxes then cached item groups from immediate group up to root until a template is found. With truthy output, child type and selection merge linked field fetch values. Return no template if nothing qualifies.

**Conditions**

- Without an item require a nonempty string code to load it.
- Return no template if nothing qualifies.
- With truthy output, child type and selection merge linked field fetch values.

**Steps**

1. Without an item require a nonempty string code to load it.
2. Try item taxes then cached item groups from immediate group up to root until a template is found.
3. With truthy output, child type and selection merge linked field fetch values.
4. Return no template if nothing qualifies.

**Refused when**

- Without an item require a nonempty string code to load it.

**Edge cases**

- Return no template if nothing qualifies.

**Evidence** [get_item_details.py L963–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L963-L997) `get_item_tax_template`; [get_item_details.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1000-L1008) `_get_item_tax_template_from_item_group`

**Tests cited** `TestItem.test_item_tax_template`, `TestItem.test_item_follows_item_group_tax_changes`

---

<a id="e-stk-item-238"></a>

### E-STK-ITEM-238 · Tax category choice

`defaulting` · trigger `called-by:_get_item_tax_template` · applies to all transactions · confidence high

After eligibility and priority filtering compare categories as strings. Validation mode returns all matching template names. Otherwise preserve the input template if among category matches or, only when there are none, among any retained taxes. Else choose first category match. Write selection to output and return it, or return null without a match.

**Conditions**

- After eligibility and priority filtering compare categories as strings.
- Otherwise preserve the input template if among category matches or, only when there are none, among any retained taxes.
- Write selection to output and return it, or return null without a match.

**Steps**

1. After eligibility and priority filtering compare categories as strings.
2. Validation mode returns all matching template names.
3. Otherwise preserve the input template if among category matches or, only when there are none, among any retained taxes.
4. Else choose first category match.
5. Write selection to output and return it, or return null without a match.

**Edge cases**

- Validation mode returns all matching template names.
- Otherwise preserve the input template if among category matches or, only when there are none, among any retained taxes.
- Write selection to output and return it, or return null without a match.

**Evidence** [get_item_details.py L1012–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1012-L1047) `_get_item_tax_template`

---

<a id="e-stk-item-239"></a>

### E-STK-ITEM-239 · Tax eligibility

`validation` · trigger `called-by:_get_item_tax_template` · applies to all transactions · confidence high

Use bill date then posting date then transaction date for comparison. Keep enabled templates for the exact company whose start is no later than that date, treating missing start as earliest possible. Zero floating maximum bypasses both bounds. Otherwise require floating base net rate inclusively between floating minimum and maximum.

**Conditions**

- Use bill date then posting date then transaction date for comparison.
- Keep enabled templates for the exact company whose start is no later than that date, treating missing start as earliest possible.
- Otherwise require floating base net rate inclusively between floating minimum and maximum.

**Steps**

1. Use bill date then posting date then transaction date for comparison.
2. Keep enabled templates for the exact company whose start is no later than that date, treating missing start as earliest possible.
3. Zero floating maximum bypasses both bounds.
4. Otherwise require floating base net rate inclusively between floating minimum and maximum.

**Edge cases**

- Keep enabled templates for the exact company whose start is no later than that date, treating missing start as earliest possible.
- Zero floating maximum bypasses both bounds.
- Otherwise require floating base net rate inclusively between floating minimum and maximum.

**Evidence** [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`; [get_item_details.py L1089–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1089-L1103) `is_within_valid_range`

---

<a id="e-stk-item-240"></a>

### E-STK-ITEM-240 · Tax priority

`calculation` · trigger `called-by:_get_item_tax_template` · applies to all transactions · confidence high

Sort eligible rows descending by start date then whether floating maximum is positive, treating missing start as earliest. Within parent type, parent and text category retain all rows tied at best priority in stable order.

**Conditions**

- Sort eligible rows descending by start date then whether floating maximum is positive, treating missing start as earliest.

**Edge cases**

- Sort eligible rows descending by start date then whether floating maximum is positive, treating missing start as earliest.

**Formula**

Priority = ordered pair of effective start and positive ceiling indicator.

**Evidence** [get_item_details.py L1068–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1077) `get_latest_item_taxes`; [get_item_details.py L1080–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1080-L1081) `get_item_tax_priority`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`

---
