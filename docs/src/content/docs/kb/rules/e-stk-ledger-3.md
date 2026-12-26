---
title: "E-STK-LEDGER: rules 241 to 360"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-241"></a>

### E-STK-LEDGER-241 · Coordinate backdated changes

`state` · trigger `called-by:mark_stock_closing_outdated` · applies to Stock Ledger Entry · confidence high

Use first-row company or its warehouse company. With no posting dates do nothing. Otherwise use the earliest supplied date, locking the company when coordination is indicated and always requesting invalidation from that date. Coordinate when a submitted company closing in Queued, In Progress or Completed ends on or after that date. Lock the company for update in this case. Mark only lockable submitted Completed matches Outdated, skipping locked records.

**Conditions**

- Only the lock depends on a coordinating closing.

**Evidence** [stock_ledger.py L154–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L154-L172) `mark_stock_closing_outdated`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_closing_entry.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L66-L75) `has_closing_entry_to_coordinate`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`

**Tests cited** `TestStockClosingEntryDates.test_backdated_entry_outdates_open_closing_for_reports`, `TestStockClosingEntryDates.test_posting_into_an_open_closing_takes_the_company_lock`, `TestStockClosingEntryDates.test_posting_into_a_completed_closing_takes_the_company_lock`

---

<a id="e-stk-ledger-242"></a>

### E-STK-LEDGER-242 · Find the standard cost boundary

`defaulting` · trigger `called-by:get_standard_cost_boundary` · applies to Stock Ledger Entry · confidence high

Only Standard Cost with a submitted company and item cost has a boundary. Choose the greatest effective date and use its datetime unless a linked revaluation exists. Then use the reconciliation’s combined posting date and time and retain its creation instant. There is no creation tie-break among equal effective dates and no requirement that the effective date be in the past.

**Conditions**

- Missing cost or another method returns no boundary.

**Evidence** [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`

---

<a id="e-stk-ledger-243"></a>

### E-STK-LEDGER-243 · Block movements before standard revaluation

`validation` · trigger `called-by:validate_standard_cost_posting_date` · applies to Stock Ledger Entry · confidence high

Cache the boundary per item and company. Skip rows missing item, company or date, missing boundaries and voucher numbers equal to the revaluation reference. Reject earlier combined timestamps. At equality only a cancellation with boundary creation can conflict, when an active original matching type, number and detail has strictly earlier creation.

**Conditions**

- An equal instant with missing original creation passes.

**Refused when**

- Identify item, posting date, latest standard cost and effective date and require posting after revaluation.

**Evidence** [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`

---

<a id="e-stk-ledger-244"></a>

### E-STK-LEDGER-244 · Prepare a voucher batch

`state` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

Do nothing for empty input. Check frozen closings, mark closings stale and validate standard cost dates. Use the first cancellation flag for the entire batch. For cancellation validate first then mark the original voucher cancelled. Invalidate the future-entry cache and probe future entries with first-row type, number, date and time and the whole batch. Negative permission, landed cost and dimension deferral default off. The future probe caches matching active pair counts under [E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417).

**Conditions**

- A nonempty batch is required. The first row determines voucher identity and cancellation for all rows.
- Cancellation must pass validation before marking originals inactive.

**Steps**

1. Check the closing restriction, coordinate invalidation and validate the standard cost boundary.
2. On cancellation validate eligibility before marking active originals cancelled.
3. Clear the voucher cache and probe for future entries using the whole batch.

**Evidence** [stock_ledger.py L260–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L260-L287) `make_sl_entries`; [stock_ledger.py L390–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L390-L398) `get_args_for_future_sle`

**Tests cited** `TestStockLedgerEntry.test_repost_decision_ignores_stale_future_sle_result`

---

<a id="e-stk-ledger-245"></a>

### E-STK-LEDGER-245 · Reverse movement signs and rates

`posting` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

Mark active original voucher rows cancelled with current modification time and user. For each cancellation negate movement. If the resulting issue lacks outgoing rate or receipt lacks incoming rate recover that side from the newest matching item and detail for the voucher, clearing the opposite side. Retain supplied rates otherwise. The lookup is by descending creation only, without warehouse or cancellation filtering. An already populated rate on the applicable side also preserves the opposite rate.

**Conditions**

- The recovery branch requires nonzero reversed movement and a falsy applicable rate.

**Formula**

Recovered rate = abs(`stock_value_difference` / `actual_qty`) for nonzero quantity, otherwise zero, also zero without a match.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Reversed issues | Reversed receipts | Negated signed quantity and recovered movement rate | Mark originals inactive and process opposite quantities. |

**Evidence** [stock_ledger.py L289–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L289-L306) `make_sl_entries`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L260–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L260-L287) `make_sl_entries`; [stock_ledger.py L390–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L390-L398) `get_args_for_future_sle`

**Tests cited** `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`

---

<a id="e-stk-ledger-246"></a>

### E-STK-LEDGER-246 · Apply one movement

`posting` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

Skip zero movements except Stock Reconciliation. Submit each entry deferring future dimension checks and reconstruct the timestamp. For reconciliation preserve the supplied previous balance. For a stock item resolve a bin, read reserved stock, replay the voucher then update bin quantities. Otherwise notify that the item is ignored. Finally dispatch dimension validation with the caller’s deferral choice and invalidate the voucher’s future cache.

**Conditions**

- The movement is nonzero or the source is Stock Reconciliation.
- Only stock items reach bin maintenance. Only reconciliations carry the previous balance override.
- The caller can defer the final grouped dimension check.

**Steps**

1. Skip ineligible zero movements and submit the remaining entries with future dimension checks deferred.
2. Rebuild the timestamp and preserve the prior reconciliation quantity when applicable.
3. For stock items resolve the bin, read reserved units, replay the voucher and update bin commitments.
4. Apply the caller’s dimension deferral choice and clear the voucher lookup cache.

**Edge cases**

- An item outside stock control produces a notice and skips bin processing. The loop continues.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Positive movements | Negative movements | Signed actual quantity with reconciliation balance context | Cancellation is forwarded to current replay. |

**Evidence** [stock_ledger.py L306–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L306-L335) `make_sl_entries`; [stock_ledger.py L289–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L289-L306) `make_sl_entries`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L260–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L260-L287) `make_sl_entries`; [stock_ledger.py L390–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L390-L398) `get_args_for_future_sle`

**Tests cited** `TestStockLedgerEntry.test_same_time_entries_keep_bin_value_without_repost`

---

<a id="e-stk-ledger-247"></a>

### E-STK-LEDGER-247 · Defer dimension checks by voucher

`state` · trigger `called-by:validate_future_dimension_balances` · applies to Stock Ledger Entry · confidence high

With submitted rows append the whole list to a request-local map under the first voucher’s type and number. Unless defer is true immediately pop that entire group and validate each document’s future dimension balance. Empty input changes nothing.

**Conditions**

- A deferred group waits for an explicit drain.

**Evidence** [stock_ledger.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L338-L345) `validate_future_dimension_balances`; [stock_ledger.py L348–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L348-L350) `run_pending_dimension_checks`; [stock_ledger.py L353–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L353-L357) `get_pending_dimension_checks`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-248"></a>

### E-STK-LEDGER-248 · Replay a current voucher

`state` · trigger `called-by:repost_current_voucher` · applies to Stock Ledger Entry · confidence high

For nonzero movement or Stock Reconciliation default missing posting date to today. Unless this is a landed-cost cancellation, value the current entry using pair, date, time, voucher, entry name, creation, reservations and cancellation controls. Then shift future quantities even for a landed-cost cancellation. The landed-cost bypass tests the row cancellation marker, whereas the replay receives the separate batch cancellation argument. The shift receives the caller’s negative-stock choice.

**Conditions**

- The shift requires a movement or reconciliation. The replay exemption requires both cancellation and landed cost.

**Evidence** [stock_ledger.py L360–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L360-L387) `repost_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_update_qty_in_future_sle_shifts_same_timestamp_later_entry`, `TestStockLedgerEntry.test_cancel_shifts_same_timestamp_delivery_notes`

---

<a id="e-stk-ledger-249"></a>

### E-STK-LEDGER-249 · Cancel around open replay

`validation` · trigger `called-by:validate_cancellation` · applies to Stock Ledger Entry · confidence high

For a cancellation look up one submitted repost matching first voucher type and number with recreation disabled. For Queued change status in memory to Skipped then cancel ignoring permissions. Other states except In Progress do nothing. There is no explicit order or accounting-only restriction on the single request lookup. Cancelling also clears its progress attachments under [E-STK-LEDGER-109](/kb/rules/e-stk-ledger-1/#e-stk-ledger-109).

**Conditions**

- The first row requests cancellation and a matching request exists.

**Refused when**

- If the matching repost is In Progress, block cancellation and explain that the original submission is still being processed.

**Evidence** [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`

**Tests cited** `TestStockLedgerEntry.test_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_fifo_transfer_after_cancel_with_pending_repost`

---

<a id="e-stk-ledger-250"></a>

### E-STK-LEDGER-250 · Submit the ledger record

`posting` · trigger `called-by:make_entry` · applies to Stock Ledger Entry · confidence high

Set the stock ledger document type, bypass permissions, pass future dimension deferral, negative stock and landed cost flags and submit. Only for Stock Reconciliation with supplied `creation_time` overwrite creation after submission. Return the record.

**Conditions**

- The option flags default false.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receipt | Issue | Voucher-supplied quantity and valuation inputs | The submitted arguments carry cancellation state. |

**Evidence** [stock_ledger.py L438–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L438-L453) `make_entry`; [stock_ledger.py L289–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L289-L306) `make_sl_entries`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L260–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L260-L287) `make_sl_entries`; [stock_ledger.py L390–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L390-L398) `get_args_for_future_sle`

---

<a id="e-stk-ledger-251"></a>

### E-STK-LEDGER-251 · Restore future replay

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Resolve a missing or empty work list from saved request JSON then matching voucher rows before loading a referenced checkpoint. Restore affected transactions or an empty set and cursors and coverage or empty maps. Return when no work remains. Merge only multirow Item and Warehouse requests. Use their saved pending list even if empty or default to all but the first row, otherwise use no pending pairs. Start at the saved index or zero.

**Conditions**

- A checkpoint requires a request with a file. The voucher fallback requires both identifiers and no resolved work.

**Refused when**

- Refuse missing files and request restart to avoid omitting accounting transactions.
- Refuse corrupt compressed or JSON data and require restart for the same reason.

**Evidence** [stock_ledger.py L456–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L456-L486) `repost_future_sle`; [stock_ledger.py L524–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L524-L526) `is_merged_repost`; [stock_ledger.py L529–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L529-L533) `get_pending_item_wh`; [stock_ledger.py L827–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L827-L829) `get_current_index`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [stock_ledger.py L745–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L745-L752) `get_affected_transactions`; [stock_ledger.py L755–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L755-L762) `get_item_wh_wise_last_posted_sle_from_reposting_data`; [stock_ledger.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L765-L774) `get_item_wh_reposted_till_from_reposting_data`; [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`

**Tests cited** `TestRepostItemValuation.test_resumed_repost_keeps_its_first_start_time`, `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`, `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`

---

<a id="e-stk-ledger-252"></a>

### E-STK-LEDGER-252 · Advance replay progress

`state` · trigger `called-by:repost_future_sle` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Validate each current pair and run valuation with date, time, creation, index, full work list, request, restored transactions, cursors, coverage, pending pairs and caller rate and stock flags. Advance one index or finish the whole list for merged work. Clear resume cursors, union affected transactions, take new coverage, skip covered dependent work and checkpoint. Forward landed cost independently. Require non-null, nonempty item, warehouse, date and time. Each final pass checkpoint saves empty cursors and pending work, retaining the original start.

**Conditions**

- Repeat while the index is below list length.

**Steps**

1. Validate the current coordinates and pass the work list and restored history into valuation.
2. Advance the index for a single pair or consume the entire merged list.
3. Discard resume cursors, combine affected transactions, retain coverage and retire covered dependants before saving progress.

**Refused when**

- Identify the first missing field as required for replay.

**Evidence** [stock_ledger.py L487–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L487-L521) `repost_future_sle`; [stock_ledger.py L717–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L717-L721) `validate_item_warehouse`; [stock_ledger.py L608–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L608-L654) `update_args_in_repost_item_valuation`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestRepostItemValuation.test_pending_item_wh_is_reposted_in_the_same_pass`, `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`

---

<a id="e-stk-ledger-253"></a>

### E-STK-LEDGER-253 · Retire covered dependent requests

`state` · trigger `called-by:skip_reposts_covered_by_dependant_repost` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

For each dated dependent pair of a request mark other submitted Queued pair requests Skipped when posting at or after the dependent start and created by the original run start. Where coverage has an end additionally require `skip_unchanged_entries` equal to 1 and posting strictly before the end. Leave transaction requests and earlier or newly created work alone.

**Conditions**

- Both a request and dated dependent work are required.

**Evidence** [stock_ledger.py L536–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L536-L575) `skip_reposts_covered_by_dependant_repost`; [stock_ledger.py L578–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L578-L581) `get_reposted_till_condition`

**Tests cited** `TestRepostItemValuation.test_dependant_repost_keeps_requests_queued_after_start`, `TestRepostItemValuation.test_skip_later_repost_covered_by_manufacture_dependant`, `TestRepostItemValuation.test_repost_covering_earlier_date_is_not_skipped`

---

<a id="e-stk-ledger-254"></a>

### E-STK-LEDGER-254 · Bound worker-local memory

`automation` · trigger `called-by:release_reposting_memory` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Remove document-cache keys from the local dictionary when present. If the message log exceeds 50 retain only the newest 50 so failure reporting still has context. Run garbage collection.

**Conditions**

- Remove a cache entry only when present and truncate the message history only above 50 entries.

**Evidence** [stock_ledger.py L584–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L584-L605) `release_reposting_memory`; [stock_ledger.py L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L65-L65) `<module>`

---

<a id="e-stk-ledger-255"></a>

### E-STK-LEDGER-255 · Checkpoint replay progress

`state` · trigger `called-by:update_args_in_repost_item_valuation` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Write affected transactions, last entries and bounds keyed by stringified pairs, pending list and original start to the checkpoint. Persist index, JSON item list, list length and file link together. Commit outside tests before broadcasting the request name, index and total to its progress channel. The writer assumes a request object. The progress event is `item_reposting_progress` scoped by request type and name.

**Conditions**

- Missing cursor and bound maps become empty maps and missing pending work becomes an empty list.

**Steps**

1. Encode the remaining work, dependent transactions, cursors, coverage and starting instant in the checkpoint.
2. Persist the request index, list, total and file reference as a unit.
3. Commit outside tests before publishing progress.

**Evidence** [stock_ledger.py L608–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L608-L654) `update_args_in_repost_item_valuation`

**Tests cited** `TestRepostItemValuation.test_queue_progress_serialization`, `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`, `TestRepostItemValuation.test_rolled_back_checkpoint_keeps_the_saved_reposting_data`

---

<a id="e-stk-ledger-256"></a>

### E-STK-LEDGER-256 · Rotate durable checkpoints

`state` · trigger `called-by:get_spare_reposting_file_name` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Add a fresh generated checkpoint identifier, serialize JSON, encode and gzip. Find at most one attachment for this request and field excluding the current URL when set. Create when absent or delete and recreate a spare using the S3 attachment URL marker. Otherwise overwrite the spare in binary mode, flush and synchronize to disk before returning its URL.

**Conditions**

- The referenced file is excluded from reuse.

**Steps**

1. Generate a new checkpoint identifier and compress the serialized state.
2. Search for a spare attachment while protecting the currently referenced file.
3. Create a file if needed, replace a remote spare or overwrite and synchronize a local spare. Return the resulting URL.

**Evidence** [stock_ledger.py L657–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L657-L674) `get_spare_reposting_file_name`; [stock_ledger.py L677–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L677-L696) `write_reposting_data_file`

**Tests cited** `TestRepostItemValuation.test_clear_attachment_skips_referenced_data_file`, `TestRepostItemValuation.test_rolled_back_checkpoint_keeps_the_saved_reposting_data`

---

<a id="e-stk-ledger-257"></a>

### E-STK-LEDGER-257 · Create a private checkpoint

`integration` · trigger `called-by:create_file` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Save compressed content in a private File attached to the request’s `reposting_data_file` field ignoring permissions. Form the gzip JSON filename from scrubbed type and name joined by a hyphen. Return the URL.

**Evidence** [stock_ledger.py L699–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L699-L714) `create_file`

**Tests cited** `TestRepostItemValuation.test_reposting_data_file_is_read_as_bytes`

---

<a id="e-stk-ledger-258"></a>

### E-STK-LEDGER-258 · Require complete replay coordinates

`validation` · trigger `called-by:validate_item_warehouse` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Check item, warehouse, posting date and posting time in order. Only null and the empty string count as missing.

**Conditions**

- Any missing coordinate stops processing.

**Refused when**

- Identify the first missing field as required for replay.

**Evidence** [stock_ledger.py L717–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L717-L721) `validate_item_warehouse`

---

<a id="e-stk-ledger-259"></a>

### E-STK-LEDGER-259 · Select replay roots

`integration` · trigger `called-by:get_items_to_be_repost` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Prefer a nonempty supplied checkpoint work list, then decode the request’s saved list. If empty with both voucher identifiers present, group all matching ledger rows by pair and request posting date, time, timestamp and creation ordered by creation ascending. Otherwise return an empty list.

**Conditions**

- There is no cancellation restriction on the grouped query.

**Porting notes**

- The query selects nongrouped timestamps without an aggregate.

**Evidence** [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`

**Tests cited** `TestRepostItemValuation.test_create_repost_entry_for_cancelled_document`

---

<a id="e-stk-ledger-260"></a>

### E-STK-LEDGER-260 · Restore replay collections

`integration` · trigger `called-by:get_affected_transactions` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

If supplied data is falsy and a request file exists, load it. Convert affected transactions to a set of tuples, keep cursor keys in the saved mapping and safely evaluate serialized coverage keys back into pairs. Return empty collections for missing members.

**Conditions**

- Missing files are read only when a reference is present.

**Evidence** [stock_ledger.py L745–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L745-L752) `get_affected_transactions`; [stock_ledger.py L755–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L755-L762) `get_item_wh_wise_last_posted_sle_from_reposting_data`; [stock_ledger.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L765-L774) `get_item_wh_reposted_till_from_reposting_data`

**Tests cited** `TestRepostItemValuation.test_queue_progress_serialization`

---

<a id="e-stk-ledger-261"></a>

### E-STK-LEDGER-261 · Require readable progress

`validation` · trigger `called-by:get_reposting_data` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Locate a File by URL and progress field. Read undecoded bytes, encoding text as UTF-8 if necessary. Decompress gzip, decode UTF-8, parse JSON and apply framework JSON parsing.

**Conditions**

- A referenced checkpoint must exist and decode successfully.

**Refused when**

- Refuse missing files and request restart to avoid omitting accounting transactions.
- Refuse corrupt compressed or JSON data and require restart for the same reason.

**Evidence** [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`

**Tests cited** `TestRepostItemValuation.test_missing_or_corrupt_reposting_data_file_fails_loudly`, `TestRepostItemValuation.test_reposting_data_file_is_read_as_bytes`

---

<a id="e-stk-ledger-262"></a>

### E-STK-LEDGER-262 · Preserve accounting replay order

`state` · trigger `called-by:get_saved_gl_reposting_vouchers` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Return an empty voucher list without a request, file or stored list. Otherwise restore ordered voucher tuples. When saving replace the voucher list in existing checkpoint data or a fresh mapping, write a new checkpoint and persist its link.

**Conditions**

- The save path preserves other existing checkpoint fields.

**Evidence** [stock_ledger.py L812–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L812-L817) `get_saved_gl_reposting_vouchers`; [stock_ledger.py L820–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L820-L824) `save_gl_reposting_vouchers`

**Tests cited** `TestRepostItemValuation.test_gl_repost_progress`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`

---

<a id="e-stk-ledger-263"></a>

### E-STK-LEDGER-263 · Initialize valuation context

`state` · trigger `called-by:update_entries_after.__init__` · applies to Stock Ledger Entry · confidence high

Default the work index to zero, verbose reporting on, zero permission and landed cost off and forced negative permission unspecified. Copy a truthy entry identifier to name and derive company from the cached warehouse. Read integer float precision or two, ledger stock value precision and current item settings. A truthy override permits negative stock, otherwise use global or item policy even for explicit false. Reuse a nonempty affected transaction set or create a new set and initialize the run’s caches, exceptions and dependency collections. Seed history unless cancelled or resuming a request with nonempty cursors, then build.

**Conditions**

- Only a truthy entry identifier replaces name. Falsy request and work-list arguments become absent.
- A cancellation or the combination of a request and populated resume cursors suppresses initial seeding.

**Settings**

- Database `float_precision` falls back to 2. Resolve currency precision from the ledger `stock_value` field under [E-STK-LEDGER-425](/kb/rules/e-stk-ledger-4/#e-stk-ledger-425).

**Evidence** [stock_ledger.py L861–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L861-L904) `update_entries_after.__init__`; [stock_ledger.py L937–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L937-L941) `update_entries_after.set_precision`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-264"></a>

### E-STK-LEDGER-264 · Follow each dependent item’s policy

`defaulting` · trigger `called-by:update_entries_after.set_item_settings` · applies to Stock Ledger Entry · confidence high

Resolve valuation method for the current item and run company, read whether serial pricing is disabled and allow negative stock if the caller forces it or item policy allows it. A false override does not force prohibition. Use the item method or the supplied company’s method. Only with no company does a missing item method fall through to Stock Settings then FIFO. Skip tracking prices for serial items without serial-wise valuation. Negative policy accepts either global permission or a nonzero integer item flag.

**Conditions**

- The item policy is consulted when the override is falsy.

**Evidence** [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

**Tests cited** `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`

---

<a id="e-stk-ledger-265"></a>

### E-STK-LEDGER-265 · Snapshot reserved stock

`calculation` · trigger `called-by:update_entries_after.get_reserved_stock` · applies to Stock Ledger Entry · confidence high

Cache one amount per pair. Include submitted reservation rows created by the combined run posting instant. Subtract delivered, transferred and consumed totals from reserved quantity, converting the result to float or zero.

**Conditions**

- A cached pair skips the query.

**Formula**

Available reservation = sum(`reserved_qty`) − sum(`delivered_qty`) − sum(`transferred_qty`) − sum(`consumed_qty`).

**Evidence** [stock_ledger.py L914–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L914-L935) `update_entries_after.get_reserved_stock`

---

<a id="e-stk-ledger-266"></a>

### E-STK-LEDGER-266 · Seed prior warehouse amounts

`defaulting` · trigger `called-by:update_entries_after.initialize_previous_data` · applies to Stock Ledger Entry · confidence high

Ensure warehouse state exists and stop when pending ledger work is already populated. Otherwise look up the preceding entry of the current voucher and cache a found entry by pair. Seed floating balance, rate and value, previous value or zero, decoded queue or empty list and zero change. For the lookup lock the latest active matching pair row by descending posting instant then creation strictly before the anchor. Include earlier creations at the same instant only with both creation and a ledger identifier outside cancellation. Store the selected row or empty mapping on warehouse state. Missing amounts convert to zero.

**Conditions**

- The seed runs only before ledger work is populated.

**Evidence** [stock_ledger.py L943–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L943-L984) `update_entries_after.initialize_previous_data`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`

---

<a id="e-stk-ledger-267"></a>

### E-STK-LEDGER-267 · Choose current or forward processing

`state` · trigger `called-by:update_entries_after.build` · applies to Stock Ledger Entry · confidence high

For an entry identifier process its current timestamp and update the bin only without future movements. Otherwise restore and sort cursors, initialize forward replay, process ledgers, refresh the bin, reset voucher progress and persist replay data. Raise accumulated exceptions after either path. Forward processing also performs this final progress update with no counts, setting both voucher counters to zero when a request exists. Use the unlocked future probe under [E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417) and the projection-aware update and empty-bin reset under [E-STK-LEDGER-329](/kb/rules/e-stk-ledger-3/#e-stk-ledger-329). The progress write is skipped without a request.

**Conditions**

- An entry identifier selects the current path.

**Steps**

1. Use the entry identifier to select current voucher processing or forward replay.
2. Refresh a current bin only when there is no later work. For a forward pass restore the cursors, process the queue, refresh the bin and persist progress.
3. Raise any collected shortages after processing.

**Evidence** [stock_ledger.py L986–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L986-L1003) `update_entries_after.build`; [stock_ledger.py L1361–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1361-L1370) `update_entries_after.update_data_in_repost`; [stock_ledger.py L2697–2707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2697-L2707) `update_entries_after.update_bin_data`; [stock_ledger.py L2709–2723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2709-L2723) `update_entries_after.update_bin`; [stock_ledger.py L2725–2740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2725-L2740) `update_entries_after.reset_bin_without_stock_ledger_entries`

**Tests cited** `TestStockLedgerEntry.test_same_time_entries_keep_bin_value_without_repost`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-268"></a>

### E-STK-LEDGER-268 · Initialize forward cursors

`defaulting` · trigger `called-by:update_entries_after.initialize_reposting` · applies to Stock Ledger Entry · confidence high

Restore serialized pair keys and cursor mappings if present or seed the initial pair with date, time, combined timestamp and creation. Sort pending work by posting instant. Reset queue, batch, seen sets, balances and lookup caches while copying coverage. Enable unchanged-entry skipping only when the request sets it. Resume points retain the supplied timestamp or combine date and time.

**Conditions**

- Saved cursors replace the initial pair.

**Settings**

- Request `skip_unchanged_entries` enables early stopping.

**Evidence** [stock_ledger.py L1005–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1005-L1023) `update_entries_after.initialize_reposting`; [stock_ledger.py L1025–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1025-L1044) `update_entries_after.get_item_wh_wise_last_posted_sle`; [stock_ledger.py L832–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L832-L843) `get_resume_point`

**Tests cited** `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`

---

<a id="e-stk-ledger-269"></a>

### E-STK-LEDGER-269 · Drain eligible queued rows

`state` · trigger `called-by:update_entries_after._get_future_entries_to_repost` · applies to Stock Ledger Entry · confidence high

Register starting pairs, mark their starts and enqueue future entries. While either queue has work, start due pending pairs and pop the earliest ledger identity if available. Record its pair and skip already processed names or paused rows. Count other attempts before loading details. Log and skip rows no longer active.

**Conditions**

- Missing rows never reach valuation.

**Steps**

1. Enqueue the starting pairs and introduce pending pairs as their timestamps become due.
2. Remove the earliest queued identity, skipping duplicates and paused rows.
3. Count eligible attempts before loading details and log rows that became inactive.

**Evidence** [stock_ledger.py L1046–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1046-L1056) `update_entries_after._get_future_entries_to_repost`; [stock_ledger.py L1058–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1058-L1084) `update_entries_after.repost_stock_ledgers`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestRepostItemValuation.test_pending_item_wh_is_reposted_in_the_same_pass`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-270"></a>

### E-STK-LEDGER-270 · Process and checkpoint queued rows

`state` · trigger `called-by:update_entries_after.repost_stock_ledgers` · applies to Stock Ledger Entry · confidence high

Prepare the pair and snapshot quantity, valuation rate, value and queue before replaying the entry. Mark the name processed. When a dependent detail exists include its entries and update the cursor. Pause settled pairs. Checkpoint with remaining queue length and attempt count at multiples of 2000. The ordinary replay call already updates the cursor. A dependent expansion updates it again after queue growth. Inactive attempts count but bypass this checkpoint test.

**Conditions**

- The queue returned an active entry with full details.
- A dependent detail triggers expansion. A settled balance triggers a pause.
- The checkpoint interval is 2000 attempts.

**Steps**

1. Prepare the running balance and retain a copy of the recorded position.
2. Replay the entry, mark it processed and expand linked details and cursor state when present.
3. Pause the pair if settled and checkpoint at the attempt interval.

**Evidence** [stock_ledger.py L1085–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1085-L1101) `update_entries_after.repost_stock_ledgers`; [stock_ledger.py L79–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L79-L79) `<module>`; [stock_ledger.py L1341–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1341-L1346) `update_entries_after.repost_stock_ledger_entry`; [stock_ledger.py L1348–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1348-L1353) `update_entries_after.update_item_wh_wise_last_posted_sle`; [stock_ledger.py L1355–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1355-L1359) `update_entries_after.reset_vouchers_and_idx`; [stock_ledger.py L1071–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1071-L1084) `update_entries_after.repost_stock_ledgers`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_fifo_dependent_consumption`

---

<a id="e-stk-ledger-271"></a>

### E-STK-LEDGER-271 · Resume paused pairs

`state` · trigger `called-by:update_entries_after.prepare_item_wh_for_entry` · applies to Stock Ledger Entry · confidence high

Track the maximum requested walk start per pair. A new start earlier than a pause pulls the resume timestamp and cursor back to that start. Skip queued entries strictly before the resume timestamp. When processing resumes remove the pause and reload the predecessor with entry identifier. For an unseen unpaused pair load it without that added identifier.

**Conditions**

- A pair with cached prior state and no pause keeps that state.

**Evidence** [stock_ledger.py L1103–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1103-L1110) `update_entries_after.prepare_item_wh_for_entry`; [stock_ledger.py L1112–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1112-L1125) `update_entries_after.mark_walk_start`; [stock_ledger.py L1127–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1127-L1129) `update_entries_after.is_paused`

**Tests cited** `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`

---

<a id="e-stk-ledger-272"></a>

### E-STK-LEDGER-272 · Decide when replay settles

`validation` · trigger `called-by:update_entries_after.is_settled` · applies to Stock Ledger Entry · confidence high

Record the latest reset timestamp even when skipping is disabled. Never settle without the skip option or at or before the recorded walk start, defaulting that start to the current instant. Later resets settle immediately. Other rows require a matching saved balance and no ledger shift.

**Conditions**

- The request permits skipping unchanged entries and the movement is strictly after the walk start.
- A qualifying reset suffices. Other movements require equality of saved and recalculated balances and absence of a shift.

**Evidence** [stock_ledger.py L1131–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1131-L1148) `update_entries_after.is_settled`

---

<a id="e-stk-ledger-273"></a>

### E-STK-LEDGER-273 · Identify balance-reset reconciliations

`validation` · trigger `called-by:update_entries_after.is_balance_reset` · applies to Stock Ledger Entry · confidence high

Exclude other voucher types, adjustment rows, batch tracking, direct batches, inline serials and populated inventory dimensions. A remaining nonserial reconciliation resets the balance. A serial one requires disabled individual pricing and must not be a bundled detail whose full-count switch is off.

**Conditions**

- A bundled row with falsy `reconcile_all_serial_batch` is a specific count.

**Evidence** [stock_ledger.py L1150–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1150-L1160) `update_entries_after.is_balance_reset`; [stock_ledger.py L1163–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1163-L1167) `update_entries_after.is_specific_serial_batch_count`

---

<a id="e-stk-ledger-274"></a>

### E-STK-LEDGER-274 · Compare saved balances

`validation` · trigger `called-by:update_entries_after.has_saved_balance` · applies to Stock Ledger Entry · confidence high

Do not match inline serials, individually priced tracked items or pairs without running state. Compare current and saved tuples of quantity at float precision, value at currency precision, rate and each ordered queue component at 9 places. Treat absent queues as empty and parse text queues as JSON. Two invalid queue strings therefore compare equal because both conversions return null. Precision rounding follows [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422).

**Conditions**

- Inline serial data or missing running state prevents comparison.
- Tracking flags block comparison unless tracking valuation is skipped.
- Quantity, value, rate and all ordered lot values must agree at their respective precisions.

**Edge cases**

- An invalid queue string yields a null comparison tuple.

**Evidence** [stock_ledger.py L1169–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1169-L1179) `update_entries_after.has_saved_balance`; [stock_ledger.py L1181–1194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1181-L1194) `update_entries_after.get_comparable_balance`; [stock_ledger.py L80–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L80-L80) `<module>`; [stock_ledger.py L1131–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1131-L1148) `update_entries_after.is_settled`

---

<a id="e-stk-ledger-275"></a>

### E-STK-LEDGER-275 · Detect a shifted ledger

`validation` · trigger `called-by:update_entries_after.is_ledger_shifted` · applies to Stock Ledger Entry · confidence high

Cache matching work-list timestamps, combining date and time if needed, plus open repost times excluding this request. Ignore changes after the candidate. With no remaining change the ledger is unshifted. Otherwise it remains shifted unless a recorded reset strictly follows the latest remaining change. Open work includes submitted Queued, In Progress or Failed stock requests for the pair, including transaction matches joined through cancelled rows. See [E-STK-LEDGER-339](/kb/rules/e-stk-ledger-3/#e-stk-ledger-339).

**Conditions**

- A reset at the same instant does not clear the shift.

**Evidence** [stock_ledger.py L1196–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1196-L1202) `update_entries_after.is_ledger_shifted`; [stock_ledger.py L1204–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1204-L1215) `update_entries_after.get_change_datetimes`; [stock_ledger.py L3004–3038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3004-L3038) `get_open_repost_datetimes`; [stock_ledger.py L81–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L81-L81) `<module>`

---

<a id="e-stk-ledger-276"></a>

### E-STK-LEDGER-276 · Pause until linked pricing resumes

`state` · trigger `called-by:update_entries_after.pause_item_wh` · applies to Stock Ledger Entry · confidence high

Cache each pair’s next linked-rate search by posting and creation position. Reuse from the search origin up to but excluding the next hit, or indefinitely for a miss. Pause until the next hit timestamp or maximum datetime, drop running balance and retain the earliest coverage end. Store the next hit as resume cursor or remove the cursor on a miss. The next hit is the earliest active pair row strictly later by posting instant then creation with recalculation enabled on Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice or Subcontracting Receipt.

**Conditions**

- A position before the cache origin or reaching its hit requires a new search.

**Evidence** [stock_ledger.py L1217–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1217-L1232) `update_entries_after.pause_item_wh`; [stock_ledger.py L1234–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1234-L1249) `update_entries_after.get_next_linked_rate_entry`; [stock_ledger.py L2972–3001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2972-L3001) `get_next_linked_rate_entry`; [stock_ledger.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L82-L88) `<module>`

---

<a id="e-stk-ledger-277"></a>

### E-STK-LEDGER-277 · Introduce pending pairs in time order

`state` · trigger `called-by:update_entries_after.start_pending_item_wh` · applies to Stock Ledger Entry · confidence high

While ledger work is empty or the next pending timestamp is no later than the ledger head, remove a pending pair and register its start. Skip pairs already included. Otherwise enqueue their future rows and save the pending position before first processing. Clear the prefetched window if anything started.

**Conditions**

- Already dependent pairs are not enqueued twice.

**Evidence** [stock_ledger.py L1251–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1251-L1275) `update_entries_after.start_pending_item_wh`

**Tests cited** `TestRepostItemValuation.test_pending_item_wh_is_reposted_in_the_same_pass`, `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`, `TestRepostItemValuation.test_transfer_target_queued_before_the_transfer_is_reposted_once`

---

<a id="e-stk-ledger-278"></a>

### E-STK-LEDGER-278 · Bound replay reads

`integration` · trigger `called-by:update_entries_after.get_sle_to_repost` · applies to Stock Ledger Entry · confidence high

Sort roots by posting timestamp then creation. Queue only identity, pair and time fields from inclusive ascending future lookup without serial checking. Pop an already cached full row when present. Otherwise request the current name and eligible unseen unpaused rows from the next 500 minus one positions. Load only missing details, retain this window and return the requested row or null. The identity scan is unlocked. Full rows are read under update lock by name with cancellation excluded. The window has no backfill for filtered peek positions.

**Conditions**

- A cached hit bypasses the batch read.

**Evidence** [stock_ledger.py L1277–1295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1277-L1295) `update_entries_after.get_sle_to_repost`; [stock_ledger.py L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L60-L60) `<module>`; [stock_ledger.py L1297–1304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1297-L1304) `update_entries_after.sort_sles`; [stock_ledger.py L1404–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1404-L1410) `update_entries_after.get_future_entries_to_repost`; [stock_ledger.py L69–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L69-L77) `<module>`; [stock_ledger.py L2943–2957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2943-L2957) `get_sle_entries_by_names`; [stock_ledger.py L2960–2969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2960-L2969) `get_sle_by_voucher_detail_no`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-279"></a>

### E-STK-LEDGER-279 · Expand manufacturing dependencies

`integration` · trigger `called-by:update_entries_after.include_dependant_sle_in_reposting` · applies to Stock Ledger Entry · confidence high

For Manufacture or Repack Stock Entry follow active positive entries of the voucher with a different dependent detail reference. Otherwise follow the supplied dependent detail. Add secondary receipt outputs for Subcontracting Receipt. Mark each start and enqueue only new pairs. For new manufacturing dependencies retain the first posting timestamp or combined date and time for coverage. Expansion runs only for a populated dependent detail. The ordinary detail query requires an active ledger row with that detail and no further dependency, without a voucher filter. Secondary rows follow [E-STK-LEDGER-280](/kb/rules/e-stk-ledger-3/#e-stk-ledger-280).

**Conditions**

- Already registered pairs do not generate another walk.

**Evidence** [stock_ledger.py L1306–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1306-L1339) `update_entries_after.include_dependant_sle_in_reposting`; [stock_ledger.py L1412–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1412-L1433) `update_entries_after.get_incoming_sles_of_entry`; [stock_ledger.py L1091–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1091-L1095) `update_entries_after.repost_stock_ledgers`; [stock_ledger.py L2943–2957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2943-L2957) `get_sle_entries_by_names`; [stock_ledger.py L2960–2969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2960-L2969) `get_sle_by_voucher_detail_no`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_fifo_dependent_consumption`, `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`, `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`

---

<a id="e-stk-ledger-280"></a>

### E-STK-LEDGER-280 · Find secondary outputs

`integration` · trigger `called-by:update_entries_after.get_secondary_item_sles_of_receipt` · applies to Stock Ledger Entry · confidence high

Find Subcontracting Receipt Item rows of this voucher referencing the dependent detail. With none return empty. Otherwise return pair and timing fields for active ledger entries of the same voucher and those details.

**Conditions**

- Only matching secondary detail names qualify.

**Evidence** [stock_ledger.py L1436–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1436-L1454) `update_entries_after.get_secondary_item_sles_of_receipt`

---

<a id="e-stk-ledger-281"></a>

### E-STK-LEDGER-281 · Maintain replay cursors

`state` · trigger `called-by:update_entries_after.repost_stock_ledger_entry` · applies to Stock Ledger Entry · confidence high

Normalize mapping rows then process each entry. If ledger and pending queues are both empty clear the entire cursor map, otherwise replace this pair’s cursor. Resetting a pass also clears the pending ledger list, prefetched window and previous balances.

**Conditions**

- Only outstanding work needs resume cursors.

**Evidence** [stock_ledger.py L1341–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1341-L1346) `update_entries_after.repost_stock_ledger_entry`; [stock_ledger.py L1348–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1348-L1353) `update_entries_after.update_item_wh_wise_last_posted_sle`; [stock_ledger.py L1355–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1355-L1359) `update_entries_after.reset_vouchers_and_idx`

**Tests cited** `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`

---

<a id="e-stk-ledger-282"></a>

### E-STK-LEDGER-282 · Broadcast and commit replay counts

`state` · trigger `called-by:update_entries_after.update_data_in_repost` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Without a repost document do nothing. Otherwise save counts, checkpoint current work, affected transactions, cursors, pending pairs and coverage. Outside tests commit and discard prefetched rows whose locks were released. Release local memory and publish request-scoped progress. The checkpoint writer commits and publishes pair progress first. The outer method commits again outside tests and publishes voucher counts separately after cache cleanup.

**Conditions**

- The posted count defaults to zero for a falsy index.

**Steps**

1. Set request counts and persist replay state.
2. Outside tests commit and discard details whose locks were released.
3. Free local memory and announce progress to listeners for this request.

**Formula**

`total_vouchers` = integer remaining count + integer index.

**Evidence** [stock_ledger.py L1361–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1361-L1390) `update_entries_after.update_data_in_repost`; [stock_ledger.py L1392–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1392-L1402) `update_entries_after.publish_real_time_progress`; [stock_ledger.py L608–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L608-L654) `update_args_in_repost_item_valuation`

**Tests cited** `TestRepostItemValuation.test_queue_progress_serialization`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-283"></a>

### E-STK-LEDGER-283 · Recognize untracked fixed-time corrections

`integration` · trigger `called-by:update_entries_after.has_stock_reco_with_serial_batch` · applies to Stock Ledger Entry · confidence high

The reconciliation predicate is true only for Stock Reconciliation with `set_posting_time` equal to 1 and no batch, serial or bundle. The future repair lookup starts from the warehouse’s previous entry or from the item and warehouse alone when absent and materializes the subsequent rows. Use strictly later active rows ordered by posting time and creation ascending with an update lock and serial matching disabled. Without prior history the time origin defaults to midnight on 1900-01-01.

**Conditions**

- Tracked entries fail the fixed-time predicate.

**Evidence** [stock_ledger.py L1456–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1456-L1463) `update_entries_after.has_stock_reco_with_serial_batch`; [stock_ledger.py L1486–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1486-L1492) `update_entries_after.get_future_entries_to_fix`; [stock_ledger.py L2636–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2636-L2640) `update_entries_after.get_sle_before_datetime`; [stock_ledger.py L2642–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2642-L2644) `update_entries_after.get_sle_after_datetime`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

---

<a id="e-stk-ledger-284"></a>

### E-STK-LEDGER-284 · Restore cancellation predecessors

`state` · trigger `called-by:update_entries_after.process_sle_against_current_timestamp` · applies to Stock Ledger Entry · confidence high

Read current voucher entries. For cancellation use the first result or the supplied arguments when empty. If the pair is uncached look up its predecessor using the anchor name as entry identifier and store a found row. For every current result set its timestamp from `posting_datetime` and process it. The query locks all active pair rows at the exact posting instant on cancellation. Otherwise it also requires matching creation. It does not constrain voucher identity. For the seed lock the latest active pair entry strictly before the anchor by descending posting instant and creation. Also include earlier creations at that same instant only if the anchor supplies a truthy name and creation and its own cancellation flag is falsy. The first returned active sibling and the cancellation arguments can therefore yield different tie handling.

**Conditions**

- Seeding is specific to cancellation.

**Evidence** [stock_ledger.py L1465–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1465-L1473) `update_entries_after.process_sle_against_current_timestamp`; [stock_ledger.py L1475–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1475-L1484) `update_entries_after.seed_previous_sle_for_cancellation`; [stock_ledger.py L2743–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2774) `get_sle_against_current_voucher`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`

**Tests cited** `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`

---

<a id="e-stk-ledger-285"></a>

### E-STK-LEDGER-285 · Warn on receipts after shortages

`integration` · trigger `called-by:update_entries_after.validate_previous_sle_qty` · applies to Stock Ledger Entry · confidence high

If a previous pair entry has negative balance and the new movement is positive, display a blue warning identifying pair, earlier instant and voucher and advising an earlier positive movement. Other cases emit no warning.

**Conditions**

- The previous entry must exist and both signs must match.

**Edge cases**

- The warning itself permits processing to continue.

**Evidence** [stock_ledger.py L1494–1510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1494-L1510) `update_entries_after.validate_previous_sle_qty`

**Tests cited** `TestStockLedgerEntry.test_negative_fifo_valuation`

---

<a id="e-stk-ledger-286"></a>

### E-STK-LEDGER-286 · Require an effective standard cost

`validation` · trigger `called-by:update_entries_after.process_standard_cost` · applies to Stock Ledger Entry · confidence high

For Standard Cost, resolve the latest submitted item cost for the company effective on or before the posting date, breaking ties by creation time descending. The ledger rejects a null result. An explicit zero rate passes this check.

**Conditions**

- The item is being valued at Standard Cost. Refusal requires a null result for the company, item and posting day.

**Refused when**

- When the effective standard rate is null, reject valuation with the item, company and posting date and request an Item Standard Cost record.

**Evidence** [stock_ledger.py L1512–1521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1512-L1521) `update_entries_after.process_standard_cost`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-287"></a>

### E-STK-LEDGER-287 · Carry the standard balance

`calculation` · trigger `called-by:update_entries_after.process_standard_cost` · applies to Stock Ledger Entry · confidence high

Use a supplied non-null balance for an unbundled nonadjustment Stock Reconciliation. Otherwise add signed movement. Set valuation rate to standard, replace the queue with one balance and rate pair and set incoming rate only for positive movement.

**Conditions**

- An adjustment or bundle always moves quantity.

**Formula**

`stock_value` = `qty_after_transaction` × standard rate.

**Evidence** [stock_ledger.py L1523–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1523-L1539) `update_entries_after.process_standard_cost`

---

<a id="e-stk-ledger-288"></a>

### E-STK-LEDGER-288 · Initialize each live movement

`state` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Refresh item settings and find the pair’s running predecessor, loading it on a cache miss. Absent history starts with zero quantity, rate, values and an empty queue. Decode a textual queue, default falsy previous value from stock value and check prior shortage. Validate negative stock for inline serials outside landed cost or whenever negative stock is disallowed. On failure advance only running quantity and stop processing this row.

**Conditions**

- Load the predecessor only on a cache miss and decode a queue only if supplied as text.
- Check availability for inline serials outside landed cost or whenever the negative-stock permission is off.
- A failed check advances quantity and bypasses all remaining valuation work for the movement.

**Evidence** [stock_ledger.py L1541–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1541-L1577) `update_entries_after.process_sle`

**Tests cited** `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`, `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-289"></a>

### E-STK-LEDGER-289 · Override dynamic rates in sequence

`state` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Only forward replay derives dynamic transaction rates. Without active bundle valuation an inward transfer takes the outward leg rate, then a positive manufacture or repack output takes its produced rate. For internal purchase receipts or invoices with a detail, set outgoing rate for negative movements even if falsy or incoming rate for other movements only when truthy.

**Conditions**

- Bundle valuation requires a bundle and enabled tracking valuation.

**Steps**

1. During forward processing resolve dynamic transaction rates.
2. Without active bundle pricing apply the transfer override and then any production override.
3. Finally apply the internal purchase transfer rate to the applicable movement side.

**Evidence** [stock_ledger.py L1578–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1578-L1602) `update_entries_after.process_sle`; [stock_ledger.py L1987–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1987-L1988) `update_entries_after.has_bundle_valuation`; [stock_ledger.py L2019–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2024) `update_entries_after.is_produced_row`

**Tests cited** `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`, `TestStockLedgerEntry.test_transfer_invariants`, `TestStockLedgerEntry.test_internal_transfer_check_reads_only_the_receipt_header`

---

<a id="e-stk-ledger-290"></a>

### E-STK-LEDGER-290 · Prioritize tracked and standard valuation

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Standard Cost wins over all tracking paths, followed by active bundle valuation. Only during forward replay with tracking valuation enabled, process legacy serials before individually valued direct batches. Add movement after serial pricing but replace the result by recorded balance on a qualifying Stock Reconciliation without direct batch if the preceding balance is absent or zero or there is an active negative movement for that detail. The preceding balance uses [E-STK-LEDGER-365](/kb/rules/e-stk-ledger-4/#e-stk-ledger-365) and can include later creations at the same posting instant.

**Conditions**

- Standard Cost takes precedence over bundle pricing.
- Both legacy branches require forward processing without a specific ledger identifier and with tracking valuation enabled.
- The legacy serial branch requires inline serial data. The legacy batch branch requires a direct batch and its cached `use_batchwise_valuation` flag.
- An absolute serial count requires Stock Reconciliation, no direct batch and either no preceding stock or a matching outgoing leg.

**Formula**

Serial balance value = updated quantity × updated valuation rate.

**Evidence** [stock_ledger.py L1604–1627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1627) `update_entries_after.process_sle`; [stock_ledger.py L3805–3827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3805-L3827) `has_correct_data`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`, `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

---

<a id="e-stk-ledger-291"></a>

### E-STK-LEDGER-291 · Assert an ordinary reconciliation balance

`state` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

In the remaining path use recorded rate and quantity for Stock Reconciliation only without adjustment, direct batch, batch tracking, populated dimension or specific serial or batch count. Set value to their product and replace the queue with one lot unless Moving Average. A specific count here means a bundle with the detail full-count switch falsy, including a missing switch.

**Conditions**

- The remaining movement is a Stock Reconciliation without adjustment, batch identifier, batch tracking, populated dimensions or a specific tracked count.
- Replace the queue only outside Moving Average.

**Formula**

Value = recorded balance quantity × recorded valuation rate.

**Evidence** [stock_ledger.py L1628–1647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1628-L1647) `update_entries_after.process_sle`; [stock_ledger.py L1728–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1728-L1729) `update_entries_after.has_inventory_dimensions`; [stock_ledger.py L1163–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1163-L1167) `update_entries_after.is_specific_serial_batch_count`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_stock_reco`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-292"></a>

### E-STK-LEDGER-292 · Normalize live moving averages

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

For other Moving Average movements derive the rate, add signed quantity and multiply the new balance by that rate. Only when quantity rounded to float precision is nonzero divide currency-rounded value by that rounded quantity to refresh the rate. Other methods invoke queue valuation.

**Conditions**

- The division is skipped for rounded zero quantity.

**Formula**

New rate = currency-rounded balance value / float-rounded quantity.

**Evidence** [stock_ledger.py L1648–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1648-L1663) `update_entries_after.process_sle`

**Tests cited** `TestRepostItemValuation.test_repost_multi_line_moving_average_return`, `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-293"></a>

### E-STK-LEDGER-293 · Finalize movement value

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Round the running value at currency precision and force it to zero when the float-rounded balance quantity is zero. Set the incoming rate to zero for issues. Calculate the change from the previous value and advance that baseline. Remember the old change and assign the new change, float-rounded quantity, running valuation rate without additional rounding, rounded value and serialized queue to the entry.

**Conditions**

- Only negative movement clears incoming rate.

**Steps**

1. Round stock value and clear it when the rounded quantity is zero.
2. Clear the incoming rate for an issue and calculate the change from the preceding value.
3. Advance the preceding value, retain the prior change and copy the ending position and serialized queue into the entry.

**Formula**

`stock_value_difference` = rounded closing value − previous value.

**Evidence** [stock_ledger.py L1664–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1683) `update_entries_after.process_sle`

**Tests cited** `TestStockLedgerEntry.test_zero_quantity_clears_residual_stock_value`, `TestStockLedgerEntry.test_fifo_rate_survives_a_balance_below_qty_precision`, `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-294"></a>

### E-STK-LEDGER-294 · Recompute residual write-offs

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

When an adjustment’s value change rounds to zero, the movement can still have a residual carrying value to remove. Sum earlier active value changes for the item and warehouse, excluding the specified detail but retaining null details. At the same posting instant include only earlier creations when creation is known, otherwise include the whole instant. Replace the change with the rounded difference between the new balance value and that sum. Keep an already material change unchanged.

**Conditions**

- The adjustment flag and rounded zero change are both necessary.

**Formula**

Replacement = rounded(`stock_value` − cumulative change).

**Evidence** [stock_ledger.py L1685–1698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1685-L1698) `update_entries_after.process_sle`; [stock_ledger.py L3714–3737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3714-L3737) `get_stock_value_difference`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockClosingEntry.test_adjustment_entry_write_off_uses_ledger_basis_for_batched_item`

---

<a id="e-stk-ledger-295"></a>

### E-STK-LEDGER-295 · Write only active valuation fields

`state` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Stamp modification time and update incoming, outgoing and valuation rates, balance quantity, stock value, value change, queue and modification time by name only while uncancelled. Replace the in-memory predecessor. Propagate source rates during forward replay, for automatic bundles or for negative Delivery Note or Sales Invoice entries with a dependency.

**Conditions**

- An active database row is required to persist valuation fields.
- Source propagation requires forward replay, an automatically created bundle or a negative Delivery Note or Sales Invoice movement with a dependent detail.

**Porting notes**

- Writing selected columns avoids reviving concurrently cancelled rows.

**Evidence** [stock_ledger.py L1700–1712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1700-L1712) `update_entries_after.process_sle`; [stock_ledger.py L1731–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1731-L1749) `update_entries_after.update_sle_valuation_fields`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`

**Tests cited** `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-296"></a>

### E-STK-LEDGER-296 · Record indirect accounting changes

`state` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

When old and new changes differ at currency precision and perpetual inventory is enabled, record the voucher type and number in the affected set if item or warehouse differs from the run root or the pair already has a replay limit. Otherwise leave the set alone. Round each side independently before comparing. Use the company perpetual inventory switch, read through the request cache, with a falsy setting treated as disabled.

**Conditions**

- The recorded and recomputed value changes differ at currency precision and perpetual inventory applies.
- The pair differs from the starting item or warehouse, or it already has a recorded replay limit.

**Evidence** [stock_ledger.py L1713–1726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1713-L1726) `update_entries_after.process_sle`; [__init__.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L90) `is_perpetual_inventory_enabled`

**Tests cited** `TestStockLedgerEntry.test_dependent_gl_entry_reposting`

---

<a id="e-stk-ledger-297"></a>

### E-STK-LEDGER-297 · Value legacy serial stock

`calculation` · trigger `called-by:update_entries_after.get_serialized_values` · applies to Stock Ledger Entry · confidence high

Replace a negative incoming rate with running valuation. Positive units use that incoming rate. For other active movements parse serials on a copy and obtain the serial provider rate, using stored outgoing rate for cancellations. Update average only if resulting units are positive and resulting value nonnegative. A null rate with a detail falls back unless zero is permitted. Only forward valuation of inline serials with tracking enabled after Standard Cost and bundle paths reaches this calculation. The serial provider follows [E-STK-LEDGER-406](/kb/rules/e-stk-ledger-4/#e-stk-ledger-406) and [E-STK-LEDGER-407](/kb/rules/e-stk-ledger-4/#e-stk-ledger-407).

**Conditions**

- A nonpositive balance or negative new value retains the previous rate.

**Formula**

New rate = (previous units × previous rate + signed units × selected rate) / new units.

**Evidence** [stock_ledger.py L1751–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1751-L1795) `update_entries_after.get_serialized_values`; [stock_ledger.py L1604–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1619) `update_entries_after.process_sle`

**Tests cited** `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-298"></a>

### E-STK-LEDGER-298 · Refresh a tracked bundle

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

Skip a nonexistent bundle. Negative reconciliation, asset capitalization and other nonreturn issues use the outgoing tracking calculator. Otherwise save bundle incoming rates using negative policy and previous balance, then recalculate bundle quantity and amount. If available, decode the last populated child queue by descending index into warehouse state. On the document path save the header quantity, total and average without advancing modification time even if rate selection does nothing. Recompute each child’s in-memory change as signed units times incoming rate and sum changes and units. Use zero average at zero net units. The selection and child writes are detailed in [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-5/#e-stk-ledger-488) through [E-STK-LEDGER-494](/kb/rules/e-stk-ledger-5/#e-stk-ledger-494).

**Conditions**

- The outgoing path requires negative movement and a listed type or nonreturn.

**Evidence** [stock_ledger.py L1797–1821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1821) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_repost_keeps_the_fifo_lot_of_a_serial_finished_good`

---

<a id="e-stk-ledger-299"></a>

### E-STK-LEDGER-299 · Apply bundle value to frozen units

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

Start with bundle total. On an inward transfer replace it with available outward value and derive incoming rate per unit. A produced row instead sets its production rate on the bundle and uses rate times movement. Add the amount to value with near-zero cleanup. Increase quantity by the ledger movement rounded at float precision regardless of edited child totals. Retain rate for rounded zero balance. The produced-row override runs after the transfer override and can replace it. Value cleanup uses the strict threshold in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054). Both operands of the final rate division use float precision.

**Conditions**

- A transfer override requires a non-null outward value.

**Formula**

Rate = float-rounded stock value / float-rounded balance quantity when nonzero.

**Evidence** [stock_ledger.py L1823–1844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1823-L1844) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestStockLedgerEntry.test_transfer_invariants`, `TestStockLedgerEntry.test_repost_keeps_the_fifo_lot_of_a_serial_finished_good`

---

<a id="e-stk-ledger-300"></a>

### E-STK-LEDGER-300 · Select an issue pricing provider

`defaulting` · trigger `called-by:update_entries_after.update_serial_batch_no_valuation` · applies to Stock Ledger Entry · confidence high

Without bundle rows set local totals and average to zero and return. If any child has a serial, parse the joined serials and use serial valuation. Otherwise map nonempty batches to child rows and initialize batch valuation with the previous ledger state. Read children in index order by parent without status restrictions. In a batch map repeated batch numbers retain the last matching row. Empty input does not persist bundle totals.

**Conditions**

- Serial presence takes priority over batches.

**Evidence** [stock_ledger.py L1846–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1846-L1870) `update_entries_after.update_serial_batch_no_valuation`; [stock_ledger.py L3740–3747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3740-L3747) `get_serial_from_sabb`

---

<a id="e-stk-ledger-301"></a>

### E-STK-LEDGER-301 · Accumulate bundle issues

`calculation` · trigger `called-by:update_entries_after.update_serial_batch_no_valuation` · applies to Stock Ledger Entry · confidence high

Compute each child’s rate and signed value and add to totals. Skip a child write only if rates agree at currency precision and no queue is present. Otherwise write rate and value difference plus a truthy queue. Set bundle totals and average both locally and in storage without modification timestamps. Remove temporary serial and batch collections from the entry. Child writes also preserve modification time. The rate and queue algorithm is [E-STK-LEDGER-363](/kb/rules/e-stk-ledger-4/#e-stk-ledger-363). A matching rounded rate can suppress a value-only correction.

**Conditions**

- All bundle rows contribute to the totals.
- Write a child when its rate differs at currency precision or a queue is present. Write a queue only when truthy.
- Compute an average by division only when total quantity is nonzero.

**Formula**

Amount = sum of child rate × signed quantity. Average = total amount / total quantity or zero when quantity is zero.

**Evidence** [stock_ledger.py L1871–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1871-L1925) `update_entries_after.update_serial_batch_no_valuation`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

---

<a id="e-stk-ledger-302"></a>

### E-STK-LEDGER-302 · Protect reserved units

`validation` · trigger `called-by:update_entries_after.get_reserved_stock_to_keep` · applies to Stock Ledger Entry · confidence high

For negative Stock Reconciliation with nonzero reservation keep only the excess of reserved over counted detail quantity, floored at zero. Otherwise keep all reserved units. Round remaining availability at float precision. If negative append an entry copy with deficit to the warehouse exception list and return false. Otherwise return true. Use the reservation sum at the run’s posting instant under [E-STK-LEDGER-265](/kb/rules/e-stk-ledger-3/#e-stk-ledger-265). Missing counted quantity converts to zero. The caller runs this check for inline serials outside landed cost or when negative stock is disallowed.

**Conditions**

- Reduce the reservation only for a negative Stock Reconciliation with a nonzero reservation.
- The availability rounded to float precision must be strictly negative to record a failure.

**Refused when**

- A shortage records a negative stock failure for later reporting.

**Formula**

Availability = previous quantity + `actual_qty` − protected reservation.

**Evidence** [stock_ledger.py L1927–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1927-L1937) `update_entries_after.get_reserved_stock_to_keep`; [stock_ledger.py L1945–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1945-L1959) `update_entries_after.validate_negative_stock`; [stock_ledger.py L914–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L914-L935) `update_entries_after.get_reserved_stock`; [stock_ledger.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1572-L1577) `update_entries_after.process_sle`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-303"></a>

### E-STK-LEDGER-303 · Compute a batch exit average

`calculation` · trigger `called-by:update_entries_after.get_outgoing_rate_for_batched_item` · applies to Stock Ledger Entry · confidence high

For an exactly zero warehouse balance return zero. Otherwise divide the floating warehouse value by its floating quantity, including negative balances.

**Conditions**

- The balance must be nonzero for division.

**Formula**

Rate = `stock_value` / `qty_after_transaction` when nonzero.

**Evidence** [stock_ledger.py L1939–1943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1939-L1943) `update_entries_after.get_outgoing_rate_for_batched_item`

---

<a id="e-stk-ledger-304"></a>

### E-STK-LEDGER-304 · Remove obsolete outgoing rates

`state` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

For any negative Stock Entry clear the outgoing rate and stop dynamic pricing. Also clear nonzero issue rates on nonreturn Delivery Note, Sales Invoice and Subcontracting Receipt unless tracking valuation is skipped under Moving Average. Nonnegative movements never qualify. Only forward replay invokes dynamic pricing. Clearing an obsolete outgoing rate takes precedence and returns before all recalculation triggers.

**Conditions**

- The serial pricing exception applies only to the latter voucher group.

**Evidence** [stock_ledger.py L1961–1965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1965) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2105–2118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2105-L2118) `update_entries_after.has_stale_outgoing_rate`; [stock_ledger.py L2120–2126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2120-L2126) `update_entries_after.has_stale_serial_no_wise_outgoing_rate`; [stock_ledger.py L1579–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1580) `update_entries_after.process_sle`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_stock_entry`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_sales_rows`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_subcontracting_receipt`

---

<a id="e-stk-ledger-305"></a>

### E-STK-LEDGER-305 · Refresh transaction-derived rates

`defaulting` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

Recalculate for the row flag, configured Purchase Receipt landed costs, positive repack Stock Entry, manufactured finished goods or a rate-recalculation request matching both voucher type and number. Apply the result to incoming rate for nonnegative units and outgoing rate otherwise. Failing all triggers replace a nonzero Moving Average issue rate with the running rate if tracking pricing is disabled. Only forward replay invokes dynamic pricing. Clearing an obsolete outgoing rate takes precedence and returns before all recalculation triggers. A manufactured finished good requires positive Stock Entry quantity, Manufacture purpose and the finished-item detail flag.

**Conditions**

- The stale serial fallback requires negative quantity and a nonzero outgoing rate.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` triggers receipt recalculation.

**Evidence** [stock_ledger.py L1967–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1967-L1985) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2120–2126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2120-L2126) `update_entries_after.has_stale_serial_no_wise_outgoing_rate`; [stock_ledger.py L2128–2134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2128-L2134) `update_entries_after.recalculates_voucher`; [stock_ledger.py L2136–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2136-L2142) `update_entries_after.has_landed_cost_based_on_pi`; [stock_ledger.py L1579–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1580) `update_entries_after.process_sle`; [stock_ledger.py L1961–1965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1965) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`, `TestRepostItemValuation.test_recalculate_valuation_rate_skips_later_vouchers`

---

<a id="e-stk-ledger-306"></a>

### E-STK-LEDGER-306 · Transfer exact outward value

`calculation` · trigger `called-by:update_entries_after.is_inward_transfer_leg` · applies to Stock Ledger Entry · confidence high

An inward leg requires recalculation and positive movement. Accept Stock Entry or a Delivery Note or Sales Invoice whose detail matches the item and target warehouse. Find the active negative leg by voucher, detail and item. Keep incoming rate when its value change is absent. Otherwise take absolute value and add detail additional cost only for Stock Entry.

**Conditions**

- The movement requires rate recalculation and is strictly positive.
- A Stock Entry qualifies directly. A Delivery Note or Sales Invoice needs a detail with matching item and target warehouse.
- A replacement rate requires a non-null value change for an active negative leg matching the type, number, detail and item. Only Stock Entry adds detail costs.

**Formula**

Incoming rate = (absolute outward value + applicable additional cost) / incoming quantity.

**Evidence** [stock_ledger.py L1990–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1990-L2003) `update_entries_after.is_inward_transfer_leg`; [stock_ledger.py L2012–2017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2012-L2017) `update_entries_after.get_incoming_rate_from_outward_leg`; [stock_ledger.py L2082–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2082-L2103) `update_entries_after.get_outward_leg_value`

**Tests cited** `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`, `TestStockLedgerEntry.test_transfer_invariants`

---

<a id="e-stk-ledger-307"></a>

### E-STK-LEDGER-307 · Synchronize produced bundle rates

`calculation` · trigger `called-by:update_entries_after.update_bundle_rate` · applies to Stock Ledger Entry · confidence high

Only children whose incoming rate differs receive the new rate and recomputed signed value. Save changed rates and recalculate and save bundle amounts and quantities. Group named changes by rate, signed value and queue, writing those fields plus current time and user in batches of 1000. Mirror modification metadata in memory. Recompute each child value as signed units times rate and sum quantities and values. Save header totals and average without changing modification time, using zero average when net units are zero.

**Conditions**

- Exact rate equality leaves a child unchanged.

**Formula**

Child stock value change = child quantity × production rate.

**Evidence** [stock_ledger.py L2026–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2026-L2034) `update_entries_after.update_bundle_rate`; [serial_and_batch_bundle.py L4539–4556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4539-L4556) `save_entry_rates`; [serial_and_batch_bundle.py L4559–4565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4559-L4565) `group_by_rate`; [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`

**Tests cited** `TestStockLedgerEntry.test_repost_keeps_the_fifo_lot_of_a_serial_finished_good`

---

<a id="e-stk-ledger-308"></a>

### E-STK-LEDGER-308 · Choose a production rounding recipient

`calculation` · trigger `called-by:update_entries_after.get_produced_row_rate` · applies to Stock Ledger Entry · confidence high

Order details by descending amount then ascending index. Restrict outputs to target-only rows. Choose the first finished output disallowing zero valuation. Retain incoming rate if the current row is missing, no recipient exists or any output uses manual basic rate. Other eligible nonrecipient rows use their own amounts.

**Conditions**

- Only target-only details participate as outputs. The recipient must be a finished output disallowing zero valuation.
- The current detail and an eligible recipient must exist and no output may use a manual basic rate.

**Formula**

Nonrecipient rate = row amount / movement quantity.

**Evidence** [stock_ledger.py L2036–2061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2036-L2061) `update_entries_after.get_produced_row_rate`

**Tests cited** `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-309"></a>

### E-STK-LEDGER-309 · Allocate residual production value

`calculation` · trigger `called-by:update_entries_after.get_produced_row_rate` · applies to Stock Ledger Entry · confidence high

For the chosen output sum all active negative Stock Entry ledger value changes of this voucher. Without consumed rows retain incoming rate. Otherwise add header additional costs and all output landed costs to the negated consumption sum, subtract all other output amounts and floor at zero before division.

**Conditions**

- Consumed rows must exist.

**Formula**

Recipient rate = max(−sum of consumed changes + additional costs + output landed costs − other output amounts, 0) / movement quantity.

**Evidence** [stock_ledger.py L2063–2080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2063-L2080) `update_entries_after.get_produced_row_rate`

**Tests cited** `TestStockLedgerEntry.test_fifo_dependent_consumption`, `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

---

<a id="e-stk-ledger-310"></a>

### E-STK-LEDGER-310 · Resolve production and supplier rates

`defaulting` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Start with zero. For Stock Entry recalculate voucher amounts then read the detail valuation rate. Otherwise a positive Subcontracting Receipt with a dependent detail uses the first supplied-item rate calculated for the matching supplied row. The supplied-item lookup first reads the receipt by voucher number and the supplied child by ledger detail. For a nonstandard return use zero for rejected returns, then a matching consumed identity rate, then the original material average. When none applies, including Standard Cost, use internal incoming pricing as in [E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468).

**Conditions**

- The supplied-item branch precedes general return handling.

**Evidence** [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`

---

<a id="e-stk-ledger-311"></a>

### E-STK-LEDGER-311 · Price return movements

`calculation` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

During forward dynamic recalculation first price positive Subcontracting Receipt movements with a dependent detail from the matching supplied item under [E-STK-LEDGER-310](/kb/rules/e-stk-ledger-3/#e-stk-ledger-310), even without a return flag. For remaining returns of Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice and Subcontracting Receipt, use the running Moving Average when tracking pricing is skipped or no serial, batch or bundle is present. On a falsy running rate use the latest active pair rate strictly before posting excluding this voucher number, then fallback only on null. Delivery Note and Sales Invoice retry a falsy result through [E-STK-LEDGER-414](/kb/rules/e-stk-ledger-4/#e-stk-ledger-414) through [E-STK-LEDGER-416](/kb/rules/e-stk-ledger-4/#e-stk-ledger-416). Outside this average branch use zero for skipped-tracking issues and return pricing otherwise. Persist a positive result as the detail incoming rate only for bundled sales returns.

**Conditions**

- The forward dynamic pricing triggers of [E-STK-LEDGER-305](/kb/rules/e-stk-ledger-3/#e-stk-ledger-305) must apply after stale-rate handling.
- A positive dependent Subcontracting Receipt precedes the return test. The ordinary branch requires a listed type and a return header.
- Only Moving Average with tracking pricing skipped or all tracking inputs absent uses the running rate. Only bundled Delivery Note and Sales Invoice returns with a strictly positive rate receive the detail write.

**Formula**

Moving average preference = running rate, then preceding rate, then fallback if null.

**Evidence** [stock_ledger.py L2153–2202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2153-L2202) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2268–2290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2268-L2290) `update_entries_after.get_moving_average_rate_for_return`; [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [stock_ledger.py L1967–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1967-L1985) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2120–2126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2120-L2126) `update_entries_after.has_stale_serial_no_wise_outgoing_rate`; [stock_ledger.py L2128–2134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2128-L2134) `update_entries_after.recalculates_voucher`; [stock_ledger.py L2136–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2136-L2142) `update_entries_after.has_landed_cost_based_on_pi`; [stock_ledger.py L1579–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1580) `update_entries_after.process_sle`; [stock_ledger.py L1961–1965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1965) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`

**Tests cited** `TestRepostItemValuation.test_repost_multi_line_moving_average_return`, `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_sales_return_valuation_reposting`, `TestStockLedgerEntry.test_reposting_of_sales_return_for_packed_item`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-312"></a>

### E-STK-LEDGER-312 · Price nonreturn details

`defaulting` · trigger `called-by:update_entries_after.get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Internal purchase transfers with detail use the intercompany rate. Otherwise read purchase valuation rate, subcontract receipt rate or sales incoming rate. Matching items use that value except unvalued rejected receipts use zero. For a different item match parent detail and item on Packed Item for sales, Subcontracting Receipt Supplied Item for subcontracting or Purchase Receipt Item Supplied otherwise, using the same rate field. This branch requires a supported nonreturn voucher after the positive dependent supplied-material check. Unrecognized types retain the initial zero. Internal status requires an internal supplier representing the same company.

**Conditions**

- Rejected warehouse equality applies only to purchase or subcontracting receipts and purchase invoices.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` permits purchase rejection value. Subcontracting rejections are always unvalued.

**Evidence** [stock_ledger.py L2203–2238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2203-L2238) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2255–2266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2255-L2266) `update_entries_after.is_unvalued_rejected_material`; [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [stock_ledger.py L2153–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2153-L2160) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L3702–3711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3702-L3711) `is_internal_transfer`

---

<a id="e-stk-ledger-313"></a>

### E-STK-LEDGER-313 · Route source rate updates

`calculation` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

Stock Reconciliation updates only during forward replay and then returns. Other rows require nonzero movement and detail. Route both signs to delivery or sales handlers, only issues to Stock Entry, purchase and Asset Capitalization handlers, and issues or returned supplied rows to Subcontracting Receipt. Propagation requires forward replay, an automatic linked bundle or a negative dependent Delivery Note or Sales Invoice. A returned supplied movement is a positive Subcontracting Receipt with a dependent detail. For Asset Capitalization propagate the computed rate to the consumed stock detail, then apply the asset cost checks of [E-STK-LEDGER-470](/kb/rules/e-stk-ledger-4/#e-stk-ledger-470).

**Conditions**

- Missing detail or zero movement skips ordinary propagation.

**Formula**

Outgoing rate = absolute `stock_value_difference` / absolute movement quantity.

**Evidence** [stock_ledger.py L2292–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_ledger.py L1706–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1706-L1711) `update_entries_after.process_sle`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_stock_entry`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_sales_rows`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_subcontracting_receipt`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-314"></a>

### E-STK-LEDGER-314 · Recalculate stock entry amounts

`state` · trigger `called-by:update_entries_after.update_rate_on_stock_entry` · applies to Stock Ledger Entry · confidence high

Write detail basic rate and remove the voucher from the recalculated set. Immediately recalculate only during replay without a dependent detail. Skip already cached recalculations. Lock the lazy Stock Entry, mark replay, calculate without resetting outgoing rates or raising for missing rates and update the header. Persist the selected detail, target-only rows, every manufacture or repack row and every target row when additional costs exist. Cache completion only with additional costs and sources on every target row. The controller retains source basic rates but recomputes the amounts and valuation rates described in [E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471) through [E-STK-LEDGER-476](/kb/rules/e-stk-ledger-4/#e-stk-ledger-476).

**Conditions**

- A new outgoing detail rate invalidates the voucher cache.
- An immediate amount refresh requires replay without a dependent detail. An already completed cached refresh is skipped.
- Cache completion only for a voucher with additional costs and a source on each target row.

**Steps**

1. Write the outgoing detail’s basic rate and invalidate prior recalculation state.
2. When recalculation is due and uncached, lock the source, recalculate amounts and update the header.
3. Save the selected detail rows and cache completion only when the additional-cost and source requirements hold.

**Evidence** [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`; [stock_ledger.py L2328–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2348) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`

**Tests cited** `TestRepostItemValuation.test_recalculate_stock_entry_additional_cost_updates_all_incoming_rows`, `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`

---

<a id="e-stk-ledger-315"></a>

### E-STK-LEDGER-315 · Refresh sales cost

`state` · trigger `called-by:update_entries_after.update_rate_on_delivery_and_sales_return` · applies to Stock Ledger Entry · confidence high

When the detail item matches the ledger item, write outgoing cost into its incoming rate. Otherwise update the Packed Item component matching parent detail, item and the location filters derived from the ledger. Match by bundle when present, otherwise by warehouse. This runs for a nonzero Delivery Note or Sales Invoice movement with detail after the source-update gate.

**Conditions**

- The component path requires different item codes.

**Evidence** [stock_ledger.py L2350–2364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2350-L2364) `update_entries_after.update_rate_on_delivery_and_sales_return`; [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`; [stock_ledger.py L2292–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_ledger.py L1706–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1706-L1711) `update_entries_after.process_sle`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_sales_rows`, `TestStockLedgerEntry.test_reposting_of_sales_return_for_packed_item`

---

<a id="e-stk-ledger-316"></a>

### E-STK-LEDGER-316 · Update purchase costing

`state` · trigger `called-by:update_entries_after.update_rate_on_purchase_receipt` · applies to Stock Ledger Entry · confidence high

For an existing purchase receipt or invoice item update valuation only for an internal supplier or a return without original reference. Use outgoing rate for returns and transit outgoing rate plus landed cost per accepted stock unit otherwise. If the regular detail is missing write the supplied material rate instead. Independently for subcontracted documents refresh valuation preserving outgoing rates and persist all ordinary and supplied rows. For internal nonreturns start from the ledger outgoing rate. Multiply accepted row quantity by conversion factor and round at row stock quantity precision before dividing the landed cost amount by those units. Zero converted quantity adds zero. The caller sends only negative Purchase Receipt or Purchase Invoice movements with detail. For this separate refresh apply the tax, denominator and costing steps of [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-5/#e-stk-ledger-482) through [E-STK-LEDGER-487](/kb/rules/e-stk-ledger-5/#e-stk-ledger-487) with outgoing rate reset disabled. Matching supplied rows retain their rates and recompute amounts at row amount precision.

**Conditions**

- Only subcontracted vouchers receive the full refresh.

**Evidence** [stock_ledger.py L2366–2393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2366-L2393) `update_entries_after.update_rate_on_purchase_receipt`; [stock_ledger.py L2395–2403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2395-L2403) `update_entries_after.get_internal_receipt_valuation_rate`; [stock_ledger.py L2292–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_ledger.py L1706–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1706-L1711) `update_entries_after.process_sle`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [stock_ledger.py L3693–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3693-L3699) `get_landed_cost_rate`; [buying_controller.py L902–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L989) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1851) `SubcontractingController.get_supplied_items_cost`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`

---

<a id="e-stk-ledger-317"></a>

### E-STK-LEDGER-317 · Update subcontract receipt costs

`calculation` · trigger `called-by:update_entries_after.update_rate_on_subcontracting_receipt` · applies to Stock Ledger Entry · confidence high

Write outgoing rate to the receipt detail if present. Otherwise write rate and amount to the supplied item with negated movement so returned material has negative amount. Lock the receipt, recalculate item quantities and amounts and persist header and item rows. Only a negative movement or a positive dependent supplied return with a detail reaches this Subcontracting Receipt handler. The recomputation follows [E-STK-LEDGER-478](/kb/rules/e-stk-ledger-4/#e-stk-ledger-478) through [E-STK-LEDGER-480](/kb/rules/e-stk-ledger-4/#e-stk-ledger-480). Its final child update loop saves receipt items only.

**Conditions**

- The supplied-item amount uses its own amount precision.

**Formula**

Supplied amount = rounded(−`actual_qty` × outgoing rate).

**Evidence** [stock_ledger.py L2405–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2405-L2424) `update_entries_after.update_rate_on_subcontracting_receipt`; [stock_ledger.py L2302–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2302-L2314) `update_entries_after.update_outgoing_rate_on_transaction`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_subcontracting_receipt`

---

<a id="e-stk-ledger-318"></a>

### E-STK-LEDGER-318 · Refresh reconciliation difference

`state` · trigger `called-by:update_entries_after.update_rate_on_stock_reconciliation` · applies to Stock Ledger Entry · confidence high

On forward Stock Reconciliation replay lock the voucher for update and pass the ledger detail identifier. Adjustment Entry documents replace only the header difference with the rounded sum of active voucher changes. Otherwise refresh the selected row, or all rows for a null identifier. For ordinary rows store amount, current units, current rate and amount, quantity difference and amount difference using [E-STK-LEDGER-457](/kb/rules/e-stk-ledger-4/#e-stk-ledger-457). Value-only rows follow [E-STK-LEDGER-458](/kb/rules/e-stk-ledger-4/#e-stk-ledger-458). Sum every row’s floating amount difference, including untouched rows, and persist the total rounded at document difference precision. Preserve modification times.

**Conditions**

- Only forward replay reaches this refresh. Adjustment purpose returns before row updates. A null identifier selects every row.

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_ledger.py L2292–2300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2300) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_reconciliation.py L1448–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1461) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_reconciliation.py L1463–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1489) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`; [stock_reconciliation.py L1510–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1510-L1533) `StockReconciliation.set_adjustment_row_values`; [valuation_adjustment.py L708–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L708-L724) `AdjustmentEntry.set_difference_amount_from_ledger`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_stock_reco`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-319"></a>

### E-STK-LEDGER-319 · Value serials across companies

`calculation` · trigger `called-by:update_entries_after.get_incoming_value_for_serial_nos` · applies to Stock Ledger Entry · confidence high

Sum purchase rates of named serials in the entry’s company. For each other-company serial add the newest positive active incoming rate in this company ordered by posting date alone. Match exact serial text or whole newline-delimited positions. Missing matches add zero. The sign filter tests units, so a zero or negative rate still qualifies. This lookup imposes no item, warehouse or posting cutoff.

**Conditions**

- Only returned serial master records participate.

**Formula**

Total = local purchase rates + matched cross-company receipt rates.

**Evidence** [stock_ledger.py L2435–2467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2435-L2467) `update_entries_after.get_incoming_value_for_serial_nos`

---

<a id="e-stk-ledger-320"></a>

### E-STK-LEDGER-320 · Average stock with nonnegative result

`calculation` · trigger `called-by:update_entries_after.get_moving_average_values` · applies to Stock Ledger Entry · confidence high

If resulting quantity is nonnegative, a receipt from zero or shortage sets incoming rate directly. With positive prior units weight existing and received values. For a nonpositive movement with truthy outgoing rate, floor new value at zero before division or adopt outgoing rate if depleted. Without that outgoing rate retain the old average. After selecting a rate, add the floating signed units and multiply the resulting balance by the rate. When balance rounded at float precision is nonzero, replace the rate with currency-rounded value divided by that rounded balance.

**Conditions**

- Use the ordinary movement branch only after ruling out Standard Cost, eligible bundle or inline tracking valuation and a balance-setting count. The method must be Moving Average.
- The closing quantity must be at least zero.

**Formula**

Receipt average = (old quantity × old rate + `actual_qty` × `incoming_rate`) / new quantity. Exit average = max(old quantity × old rate + `actual_qty` × `outgoing_rate`, 0) / nonzero new quantity.

**Evidence** [stock_ledger.py L2469–2492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2469-L2492) `update_entries_after.get_moving_average_values`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`

**Tests cited** `TestRepostItemValuation.test_repost_multi_line_moving_average_return`, `TestStockLedgerEntry.test_purchase_return_valuation_reposting`

---

<a id="e-stk-ledger-321"></a>

### E-STK-LEDGER-321 · Price a moving average shortage

`defaulting` · trigger `called-by:update_entries_after.get_moving_average_values` · applies to Stock Ledger Entry · confidence high

With negative resulting quantity use a truthy outgoing rate when prior quantity was nonnegative. If rate remains falsy and movement is positive adopt incoming rate. If still falsy with a detail, fetch fallback only if the row does not permit zero. After this negative-balance branch the caller recomputes value and rate as in [E-STK-LEDGER-320](/kb/rules/e-stk-ledger-3/#e-stk-ledger-320). A missing detail skips the fallback.

**Conditions**

- The resulting quantity must be negative on the Moving Average path of [E-STK-LEDGER-320](/kb/rules/e-stk-ledger-3/#e-stk-ledger-320).
- Use the ordinary movement branch only after ruling out Standard Cost, eligible bundle or inline tracking valuation and a balance-setting count. The method must be Moving Average.
- The fallback requires a detail and no zero permission.

**Evidence** [stock_ledger.py L2470–2472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2470-L2472) `update_entries_after.get_moving_average_values`; [stock_ledger.py L2493–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2493-L2507) `update_entries_after.get_moving_average_values`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`; [stock_ledger.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2619) `update_entries_after.check_if_allow_zero_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

---

<a id="e-stk-ledger-322"></a>

### E-STK-LEDGER-322 · Apply live lot movements

`calculation` · trigger `called-by:update_entries_after.update_queue_values` · applies to Stock Ledger Entry · confidence high

Add signed quantity with near-zero cleanup. Use LIFO only for that method, otherwise FIFO. Snapshot queue value, add positive units at incoming rate or remove absolute units with outgoing rate. The empty-queue generator returns zero if allowed by detail, otherwise the fallback. Purchase return matching requires tracking valuation not skipped and a return Purchase Invoice, Purchase Receipt or Subcontracting Receipt. Convert movement and both rates to floats before queue operations. Use the strict cutoff in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054).

**Conditions**

- Use the ordinary movement branch only after ruling out Standard Cost, eligible bundle or inline tracking valuation and a balance-setting count. The method must differ from Moving Average.
- Positive movement never invokes withdrawal logic.

**Formula**

Updated quantity = near-zero-normalized(previous quantity + `actual_qty`).

**Evidence** [stock_ledger.py L2509–2543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2509-L2543) `update_entries_after.update_queue_values`; [stock_ledger.py L2529–2536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2529-L2536) `update_entries_after.update_queue_values.rate_generator`; [stock_ledger.py L2561–2568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2561-L2568) `update_entries_after.is_return_purchase_entry`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [stock_ledger.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2619) `update_entries_after.check_if_allow_zero_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_negative_fifo_valuation`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-323"></a>

### E-STK-LEDGER-323 · Carry exact queue pricing

`calculation` · trigger `called-by:update_entries_after.update_queue_values` · applies to Stock Ledger Entry · confidence high

Add the change in queue value to running stock value with near-zero cleanup. Preserve resulting lots. When empty append a zero quantity lot at incoming rate, outgoing rate or running rate in that priority. Replace rate only if queue quantity rounded to float precision is nonzero. Use the independent quantity and value cleanup in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054) before testing the rounded quantity. The placeholder uses the original movement rates.

**Conditions**

- A tiny balance retains the previous rate.

**Formula**

Rate = raw queue value / raw queue quantity. Value change = queue value after − queue value before.

**Evidence** [stock_ledger.py L2545–2559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2545-L2559) `update_entries_after.update_queue_values`; [stock_ledger.py L2523–2523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2523-L2523) `update_entries_after.update_queue_values`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestStockLedgerEntry.test_fifo_rate_survives_a_balance_below_qty_precision`, `TestStockLedgerEntry.test_queue_rate_for_small_leftover`

---

<a id="e-stk-ledger-324"></a>

### E-STK-LEDGER-324 · Price legacy batch activity

`calculation` · trigger `called-by:update_entries_after.update_batched_values` · applies to Stock Ledger Entry · confidence high

Add signed movement to quantity with near-zero cleanup. For positive movement use incoming rate. Otherwise price a copy carrying a single batch mapping and signed quantity with batch valuation. Fall back only on a null result. Add the signed value with near-zero cleanup and refresh rate only for nonzero balance. Use the strict near-zero test in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054) for both sums. The batch calculation in [E-STK-LEDGER-411](/kb/rules/e-stk-ledger-4/#e-stk-ledger-411) returns zero for an empty effective quantity, so this does not trigger the null fallback.

**Conditions**

- Only forward replay after Standard Cost, bundle and serial checks, with tracking valuation enabled and a direct batch priced individually, reaches this calculation.
- A returned zero batch rate is valid.

**Formula**

New value = previous value + movement × chosen rate. Rate = new value / new quantity when nonzero.

**Evidence** [stock_ledger.py L2570–2606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2570-L2606) `update_entries_after.update_batched_values`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`, `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

---

<a id="e-stk-ledger-325"></a>

### E-STK-LEDGER-325 · Resolve permission for zero cost

`defaulting` · trigger `called-by:update_entries_after.check_if_allow_zero_valuation_rate` · applies to Stock Ledger Entry · confidence high

Read `allow_zero_valuation_rate` from Stock Entry Detail or the Item detail of Purchase Invoice, Sales Invoice, Delivery Note or Purchase Receipt. Other types return zero. A requested fallback passes the run’s separate zero-rate choice, company currency, voucher, pair, posting instant and creation to valuation lookup.

**Conditions**

- Only the listed types consult detail permissions.

**Evidence** [stock_ledger.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2619) `update_entries_after.check_if_allow_zero_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`, `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-326"></a>

### E-STK-LEDGER-326 · Read adjacent entries

`integration` · trigger `called-by:update_entries_after.get_sle_before_datetime` · applies to Stock Ledger Entry · confidence high

For the predecessor ask for one strictly earlier entry descending without a lock, returning an empty mapping on a miss. For successors request all strictly later entries ascending under update lock without serial matching. Both reads use active rows in posting and creation order under [E-STK-LEDGER-335](/kb/rules/e-stk-ledger-3/#e-stk-ledger-335) and [E-STK-LEDGER-336](/kb/rules/e-stk-ledger-3/#e-stk-ledger-336). The predecessor can match inline serials. The successor excludes a supplied name.

**Evidence** [stock_ledger.py L2636–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2636-L2640) `update_entries_after.get_sle_before_datetime`; [stock_ledger.py L2642–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2642-L2644) `update_entries_after.get_sle_after_datetime`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

---

<a id="e-stk-ledger-327"></a>

### E-STK-LEDGER-327 · Describe aggregate shortages

`calculation` · trigger `called-by:update_entries_after.raise_exceptions` · applies to Stock Ledger Entry · confidence high

For each warehouse display the magnitude of its most negative deficit but use the first exception’s item and voucher context. Omit date, time and voucher when that voucher is being saved. If reservations exist show positive allowed consumption or explain that nothing may be consumed. Collect one message per warehouse.

**Conditions**

- Reservation details require a truthy reserved amount.

**Formula**

Allowed consumption = rounded(abs(first movement) − abs(first deficit)) at float precision.

**Evidence** [stock_ledger.py L2646–2689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2646-L2689) `update_entries_after.raise_exceptions`

**Tests cited** `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

---

<a id="e-stk-ledger-328"></a>

### E-STK-LEDGER-328 · Raise collected negative stock failures

`validation` · trigger `called-by:update_entries_after.raise_exceptions` · applies to Stock Ledger Entry · confidence high

Join nonempty warehouse messages with blank lines and stop the operation. An empty message list returns normally.

**Conditions**

- The list contains at least one shortage.

**Refused when**

- With collected shortages and verbose reporting, refuse posting and show the combined insufficient-stock explanation.
- With collected shortages and nonverbose reporting, raise `NegativeStockError` directly with the combined shortage details.

**Evidence** [stock_ledger.py L2690–2695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2690-L2695) `update_entries_after.raise_exceptions`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

---

<a id="e-stk-ledger-329"></a>

### E-STK-LEDGER-329 · Refresh bins after valuation

`state` · trigger `called-by:update_entries_after.update_bin_data` · applies to Bin · confidence high

For a single entry, find or create its bin and directly save actual quantity and stock value, adding valuation rate only when non-null. The full pass instead finds or creates a bin for every cached item and warehouse and writes floating quantities, values and non-null rates through the projection calculation of [E-STK-LEDGER-015](/kb/rules/e-stk-ledger-1/#e-stk-ledger-015). Finally, if both original keys exist, the original pair was absent from the cache and no active ledger entry remains for it, overwrite actual quantity, stock value and valuation rate of an existing bin with zero through the same projection calculation. Do not create a bin for this reset.

**Conditions**

- The normal writes omit null rates. The final reset overrides any previous rate only for an existing, uncached original pair with no active history.

**Steps**

1. Write ordinary values by the applicable direct or projection-aware path.
2. After completing all cached pairs, apply the original-pair reset only when every reset condition holds.

**Evidence** [stock_ledger.py L2697–2707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2697-L2707) `update_entries_after.update_bin_data`; [stock_ledger.py L2709–2723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2709-L2723) `update_entries_after.update_bin`; [stock_ledger.py L2725–2740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2725-L2740) `update_entries_after.reset_bin_without_stock_ledger_entries`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`; [bin.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L253-L254) `get_projected_qty_term.qty`; [bin.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L18) `<module>`; [utils.py L312–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L312-L319) `get_bin`; [utils.py L322–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L322-L328) `get_or_make_bin`; [utils.py L359–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L359-L372) `_create_bin`

**Tests cited** `TestBin.test_repost_recomputes_projected_qty`, `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestBin.test_repost_resets_bin_without_sle`, `TestBin.test_cancelling_last_entry_resets_bin`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-330"></a>

### E-STK-LEDGER-330 · Reset a bin without history

`state` · trigger `called-by:update_entries_after.reset_bin_without_stock_ledger_entries` · applies to Bin · confidence high

Require both root keys, absence from running balances, no active ledger row for the pair and an existing bin. Only then send zero actual quantity, stock value and valuation rate through the column updater. Do not create a missing bin.

**Conditions**

- Both root identifiers exist and their pair has no running balance.
- There is no active history and the bin already exists.

**Evidence** [stock_ledger.py L2725–2740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2725-L2740) `update_entries_after.reset_bin_without_stock_ledger_entries`

**Tests cited** `TestBin.test_repost_resets_bin_without_sle`, `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_deleting_last_voucher_resets_bin`

---

<a id="e-stk-ledger-331"></a>

### E-STK-LEDGER-331 · Lock the current time bucket

`integration` · trigger `called-by:get_sle_against_current_voucher` · applies to Stock Ledger Entry · confidence high

Prefer supplied posting timestamp, then the named row’s stored timestamp, then combined posting fields. Lock active pair entries at that instant by ascending creation. Require exact creation except during cancellation which includes all active siblings. Force the pair and time index on MariaDB. Save the resolved instant in the arguments and return all columns as dictionary rows.

**Conditions**

- The query does not constrain voucher number.

**Evidence** [stock_ledger.py L2743–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2774) `get_sle_against_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_same_time_entries_keep_bin_value_without_repost`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`, `TestStockLedgerEntry.test_cancel_shifts_same_timestamp_delivery_notes`, `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`, `TestStockLedgerEntry.test_locking_read_of_current_voucher_sle_scans_only_its_item_warehouse`

---

<a id="e-stk-ledger-332"></a>

### E-STK-LEDGER-332 · Validate predecessor comparison

`validation` · trigger `called-by:get_previous_sle_of_current_voucher` · applies to Stock Ledger Entry · confidence high

Use midnight on 1900-01-01 when no posting date exists. Otherwise derive a missing timestamp from posting fields. Allow strictly earlier by default and also earlier-or-equal, later or later-or-equal. Store the resolved timestamp in the input. Missing date overrides even a supplied timestamp.

**Conditions**

- Only the four inequality comparisons are supported.

**Refused when**

- Refuse any other operator and identify the invalid comparison.

**Evidence** [stock_ledger.py L2777–2798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2798) `get_previous_sle_of_current_voucher`

---

<a id="e-stk-ledger-333"></a>

### E-STK-LEDGER-333 · Lock a voucher predecessor

`integration` · trigger `called-by:get_previous_sle_of_current_voucher` · applies to Stock Ledger Entry · confidence high

Choose one active pair row descending by posting timestamp and creation with an update lock. When excluding the current voucher remove its number regardless of type. Otherwise, for strictly earlier comparison with creation and entry identifier outside cancellation, include equal timestamp rows created earlier. Apply no creation restriction to earlier posting times. Return an empty mapping on a miss. Return all columns plus the posting instant as timestamp. The same descending order and single-row limit apply even to later-than comparisons.

**Conditions**

- Creation breaks ties only with both anchors and no cancellation or voucher exclusion.

**Evidence** [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_tie_breaking`, `TestStockLedgerEntry.test_previous_sle_with_clashed_timestamp`, `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`

---

<a id="e-stk-ledger-334"></a>

### E-STK-LEDGER-334 · Find the inclusive preceding balance

`integration` · trigger `called-by:get_previous_sle` · applies to Stock Ledger Entry · confidence high

Set the exclusion name from the supplied ledger reference or blank. Request one descending row through the timestamp inclusive, forwarding lock, extra conditions and report mode. Return an empty mapping when none match. Match active rows in descending posting and creation order, with optional inline serial matching. An equal-time sibling created later can qualify because only the supplied name is excluded.

**Conditions**

- The default read is unlocked.

**Evidence** [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Tests cited** `TestStockLedgerEntry.test_previous_sle_with_clashed_timestamp`, `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`

---

<a id="e-stk-ledger-335"></a>

### E-STK-LEDGER-335 · Filter ledger ranges by stock identity

`integration` · trigger `called-by:get_stock_ledger_entries` · applies to Stock Ledger Entry · confidence high

Apply the supplied timestamp comparison. For each truthy item or warehouse use membership for lists or tuples and equality otherwise. With serial checking enabled by default and a supplied serial, match exact inline text or a whole newline-separated first, last or intermediate serial.

**Conditions**

- An absent key contributes no identity predicate.

**Evidence** [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`

---

<a id="e-stk-ledger-336"></a>

### E-STK-LEDGER-336 · Bound and order ledger ranges

`integration` · trigger `called-by:get_stock_ledger_entries` · applies to Stock Ledger Entry · confidence high

Keep a supplied posting timestamp. Otherwise default missing date to 1900-01-01 at midnight or combine the date and supplied time defaulting to midnight. Exclude the named entry only for strictly later or earlier-or-equal queries. Append extra conditions and restrict project only in report mode with a project. Return active requested fields or all columns plus timestamp, ordered by posting instant then creation in the requested direction with optional limit and update lock. Write the derived timestamp into the input. Defaults are descending order, no limit, no lock and no report filtering. Return dictionary rows.

**Conditions**

- Missing project or report mode skips project filtering.

**Evidence** [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`

**Tests cited** `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`

---

<a id="e-stk-ledger-337"></a>

### E-STK-LEDGER-337 · Load replay rows and simple dependants

`integration` · trigger `called-by:get_sle_entries_by_names` · applies to Stock Ledger Entry · confidence high

For nonempty names fetch full active entries with timestamp under update lock, otherwise return an empty list. A dependency lookup by detail returns only active rows with no dependency of their own, projecting pair and timing fields.

**Conditions**

- Cancelled rows never qualify.

**Evidence** [stock_ledger.py L2943–2957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2943-L2957) `get_sle_entries_by_names`; [stock_ledger.py L2960–2969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2960-L2969) `get_sle_by_voucher_detail_no`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-338"></a>

### E-STK-LEDGER-338 · Find the next linked rate

`integration` · trigger `called-by:get_next_linked_rate_entry` · applies to Stock Ledger Entry · confidence high

For the same pair require active status, rate recalculation and Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice or Subcontracting Receipt. Choose the first later timestamp or later creation at the same timestamp by ascending timestamp and creation. Return null if none.

**Conditions**

- All eligibility tests apply together.

**Evidence** [stock_ledger.py L2972–3001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2972-L3001) `get_next_linked_rate_entry`; [stock_ledger.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L82-L88) `<module>`

---

<a id="e-stk-ledger-339"></a>

### E-STK-LEDGER-339 · Collect unsettled change times

`integration` · trigger `called-by:get_open_repost_datetimes` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Select submitted Queued, In Progress or Failed requests excluding accounting-only work and the supplied name. Include direct pair matches plus transaction requests joined by voucher type and number to matching pair entries. Concatenate nonempty combined request times without deduplication.

**Conditions**

- The transaction join includes cancelled ledger rows.

**Evidence** [stock_ledger.py L3004–3038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3004-L3038) `get_open_repost_datetimes`; [stock_ledger.py L81–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L81-L81) `<module>`

---

<a id="e-stk-ledger-340"></a>

### E-STK-LEDGER-340 · Bound history by creation

`integration` · trigger `called-by:get_prior_ledger_condition` · applies to Stock Ledger Entry · confidence high

With creation use strictly earlier posting instants plus equal instants created strictly earlier. Without creation include all entries through the posting instant.

**Conditions**

- The tie-break requires a truthy creation value.

**Evidence** [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`, `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`

---

<a id="e-stk-ledger-341"></a>

### E-STK-LEDGER-341 · Try a batch balance rate

`calculation` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry · confidence high

Default missing company from the warehouse. For a supplied warehouse and individually valued direct batch, aggregate active entries for the pair and batch. Exclude the exact type and number when voucher number exists and use prior-ledger bounds when timestamp exists. Return any non-null quotient including zero. When a time bound applies, include strictly earlier postings and ties created strictly earlier, allowing all ties without a creation anchor. No separate company predicate applies.

**Conditions**

- The direct batch and warehouse are supplied and the batch has `use_batchwise_valuation` enabled.
- Apply voucher exclusion only with a voucher number and the history bound only with a posting timestamp.
- A non-null aggregate rate ends the lookup, including numeric zero.

**Edge cases**

- The database handles zero denominators.

**Formula**

Rate = sum(`stock_value_difference`) / sum(`actual_qty`).

**Evidence** [stock_ledger.py L3050–3091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3091) `get_valuation_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`

---

<a id="e-stk-ledger-342"></a>

### E-STK-LEDGER-342 · Try bundle valuation

`calculation` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry · confidence high

Default the company from the warehouse. For a direct batch with `use_batchwise_valuation` enabled and a warehouse, divide summed value changes by summed signed units on active matching item, warehouse and batch entries. Exclude the matching voucher type and number only with a supplied number. With a posting instant include earlier postings and only earlier creations at that instant, admitting all ties without a creation anchor. Any non-null aggregate, including zero, wins. Otherwise, given warehouse and bundle, price a synthetic issue of the absolute floating bundle units at the bundle’s own instant, passing the pair and bundle without the caller’s voucher or creation. Return the absolute change per unit directly under [E-STK-LEDGER-411](/kb/rules/e-stk-ledger-4/#e-stk-ledger-411), substituting summed availability for zero units and returning zero if still zero.

**Conditions**

- A non-null direct batch result bypasses bundle pricing. Without both a warehouse and bundle, a direct miss falls through to ordinary history.

**Formula**

Issue quantity = −abs(bundle `total_qty`).

**Evidence** [stock_ledger.py L3050–3091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3091) `get_valuation_rate`; [stock_ledger.py L3093–3113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3093-L3113) `get_valuation_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-343"></a>

### E-STK-LEDGER-343 · Choose historical valuation

`integration` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry · confidence high

Select the latest active nonnegative valuation rate for the pair by descending posting instant then creation. Exclude a matching type and number only when voucher number is supplied. Apply prior-ledger bounds only with posting timestamp. Return a found rate even if zero. This search follows the direct and bundled paths of [E-STK-LEDGER-342](/kb/rules/e-stk-ledger-3/#e-stk-ledger-342). With a timestamp include earlier postings and ties only for strictly earlier creations, allowing every tie when creation is absent.

**Conditions**

- Undated lookup can see the latest entry.

**Evidence** [stock_ledger.py L3115–3142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3115-L3142) `get_valuation_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [stock_ledger.py L3093–3113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3093-L3113) `get_valuation_rate`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`, `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`, `TestStockLedgerEntry.test_undated_rate_lookup_reads_the_latest_entry`

---

<a id="e-stk-ledger-344"></a>

### E-STK-LEDGER-344 · Fall back or require valuation

`validation` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry · confidence high

If enabled, try the first truthy item valuation rate, standard rate or buying price per stock unit. If none resolves, refuse only when zero is disallowed, errors are requested and perpetual inventory is active. Otherwise fall through without an explicit value. After the history searches fail, the defaults enable fallbacks and missing-rate errors and disallow zero. The buying price uses [E-STK-LEDGER-345](/kb/rules/e-stk-ledger-3/#e-stk-ledger-345).

**Conditions**

- The missing-rate exception requires all three flags after lookup failure.

**Refused when**

- Explain that accounting needs a rate, identify item and voucher, suggest a zero allowance or receipt and suggest the item rate with fallbacks or detail costing rate without them.

**Evidence** [stock_ledger.py L3144–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3144-L3190) `get_valuation_rate`; [stock_ledger.py L3050–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3063) `get_valuation_rate`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`, `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`

---

<a id="e-stk-ledger-345"></a>

### E-STK-LEDGER-345 · Convert buying price

`calculation` · trigger `called-by:get_buying_price_per_stock_uom` · applies to Stock Ledger Entry · confidence high

Fetch one buying Item Price for the item and requested currency. Return zero when missing. Otherwise divide its floating list price by the item conversion factor for that price unit. A missing item or identical unit gives a factor of one. Otherwise join conversion details for that unit to the item or its template with the same stock unit, choosing one by ascending `has_variants`. Only if no row exists try the global conversions of [E-STK-LEDGER-467](/kb/rules/e-stk-ledger-4/#e-stk-ledger-467). A falsy final factor becomes one because the missing-factor error is disabled.

**Conditions**

- No date or price-list ordering is specified.

**Edge cases**

- The conversion helper supplies a unit factor for a missing or zero conversion.

**Formula**

Stock-unit price = `price_list_rate` / `conversion_factor`.

**Evidence** [stock_ledger.py L3193–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3193-L3206) `get_buying_price_per_stock_uom`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

---

<a id="e-stk-ledger-346"></a>

### E-STK-LEDGER-346 · Shift the later interval

`calculation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Recombine posting fields and use movement as quantity shift except for Stock Reconciliation which computes its own shift. Update active rows of the same pair strictly later, also including later creations at equal timestamp when creation exists outside cancellation. Stop strictly before the next limiting reconciliation by combined instant then creation.

**Conditions**

- The later row is active and its item and warehouse match.
- At equal posting times only a later creation with a supplied creation anchor outside cancellation qualifies.
- When a limiting reconciliation exists the row must precede it by timestamp and creation.

**Steps**

1. Rebuild the movement timestamp and choose the signed or reconciliation-specific shift.
2. Restrict the update to subsequent active pair rows before the next limiting count, respecting creation order and cancellation.
3. Add the shift to each eligible running quantity.

**Edge cases**

- Cancellation excludes equal posting times because the current pass has already processed the active siblings.

**Formula**

New quantity = stored balance + quantity shift.

**Evidence** [stock_ledger.py L3209–3247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3209-L3247) `update_qty_in_future_sle`; [stock_ledger.py L3453–3458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3453-L3458) `get_datetime_limit_condition`; [stock_ledger.py L2743–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2774) `get_sle_against_current_voucher`; [stock_ledger.py L1465–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1465-L1473) `update_entries_after.process_sle_against_current_timestamp`; [stock_ledger.py L1475–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1475-L1484) `update_entries_after.seed_previous_sle_for_cancellation`

**Tests cited** `TestStockLedgerEntry.test_update_qty_in_future_sle_shifts_same_timestamp_later_entry`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`, `TestStockLedgerEntry.test_cancel_shifts_same_timestamp_delivery_notes`, `TestStockLedgerEntry.test_get_next_stock_reco_respects_creation_order`

---

<a id="e-stk-ledger-347"></a>

### E-STK-LEDGER-347 · Carry standard cost while shifting

`calculation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

For Standard Cost set future stock value to shifted quantity times the standard rate at the incoming posting date. Leave movement differences unchanged. Other methods invoke the value-shift routine. Write quantity after value then execute and validate future availability. Take the first submitted Item Standard Cost for item and company effective on or before the posting date, defaulting that date to today. Order by effective date and then creation descending. Convert a missing rate to floating zero.

**Conditions**

- The direct product applies only to Standard Cost.

**Porting notes**

- Write value first because MariaDB can observe earlier assignments in the same update.

**Formula**

Future value = new quantity × standard rate.

**Evidence** [stock_ledger.py L3247–3273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3247-L3273) `update_qty_in_future_sle`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-348"></a>

### E-STK-LEDGER-348 · Propagate interim value

`calculation` · trigger `called-by:set_value_shift_in_future_sle` · applies to Stock Ledger Entry · confidence high

Without a value shift leave rate, value and queue alone. Otherwise add the shift to stored value and divide by the new quantity unless zero, when the old rate survives. For FIFO or LIFO without serial or batch tracking replace the queue by a single shifted quantity and rate pair.

**Conditions**

- The queue rewrite requires an untracked queue method and nonzero shift.

**Formula**

New value = `stock_value` + shift. New rate = new value / new quantity for nonzero quantity.

**Evidence** [stock_ledger.py L3276–3287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3276-L3287) `set_value_shift_in_future_sle`

**Tests cited** `TestStockLedgerEntry.test_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_fifo_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_issue_after_backdated_receipt_with_pending_repost`

---

<a id="e-stk-ledger-349"></a>

### E-STK-LEDGER-349 · Recover the shifted amount

`calculation` · trigger `called-by:get_value_shift_for_future_sle` · applies to Stock Ledger Entry · confidence high

Without future entries use zero. Otherwise read the active operation’s saved value difference by name. On cancellation negate the most recently created other cancelled entry’s change matching type, number, detail, pair and opposite or zero movement sign. Missing cancellation history contributes zero. Use the unlocked future-entry probe of [E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417). The active lookup uses the name alone and converts a missing change to zero.

**Conditions**

- The sign test requires the quantity product to be nonpositive.

**Formula**

Cancellation shift = −original `stock_value_difference`.

**Evidence** [stock_ledger.py L3290–3299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3290-L3299) `get_value_shift_for_future_sle`; [stock_ledger.py L3302–3321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3302-L3321) `get_stock_value_difference_of_cancelled_entry`; [stock_ledger.py L285–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L285-L287) `make_sl_entries`; [stock_ledger.py L335–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L335-L335) `make_sl_entries`; [stock_controller.py L3192–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3192-L3194) `invalidate_future_sle_cache`; [stock_controller.py L3197–3249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3197-L3249) `future_sle_exists`; [stock_controller.py L3252–3264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3252-L3264) `validate_future_sle_not_exists`; [stock_controller.py L3267–3277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3267-L3277) `get_cached_data`; [stock_controller.py L3280–3287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3280-L3287) `get_voucher_sle_creation`; [stock_controller.py L3290–3296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3290-L3296) `get_sle_entries_against_voucher`; [stock_controller.py L3299–3312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3299-L3312) `get_conditions_to_validate_future_sle`

**Tests cited** `TestStockLedgerEntry.test_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_fifo_transfer_after_cancel_with_pending_repost`

---

<a id="e-stk-ledger-350"></a>

### E-STK-LEDGER-350 · Compute reconciliation shift

`calculation` · trigger `called-by:get_stock_reco_qty_shift` · applies to Stock Ledger Entry · confidence high

Bundles on submission or cancellation and active adjustments use signed movement. Other cancellations use current balance less a truthy previous supplied balance or movement when absent or zero. Other submissions look up the inclusive prior balance excluding the voucher and use the new balance alone if absent. The submission lookup locks the first active pair entry by descending posting instant and creation through the timestamp, excluding every entry with the same voucher number regardless of type. Equal-time creation is unrestricted.

**Conditions**

- The cancellation override requires truthy `previous_qty_after_transaction`.

**Formula**

Submission shift = asserted quantity − preceding balance, treating missing balance as zero.

**Evidence** [stock_ledger.py L3324–3354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3324-L3354) `get_stock_reco_qty_shift`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-351"></a>

### E-STK-LEDGER-351 · Find the next reconciliation

`integration` · trigger `called-by:get_next_reco_datetime_condition` · applies to Stock Ledger Entry · confidence high

Select the earliest active Stock Reconciliation of the pair with different voucher number in timestamp and creation order. Require a later posting timestamp or later creation at equal timestamp, falling back to inclusive timestamp without creation. On MariaDB force the pair index and lock for update. When the first result has batch tracking or a direct batch, repeat with the balance-setting filter. For this retry collect the current nonempty direct batch and all set batch numbers on children of its bundle. Keep rows with a zero batch flag and null or blank batch. With any collected batches also keep a matching direct batch or a bundle whose child in this warehouse is a Stock Reconciliation entry for a collected batch. Retain the original order and one-row limit. A miss leaves no cutoff. Return at most one dictionary with entry name, posting date and time, creation, voucher number, item, batch, bundle, movement quantity and batch flag, or an empty list.

**Conditions**

- Only a truthy batch flag or direct batch on the first result triggers a retry. Without collected batches only ordinary unbatched resets qualify on retry.

**Evidence** [stock_ledger.py L3357–3370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3357-L3370) `get_next_reco_datetime_condition`; [stock_ledger.py L3373–3412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3373-L3412) `get_next_stock_reco`; [stock_ledger.py L3415–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3415-L3416) `is_batch_reco`; [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

**Tests cited** `TestStockLedgerEntry.test_get_next_stock_reco_respects_creation_order`, `TestStockLedgerEntry.test_get_next_stock_reco_uses_locking_read`, `TestStockLedgerEntry.test_locking_read_of_next_stock_reco_scans_only_its_item_warehouse`

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-352"></a>

### E-STK-LEDGER-352 · Limit batch reconciliation scope

`integration` · trigger `called-by:get_balance_setting_reco_condition` · applies to Stock Ledger Entry · confidence high

Gather nonempty direct and bundle child batches. Always allow rows with batch flag zero and blank or null batch. Only with gathered batches also allow a matching direct batch or a bundle with a Stock Reconciliation child for one of those batches in the specified warehouse.

**Conditions**

- Without gathered batches only the unbatched condition remains.

**Evidence** [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_stock_reco`

---

<a id="e-stk-ledger-353"></a>

### E-STK-LEDGER-353 · Select future shortage checks

`validation` · trigger `called-by:validate_negative_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Skip negative bundled reconciliation legs whose detail counts positive units. Explicit negative permission skips remaining checks. Policy permission alone still checks reserved quantity on active negative movements with reserved stock and global negative permission off. Without permission skip nonnegative movements except reconciliation. Explicit permission defaults off.

**Conditions**

- Exclude negative bundled reconciliation legs for a positive detail count and requests that explicitly allow negative stock.
- With policy permission, check reservations only for an active issue with a reservation when global negative permission is off.
- Without permission, scan future balances for issues and reconciliations.

**Settings**

- Stock Settings `allow_negative_stock` exempts even the reservation check on this path.

**Evidence** [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestStockLedgerEntry.test_future_negative_qty_with_precision`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-354"></a>

### E-STK-LEDGER-354 · Reject a later warehouse deficit

`validation` · trigger `called-by:validate_negative_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Take the first raw negative balance among active pair entries from the posting timestamp inclusive excluding this voucher number, ordered by posting instant then creation. Round just this first quantity and pass if absent or no longer negative.

**Conditions**

- After the bundled count exemption, neither explicit nor policy permission may apply and the row must be an issue or a Stock Reconciliation.
- Only a rounded deficit below zero fails.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- If the first raw deficit remains negative at the configured precision, raise `NegativeStockError` and give its unrounded magnitude, item, warehouse, later time and voucher.

**Evidence** [stock_ledger.py L3478–3490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3478-L3490) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3520–3533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3520-L3533) `is_negative_with_precision`; [stock_ledger.py L3536–3555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3536-L3555) `get_future_sle_with_negative_qty`; [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestStockLedgerEntry.test_future_negative_qty_with_precision`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-355"></a>

### E-STK-LEDGER-355 · Reject later batch shortages

`validation` · trigger `called-by:validate_negative_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

For a direct batch compute cumulative signed movements over all its active pair history by posting timestamp then creation. Take one raw negative cumulative result at or beyond the posting time and test its rounded sign. Afterwards validate truthy reserved stock even without a direct batch. The cumulative query includes this voucher and has no same-time creation cutoff.

**Conditions**

- After the bundled count exemption, neither explicit nor policy permission may apply and the row must be an issue or a Stock Reconciliation. The pair check must have passed.
- A batch failure requires a direct batch and negative rounded cumulative quantity.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- Reject a deficit with batch, warehouse, raw magnitude, posting time and voucher.

**Porting notes**

- The outer limiting query specifies no independent order.

**Evidence** [stock_ledger.py L3492–3508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3492-L3508) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3520–3533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3520-L3533) `is_negative_with_precision`; [stock_ledger.py L3558–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3558-L3581) `get_future_sle_with_negative_batch_qty`; [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

---

<a id="e-stk-ledger-356"></a>

### E-STK-LEDGER-356 · Protect current reservations

`validation` · trigger `called-by:validate_reserved_stock` · applies to Stock Ledger Entry · confidence high

Read current balance for the pair without a historical date and subtract supplied reserved units defaulting to zero. Round at float precision and allow a zero or positive result. Require Item read permission. Use current date and time to select the latest active pair row through that instant by descending posting then creation, without a lock. No row gives zero.

**Conditions**

- Under [E-STK-LEDGER-353](/kb/rules/e-stk-ledger-3/#e-stk-ledger-353) an explicit allowance or the bundled count exemption bypasses this check. Policy permission checks only active reserved issues when global permission is off. Otherwise require reserved units after the issue or reconciliation checks pass.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- Report required units, item, warehouse and current date and time when reservations exceed stock.
- Deny the current balance lookup without Item read access.

**Formula**

Free quantity = rounded(current balance − `reserved_stock`).

**Evidence** [stock_ledger.py L3584–3598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3584-L3598) `validate_reserved_stock`; [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [utils.py L136–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L160) `_get_stock_balance`; [utils.py L182–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L182-L188) `_get_stock_balance`; [stock_ledger.py L3507–3508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3507-L3508) `validate_negative_qty_in_future_sle`; [utils.py L161–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L161-L164) `_get_stock_balance`; [utils.py L180–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L180-L181) `_get_stock_balance`; [utils.py L205–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L205-L208) `_get_stock_balance`

---

<a id="e-stk-ledger-357"></a>

### E-STK-LEDGER-357 · Protect reserved serials

`validation` · trigger `called-by:validate_reserved_serial_nos` · applies to Stock Ledger Entry · confidence high

Look up serial reservation details for the pair and requested serials. Intersect supplied serials with returned keys and allow the operation when empty. Join submitted Stock Reservation Entries in Serial and Batch mode for this pair with delivered quantity below reserved quantity to children by parent. Limit children to the supplied serials only when the list is nonempty. Build the serial-to-reservation map in ascending child creation order, keeping the last repeated key. The set intersection gives no guaranteed order for the example.

**Conditions**

- A nonempty intersection is required to block.

**Refused when**

- When any requested serial is reserved, require release before use and show one conflicting serial and its linked reservation.

**Evidence** [stock_ledger.py L3601–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3601-L3614) `validate_reserved_serial_nos`; [stock_reservation_entry.py L1195–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1195-L1220) `get_sre_reserved_serial_nos_details`

---

<a id="e-stk-ledger-358"></a>

### E-STK-LEDGER-358 · Protect reserved batches

`validation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Ledger Entry · confidence high

Only when batch reservations exist, fetch automated batch availability for the pair at the current instant. For each requested batch default missing available and reserved amounts to zero. Round their difference and permit deficits through 0.0001 in magnitude. Stop immediately on an empty reservation map. Use [E-STK-LEDGER-462](/kb/rules/e-stk-ledger-4/#e-stk-ledger-462) through [E-STK-LEDGER-466](/kb/rules/e-stk-ledger-4/#e-stk-ledger-466) to obtain the quantities, including the additional subtraction even where automatic availability already accounts for reservations.

**Conditions**

- Only a nonempty reservation map starts availability checks. Refuse the first requested batch whose rounded difference is negative with magnitude strictly above 0.0001.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- Report the shortfall, batch, warehouse and current instant when beyond tolerance.

**Formula**

Free batch units = rounded(available − reserved).

**Evidence** [stock_ledger.py L3617–3643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3643) `validate_reserved_batch_nos`

---

<a id="e-stk-ledger-359"></a>

### E-STK-LEDGER-359 · Resolve negative stock permission

`permission` · trigger `called-by:is_negative_stock_allowed` · applies to Stock Ledger Entry · confidence high

Permit negative stock when the global switch is enabled or when an item is provided and its cached switch converts to a nonzero integer. Otherwise deny the exemption.

**Conditions**

- A global allowance suffices. Otherwise a supplied item must have a nonzero integer allowance.

**Settings**

- Stock Settings and Item `allow_negative_stock` are additive permissions.

**Evidence** [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestStockLedgerEntry.test_negative_fifo_valuation`

---

<a id="e-stk-ledger-360"></a>

### E-STK-LEDGER-360 · Recognize an internal receipt

`validation` · trigger `called-by:is_internal_transfer` · applies to Stock Ledger Entry · confidence high

Read only the voucher header. Return true when the supplier is internal and the represented company equals the voucher company. Otherwise return no affirmative result.

**Conditions**

- Both header conditions must hold.

**Evidence** [stock_ledger.py L3702–3711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3702-L3711) `is_internal_transfer`

**Tests cited** `TestStockLedgerEntry.test_internal_transfer_check_reads_only_the_receipt_header`

---
