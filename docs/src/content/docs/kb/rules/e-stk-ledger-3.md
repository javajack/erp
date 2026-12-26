---
title: "E-STK-LEDGER: rules 247 to 367"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-247"></a>

### E-STK-LEDGER-247 · Defer dimension checks by voucher

`state` · trigger `called-by:make_sl_entries; called-by:StockEntry.update_stock_ledger (run_pending_dimension_checks)` · applies to Stock Ledger Entry · confidence high

Submitted rows are appended to a request-local list keyed by the voucher type and number of the first row. Unless the caller asked to defer, the whole list is removed at once and each entry checks its future inventory dimension balance, which does nothing for cancelled or inward entries or without dimensions. A Stock Entry submission defers this when posting the source legs, so the check runs after the target legs are posted; it also drains the list explicitly, which covers a voucher with no target legs. An empty batch changes nothing.

**Conditions**

- A deferred list waits for a later batch of the same voucher or an explicit run.

**Porting notes**

- The pending list lives in request memory, so it must be run within the same request as the posting.

**Evidence** [stock_ledger.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L338-L345) `validate_future_dimension_balances`; [stock_ledger.py L348–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L348-L350) `run_pending_dimension_checks`; [stock_ledger.py L353–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L353-L357) `get_pending_dimension_checks`; [stock_entry.py L3389–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3389-L3402) `StockEntry.update_stock_ledger`; [stock_ledger_entry.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L132-L142) `StockLedgerEntry.validate_future_dimension_balance_after_voucher`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-248"></a>

### E-STK-LEDGER-248 · Replay a current voucher

`state` · trigger `called-by:make_sl_entries, for stock items only` · applies to Stock Ledger Entry · confidence high

For nonzero movement or Stock Reconciliation default missing posting date to today. Unless this is a landed-cost cancellation, value the current entry using pair, date, time, voucher, entry name, creation, reservations and cancellation controls. Then shift future quantities even for a landed-cost cancellation. The landed-cost bypass tests the row cancellation marker, whereas the replay receives the separate batch cancellation argument. The shift receives the caller’s negative-stock choice.

**Conditions**

- The shift requires a movement or reconciliation. The replay exemption requires both cancellation and landed cost.

**Evidence** [stock_ledger.py L360–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L360-L387) `repost_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_update_qty_in_future_sle_shifts_same_timestamp_later_entry`, `TestStockLedgerEntry.test_cancel_shifts_same_timestamp_delivery_notes`

---

<a id="e-stk-ledger-249"></a>

### E-STK-LEDGER-249 · Cancel around open replay

`validation` · trigger `called-by:make_sl_entries for a batch whose first row is a cancellation` · applies to Stock Ledger Entry · confidence high

Before a voucher is cancelled, one submitted Repost Item Valuation with the same voucher type and number and `recreate_stock_ledgers` off is looked up. If its status is In Progress, the cancellation is refused. If it is Queued, its status is set to Skipped in memory and the request is then cancelled ignoring permissions; setting the status first lets the request's own guard, which refuses cancelling Queued or In Progress requests, pass. Cancelling the request also removes its progress files. Any other status, or no request, has no effect.

**Conditions**

- The first row requests cancellation and a matching request exists.

**Refused when**

- If the matching repost is In Progress, block cancellation and explain that the original submission is still being processed.

**Edge cases**

- Only one matching request is examined and no order is specified, so with several requests the outcome depends on which one the database returns.

**Evidence** [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [repost_item_valuation.py L421–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L421-L427) `RepostItemValuation.check_pending_repost_against_cancelled_transaction`; [repost_item_valuation.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L368-L369) `RepostItemValuation.on_cancel`

**Tests cited** `TestStockLedgerEntry.test_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_fifo_transfer_after_cancel_with_pending_repost`

---

<a id="e-stk-ledger-250"></a>

### E-STK-LEDGER-250 · Submit the ledger record

`posting` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

The row is turned into a Stock Ledger Entry, permissions are bypassed, the deferral flag and the negative stock and landed cost options are set on it, and it is submitted, so the entry's validation and submit checks run and any refusal there stops the voucher. Submission includes the stock freeze date check and, except for landed cost reposts and adjustment entries without a bundle, serial and batch processing. Only for a Stock Reconciliation row that supplies `creation_time` is the creation timestamp overwritten after submission.

**Conditions**

- The option flags default false.

**Open questions**

- No code in the application was found that supplies `creation_time`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receipt | Issue | Voucher-supplied quantity and valuation inputs | The submitted arguments carry cancellation state. |

**Evidence** [stock_ledger.py L438–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L438-L453) `make_entry`; [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`

---

<a id="e-stk-ledger-252"></a>

### E-STK-LEDGER-252 · Walk the work list and checkpoint each pass

`state` · trigger `called-by:repost_future_sle, run by repost_sl_entries when a Repost Item Valuation request is processed` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

The replay starts at the request's saved `current_index`, or zero, and repeats while the index is below the length of the work list. Each pass validates the current row and runs a valuation over it with its coordinates and `creation`, the whole list, the request, the affected transactions, resume cursors, coverage ends and pending pairs, plus the caller's zero-rate, negative-stock and landed cost voucher flags. Afterwards the index advances by one, or jumps to the list length for a merged run; resume cursors are emptied, affected transactions are united, the run's coverage ends replace the earlier ones and are handed to the next pass, covered dependent requests are retired, and a checkpoint is written. That final call passes no cursors or pending pairs, so both are saved empty.

**Conditions**

- Coverage ends accumulate across the passes of one job.
- A request whose saved index already equals the list length runs no pass.

**Steps**

1. Take the start index from the request.
2. Validate the row and value it.
3. Advance the index, merge results, retire covered requests and save progress.

**Evidence** [stock_ledger.py L485–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L485-L521) `repost_future_sle`; [stock_ledger.py L827–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L827-L829) `get_current_index`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestRepostItemValuation.test_pending_item_wh_is_reposted_in_the_same_pass`, `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`, `TestRepostItemValuation.test_resumed_repost_keeps_its_first_start_time`

---

<a id="e-stk-ledger-253"></a>

### E-STK-LEDGER-253 · Retire covered dependent requests

`state` · trigger `called-by:repost_future_sle, run by repost_sl_entries when a Repost Item Valuation request is processed` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

After a pass, for each dependent pair with a start instant, other submitted Queued `Item and Warehouse` requests of that pair are set to Skipped by a direct update when their posting instant is at or after that start and they were created no later than the run's start time (the current time if none was recorded). When the pair also has a coverage end, only requests with `skip_unchanged_entries` equal to 1 and a posting instant strictly before the end are skipped. Transaction based requests, the running request itself, earlier requests and newer requests are left alone. Nothing happens without a request or dependent pairs.

**Conditions**

- Both a request and dated dependent work are required.

**Evidence** [stock_ledger.py L536–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L536-L575) `skip_reposts_covered_by_dependant_repost`; [stock_ledger.py L578–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L578-L581) `get_reposted_till_condition`; [repost_item_valuation.py L507–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L507-L508) `RepostItemValuation.get_repost_started_at`

**Tests cited** `TestRepostItemValuation.test_dependant_repost_keeps_requests_queued_after_start`, `TestRepostItemValuation.test_skip_later_repost_covered_by_manufacture_dependant`, `TestRepostItemValuation.test_repost_covering_earlier_date_is_not_skipped`

---

<a id="e-stk-ledger-254"></a>

### E-STK-LEDGER-254 · Bound worker-local memory

`automation` · trigger `called-by:update_entries_after.update_data_in_repost` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Remove document-cache keys from the local dictionary when present. If the message log exceeds 50 retain only the newest 50 so failure reporting still has context. Run garbage collection.

**Conditions**

- Remove a cache entry only when present and truncate the message history only above 50 entries.

**Evidence** [stock_ledger.py L584–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L584-L605) `release_reposting_memory`; [stock_ledger.py L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L65-L65) `<module>`

---

<a id="e-stk-ledger-255"></a>

### E-STK-LEDGER-255 · Checkpoint replay progress

`state` · trigger `called-by:repost_future_sle; called-by:update_entries_after.update_data_in_repost` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Write affected transactions, last entries and bounds keyed by stringified pairs, pending list and original start to the checkpoint. Persist index, JSON item list, list length and file link together. Commit outside tests before broadcasting the request name, index and total to its progress channel. The writer assumes a request object. The progress event is `item_reposting_progress` scoped by request type and name.

**Conditions**

- Missing cursor and bound maps become empty maps and missing pending work becomes an empty list.

**Steps**

1. Encode the remaining work, dependent transactions, cursors, coverage and starting instant in the checkpoint.
2. Persist the request index, list, total and file reference as a unit.
3. Commit outside tests before publishing progress.

**Edge cases**

- The data written here has no `gl_reposting_vouchers` member, so writing a progress checkpoint discards a saved accounting voucher list.
- The function cannot run without a request object.

**Porting notes**

- The commit persists the ledger writes of the pass together with the checkpoint, so a later failure does not undo them.

**Evidence** [stock_ledger.py L608–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L608-L654) `update_args_in_repost_item_valuation`; [stock_ledger.py L820–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L820-L824) `save_gl_reposting_vouchers`

**Tests cited** `TestRepostItemValuation.test_queue_progress_serialization`, `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`, `TestRepostItemValuation.test_rolled_back_checkpoint_keeps_the_saved_reposting_data`

---

<a id="e-stk-ledger-256"></a>

### E-STK-LEDGER-256 · Rotate durable checkpoints

`state` · trigger `called-by:update_args_in_repost_item_valuation; called-by:save_gl_reposting_vouchers (through write_reposting_data_file)` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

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

`integration` · trigger `called-by:write_reposting_data_file` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Save compressed content in a private File attached to the request’s `reposting_data_file` field ignoring permissions. Form the gzip JSON filename from scrubbed type and name joined by a hyphen. Return the URL.

**Evidence** [stock_ledger.py L699–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L699-L714) `create_file`

**Tests cited** `TestRepostItemValuation.test_reposting_data_file_is_read_as_bytes`

---

<a id="e-stk-ledger-258"></a>

### E-STK-LEDGER-258 · Require complete replay coordinates

`validation` · trigger `called-by:repost_future_sle, run by repost_sl_entries when a Repost Item Valuation request is processed` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Before each pass the current work row is checked for `item_code`, `warehouse`, `posting_date` and `posting_time`, in that order, and the first one that is null or an empty string stops the replay. Other falsy values pass.

**Conditions**

- Any missing coordinate stops processing.

**Refused when**

- Identify the first missing field as required for replay.

**Evidence** [stock_ledger.py L717–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L717-L721) `validate_item_warehouse`; [stock_ledger.py L486–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L486-L487) `repost_future_sle`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-259"></a>

### E-STK-LEDGER-259 · Resolve the replay work list

`integration` · trigger `called-by:repost_future_sle; called-by:create_item_wise_repost_entries; called-by:Repost Item Valuation validations (recreate-ledger and closed-period checks)` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

When `repost_future_sle` receives no list, or an empty one, it resolves the list before loading any checkpoint: the request's saved `items_to_be_repost` JSON is decoded, and if that is empty and both voucher type and number are given, the voucher's ledger rows are read grouped by item and warehouse, ordered by creation ascending, with posting date, time, instant and creation; otherwise the list is empty. The function would prefer a list carried in supplied checkpoint data, but this caller passes empty data and the progress checkpoint does not store the list. A nonempty supplied list is used as is. When no work results, the replay returns without doing anything.

**Conditions**

- The voucher query does not exclude cancelled rows.

**Porting notes**

- The query selects nongrouped timestamps without an aggregate.

**Evidence** [stock_ledger.py L456–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L456-L480) `repost_future_sle`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [stock_ledger.py L622–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L622-L629) `update_args_in_repost_item_valuation`

**Tests cited** `TestRepostItemValuation.test_create_repost_entry_for_cancelled_document`

---

<a id="e-stk-ledger-260"></a>

### E-STK-LEDGER-260 · Restore replay collections

`integration` · trigger `called-by:repost_future_sle; called-by:Repost Item Valuation (affected transactions and coverage lookups)` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

The three restore helpers load the request's checkpoint file when no data was supplied and a file is referenced. Affected transactions become a set of tuples; resume cursors are returned as a mapping with their stored string keys; coverage ends are returned with the string keys evaluated back into item and warehouse pairs. A missing member gives an empty set or mapping, and the replay entry point applies the same empty defaults before it tests whether work remains.

**Conditions**

- Missing files are read only when a reference is present.

**Evidence** [stock_ledger.py L745–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L745-L752) `get_affected_transactions`; [stock_ledger.py L755–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L755-L762) `get_item_wh_wise_last_posted_sle_from_reposting_data`; [stock_ledger.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L765-L774) `get_item_wh_reposted_till_from_reposting_data`; [stock_ledger.py L474–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L474-L478) `repost_future_sle`

**Tests cited** `TestRepostItemValuation.test_queue_progress_serialization`

---

<a id="e-stk-ledger-261"></a>

### E-STK-LEDGER-261 · Require readable progress

`validation` · trigger `called-by:repost_future_sle (before the empty-work test); called-by:the restore helpers, get_saved_gl_reposting_vouchers and save_gl_reposting_vouchers` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Locate a File by URL and progress field. Read undecoded bytes, encoding text as UTF-8 if necessary. Decompress gzip, decode UTF-8, parse JSON and apply framework JSON parsing.

**Conditions**

- A referenced checkpoint must exist and decode successfully.

**Refused when**

- Refuse missing files and request restart to avoid omitting accounting transactions.
- Refuse corrupt compressed or JSON data and require restart for the same reason.

**Evidence** [stock_ledger.py L777–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L809) `get_reposting_data`; [stock_ledger.py L471–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L471-L472) `repost_future_sle`

**Tests cited** `TestRepostItemValuation.test_missing_or_corrupt_reposting_data_file_fails_loudly`, `TestRepostItemValuation.test_reposting_data_file_is_read_as_bytes`

---

<a id="e-stk-ledger-262"></a>

### E-STK-LEDGER-262 · Preserve accounting replay order

`state` · trigger `called-by:the accounting ledger reposting in accounts/utils.py` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Return an empty voucher list without a request, file or stored list. Otherwise restore ordered voucher tuples. When saving replace the voucher list in existing checkpoint data or a fresh mapping, write a new checkpoint and persist its link.

**Conditions**

- The save path preserves other existing checkpoint fields.

**Evidence** [stock_ledger.py L812–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L812-L817) `get_saved_gl_reposting_vouchers`; [stock_ledger.py L820–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L820-L824) `save_gl_reposting_vouchers`

**Tests cited** `TestRepostItemValuation.test_gl_repost_progress`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`

---

<a id="e-stk-ledger-263"></a>

### E-STK-LEDGER-263 · Initialize valuation context

`state` · trigger `called-by:make_sl_entries (through repost_current_voucher); called-by:repost_future_sle (reposting)` · applies to Stock Ledger Entry · confidence high

Default the work index to zero, verbose reporting on, zero permission and landed cost off and forced negative permission unspecified. Copy a truthy entry identifier to name and derive company from the cached warehouse. Read integer float precision or two, ledger stock value precision and current item settings. A truthy override permits negative stock, otherwise use global or item policy even for explicit false. Reuse a nonempty affected transaction set or create a new set and initialize the run’s caches, exceptions and dependency collections. Seed history unless cancelled or resuming a request with nonempty cursors, then build.

**Conditions**

- Only a truthy entry identifier replaces name. Falsy request and work-list arguments become absent.
- A cancellation or the combination of a request and populated resume cursors suppresses initial seeding.

**Settings**

- Database `float_precision` falls back to 2. Resolve currency precision from the ledger `stock_value` field under [E-STK-LEDGER-425](/kb/rules/e-stk-ledger-4/#e-stk-ledger-425).

**Edge cases**

- In forward replay the previous-balance cache is emptied again when the queue is initialized, so the initial seed there only fills the warehouse state.

**Evidence** [stock_ledger.py L861–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L861-L904) `update_entries_after.__init__`; [stock_ledger.py L937–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L937-L941) `update_entries_after.set_precision`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [stock_ledger.py L1014–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1014-L1014) `update_entries_after.initialize_reposting`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-264"></a>

### E-STK-LEDGER-264 · Follow each dependent item’s policy

`defaulting` · trigger `called-by:update_entries_after.__init__; called-by:update_entries_after.process_sle (every entry)` · applies to Stock Ledger Entry · confidence high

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

**Edge cases**

- The cutoff is the posting instant of the run's starting arguments, not of the entry being valued, and the cached amount is reused for later entries of the pair.

**Formula**

Available reservation = sum(`reserved_qty`) − sum(`delivered_qty`) − sum(`transferred_qty`) − sum(`consumed_qty`).

**Evidence** [stock_ledger.py L914–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L914-L935) `update_entries_after.get_reserved_stock`

---

<a id="e-stk-ledger-266"></a>

### E-STK-LEDGER-266 · Seed prior warehouse amounts

`defaulting` · trigger `called-by:make_sl_entries (through repost_current_voucher); called-by:repost_future_sle (reposting)` · applies to Stock Ledger Entry · confidence high

Ensure warehouse state exists and stop when pending ledger work is already populated. Otherwise look up the preceding entry of the current voucher and cache a found entry by pair. Seed floating balance, rate and value, previous value or zero, decoded queue or empty list and zero change. For the lookup lock the latest active matching pair row by descending posting instant then creation strictly before the anchor. Include earlier creations at the same instant only with both creation and a ledger identifier outside cancellation. Store the selected row or empty mapping on warehouse state. Missing amounts convert to zero.

**Conditions**

- The seed runs only before ledger work is populated.

**Evidence** [stock_ledger.py L943–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L943-L984) `update_entries_after.initialize_previous_data`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`

---

<a id="e-stk-ledger-267"></a>

### E-STK-LEDGER-267 · Choose current or forward processing

`state` · trigger `called-by:update_entries_after.build` · applies to Stock Ledger Entry · confidence high

With an `sle_id` the run processes only the current timestamp and then updates the bins only when no later entry exists for the voucher's pairs. Without one it restores and sorts the cursors, initializes the forward queue, replays it, updates the bins, clears the voucher-level working state and writes progress with no counts, so both voucher counters become zero when a request exists. In either mode collected stock shortages are raised only after all of this. How the bins are refreshed is described by [E-STK-LEDGER-329](/kb/rules/e-stk-ledger-3/#e-stk-ledger-329).

**Conditions**

- An entry identifier selects the current path.

**Steps**

1. Use the entry identifier to select current voucher processing or forward replay.
2. Refresh a current bin only when there is no later work. For a forward pass restore the cursors, process the queue, refresh the bin and persist progress.
3. Raise any collected shortages after processing.

**Porting notes**

- In a forward replay the progress write commits outside tests before the shortages are raised, so the refusal does not undo the revalued entries.

**Evidence** [stock_ledger.py L986–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L986-L1003) `update_entries_after.build`; [stock_ledger.py L1361–1384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1361-L1384) `update_entries_after.update_data_in_repost`

**Tests cited** `TestStockLedgerEntry.test_same_time_entries_keep_bin_value_without_repost`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-268"></a>

### E-STK-LEDGER-268 · Initialize forward cursors

`defaulting` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Restore serialized pair keys and cursor mappings if present or seed the initial pair with date, time, combined timestamp and creation. Sort pending work by posting instant. Reset queue, batch, seen sets, balances and lookup caches while copying coverage. Enable unchanged-entry skipping only when the request sets it. Resume points retain the supplied timestamp or combine date and time.

**Conditions**

- Saved cursors replace the initial pair.

**Settings**

- Request `skip_unchanged_entries` enables early stopping.

**Evidence** [stock_ledger.py L1005–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1005-L1023) `update_entries_after.initialize_reposting`; [stock_ledger.py L1025–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1025-L1044) `update_entries_after.get_item_wh_wise_last_posted_sle`; [stock_ledger.py L832–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L832-L843) `get_resume_point`

**Tests cited** `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-269"></a>

### E-STK-LEDGER-269 · Drain eligible queued rows

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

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

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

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

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Track the maximum requested walk start per pair. A new start earlier than a pause pulls the resume timestamp and cursor back to that start. Skip queued entries strictly before the resume timestamp. When processing resumes remove the pause and reload the predecessor with entry identifier. For an unseen unpaused pair load it without that added identifier.

**Conditions**

- A pair with cached prior state and no pause keeps that state.

**Evidence** [stock_ledger.py L1103–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1103-L1110) `update_entries_after.prepare_item_wh_for_entry`; [stock_ledger.py L1112–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1112-L1125) `update_entries_after.mark_walk_start`; [stock_ledger.py L1127–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1127-L1129) `update_entries_after.is_paused`

**Tests cited** `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`

---

<a id="e-stk-ledger-272"></a>

### E-STK-LEDGER-272 · Decide when replay settles

`validation` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Each balance-reset entry's instant is remembered per pair, even when skipping is off. The walk never settles without the request's skip option, or when the entry is at or before the pair's recorded walk start; a pair with no recorded start uses the entry's own instant and so does not settle. Past the start, a balance reset settles the pair at once, and any other entry settles it only when its recalculated balance equals the balance it held before and no ledger shift is pending.

**Conditions**

- The request permits skipping unchanged entries and the movement is strictly after the walk start.
- A qualifying reset suffices. Other movements require equality of saved and recalculated balances and absence of a shift.

**Evidence** [stock_ledger.py L1131–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1131-L1148) `update_entries_after.is_settled`

---

<a id="e-stk-ledger-273"></a>

### E-STK-LEDGER-273 · Identify balance-reset reconciliations

`validation` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Exclude other voucher types, adjustment rows, batch tracking, direct batches, inline serials and populated inventory dimensions. A remaining nonserial reconciliation resets the balance. A serial one requires disabled individual pricing and must not be a bundled detail whose full-count switch is off.

**Conditions**

- A bundled row with falsy `reconcile_all_serial_batch` is a specific count.

**Evidence** [stock_ledger.py L1150–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1150-L1160) `update_entries_after.is_balance_reset`; [stock_ledger.py L1163–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1163-L1167) `update_entries_after.is_specific_serial_batch_count`

---

<a id="e-stk-ledger-274"></a>

### E-STK-LEDGER-274 · Compare saved balances

`validation` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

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

`validation` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Cache matching work-list timestamps, combining date and time if needed, plus open repost times excluding this request. Ignore changes after the candidate. With no remaining change the ledger is unshifted. Otherwise it remains shifted unless a recorded reset strictly follows the latest remaining change. Open work includes submitted Queued, In Progress or Failed stock requests for the pair, including transaction matches joined through cancelled rows. See [E-STK-LEDGER-339](/kb/rules/e-stk-ledger-3/#e-stk-ledger-339).

**Conditions**

- A reset at the same instant does not clear the shift.

**Evidence** [stock_ledger.py L1196–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1196-L1202) `update_entries_after.is_ledger_shifted`; [stock_ledger.py L1204–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1204-L1215) `update_entries_after.get_change_datetimes`; [stock_ledger.py L3004–3038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3004-L3038) `get_open_repost_datetimes`; [stock_ledger.py L81–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L81-L81) `<module>`

---

<a id="e-stk-ledger-276"></a>

### E-STK-LEDGER-276 · Pause until linked pricing resumes

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Cache each pair’s next linked-rate search by posting and creation position. Reuse from the search origin up to but excluding the next hit, or indefinitely for a miss. Pause until the next hit timestamp or maximum datetime, drop running balance and retain the earliest coverage end. Store the next hit as resume cursor or remove the cursor on a miss. The next hit is the earliest active pair row strictly later by posting instant then creation with recalculation enabled on Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice or Subcontracting Receipt.

**Conditions**

- A position before the cache origin or reaching its hit requires a new search.

**Evidence** [stock_ledger.py L1217–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1217-L1232) `update_entries_after.pause_item_wh`; [stock_ledger.py L1234–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1234-L1249) `update_entries_after.get_next_linked_rate_entry`; [stock_ledger.py L2972–3001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2972-L3001) `get_next_linked_rate_entry`; [stock_ledger.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L82-L88) `<module>`

---

<a id="e-stk-ledger-277"></a>

### E-STK-LEDGER-277 · Introduce pending pairs in time order

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

While ledger work is empty or the next pending timestamp is no later than the ledger head, remove a pending pair and register its start. Skip pairs already included. Otherwise enqueue their future rows and save the pending position before first processing. Clear the prefetched window if anything started.

**Conditions**

- Already dependent pairs are not enqueued twice.

**Evidence** [stock_ledger.py L1251–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1251-L1275) `update_entries_after.start_pending_item_wh`

**Tests cited** `TestRepostItemValuation.test_pending_item_wh_is_reposted_in_the_same_pass`, `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`, `TestRepostItemValuation.test_transfer_target_queued_before_the_transfer_is_reposted_once`

---

<a id="e-stk-ledger-278"></a>

### E-STK-LEDGER-278 · Bound replay reads

`integration` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Sort roots by posting timestamp then creation. Queue only identity, pair and time fields from inclusive ascending future lookup without serial checking. Pop an already cached full row when present. Otherwise request the current name and eligible unseen unpaused rows from the next 500 minus one positions. Load only missing details, retain this window and return the requested row or null. The identity scan is unlocked. Full rows are read under update lock by name with cancellation excluded. The window has no backfill for filtered peek positions.

**Conditions**

- A cached hit bypasses the batch read.

**Evidence** [stock_ledger.py L1277–1295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1277-L1295) `update_entries_after.get_sle_to_repost`; [stock_ledger.py L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L60-L60) `<module>`; [stock_ledger.py L1297–1304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1297-L1304) `update_entries_after.sort_sles`; [stock_ledger.py L1404–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1404-L1410) `update_entries_after.get_future_entries_to_repost`; [stock_ledger.py L69–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L69-L77) `<module>`; [stock_ledger.py L2943–2957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2943-L2957) `get_sle_entries_by_names`; [stock_ledger.py L2960–2969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2960-L2969) `get_sle_by_voucher_detail_no`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-279"></a>

### E-STK-LEDGER-279 · Expand manufacturing dependencies

`integration` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

For Manufacture or Repack Stock Entry follow active positive entries of the voucher with a different dependent detail reference. Otherwise follow the supplied dependent detail. Add secondary receipt outputs for Subcontracting Receipt. Mark each start and enqueue only new pairs. For new manufacturing dependencies retain the first posting timestamp or combined date and time for coverage. Expansion runs only for a populated dependent detail. The ordinary detail query requires an active ledger row with that detail and no further dependency, without a voucher filter. Secondary rows follow [E-STK-LEDGER-280](/kb/rules/e-stk-ledger-3/#e-stk-ledger-280).

**Conditions**

- Already registered pairs do not generate another walk.

**Evidence** [stock_ledger.py L1306–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1306-L1339) `update_entries_after.include_dependant_sle_in_reposting`; [stock_ledger.py L1412–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1412-L1433) `update_entries_after.get_incoming_sles_of_entry`; [stock_ledger.py L1091–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1091-L1095) `update_entries_after.repost_stock_ledgers`; [stock_ledger.py L2943–2957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2943-L2957) `get_sle_entries_by_names`; [stock_ledger.py L2960–2969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2960-L2969) `get_sle_by_voucher_detail_no`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_fifo_dependent_consumption`, `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`, `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`

---

<a id="e-stk-ledger-280"></a>

### E-STK-LEDGER-280 · Find secondary outputs

`integration` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Find Subcontracting Receipt Item rows of this voucher referencing the dependent detail. With none return empty. Otherwise return pair and timing fields for active ledger entries of the same voucher and those details.

**Conditions**

- Only matching secondary detail names qualify.

**Evidence** [stock_ledger.py L1436–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1436-L1454) `update_entries_after.get_secondary_item_sles_of_receipt`

---

<a id="e-stk-ledger-281"></a>

### E-STK-LEDGER-281 · Maintain replay cursors

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Stock Ledger Entry · confidence high

Normalize mapping rows then process each entry. If ledger and pending queues are both empty clear the entire cursor map, otherwise replace this pair’s cursor. Resetting a pass also clears the pending ledger list, prefetched window and previous balances.

**Conditions**

- Only outstanding work needs resume cursors.

**Evidence** [stock_ledger.py L1341–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1341-L1346) `update_entries_after.repost_stock_ledger_entry`; [stock_ledger.py L1348–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1348-L1353) `update_entries_after.update_item_wh_wise_last_posted_sle`; [stock_ledger.py L1355–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1355-L1359) `update_entries_after.reset_vouchers_and_idx`

**Tests cited** `TestRepostItemValuation.test_started_pending_item_wh_is_kept_for_resume`

---

<a id="e-stk-ledger-282"></a>

### E-STK-LEDGER-282 · Broadcast and commit replay counts

`state` · trigger `called-by:update_entries_after forward replay (repost of a Repost Item Valuation request)` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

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

### E-STK-LEDGER-283 · Unused helpers for fixed-time corrections

`integration` · trigger `no caller found in the application` · applies to Stock Ledger Entry · confidence medium

The reconciliation predicate is true only for Stock Reconciliation with `set_posting_time` equal to 1 and no batch, serial or bundle. The future repair lookup starts from the warehouse’s previous entry or from the item and warehouse alone when absent and materializes the subsequent rows. Use strictly later active rows ordered by posting time and creation ascending with an update lock and serial matching disabled. Without prior history the time origin defaults to midnight on 1900-01-01.

**Conditions**

- Tracked entries fail the fixed-time predicate.

**Edge cases**

- Neither `has_stock_reco_with_serial_batch` nor `get_future_entries_to_fix` has a caller in the application, so a port need not reproduce them.

**Evidence** [stock_ledger.py L1456–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1456-L1463) `update_entries_after.has_stock_reco_with_serial_batch`; [stock_ledger.py L1486–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1486-L1492) `update_entries_after.get_future_entries_to_fix`; [stock_ledger.py L2636–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2636-L2640) `update_entries_after.get_sle_before_datetime`; [stock_ledger.py L2642–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2642-L2644) `update_entries_after.get_sle_after_datetime`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

---

<a id="e-stk-ledger-284"></a>

### E-STK-LEDGER-284 · Restore cancellation predecessors

`state` · trigger `called-by:update_entries_after.process_sle_against_current_timestamp` · applies to Stock Ledger Entry · confidence high

The entries at the current timestamp are read with an update lock: active rows of the item and warehouse at the exact posting instant, ordered by creation, restricted to the given `creation` unless the run is a cancellation. The stored `posting_datetime` of the named row is used when the arguments carry none, else date and time are combined. On cancellation the previous balance is seeded first, anchored on the first returned row or, if none, on the arguments: unless the pair is already cached, the latest active entry strictly before the anchor's instant is locked and stored, with creation as a same-instant tie-break only when the anchor has a creation and a name and carries no `cancelled` argument. Every returned row then has its `timestamp` set from `posting_datetime` and is processed.

**Conditions**

- Seeding happens only for cancellation.
- The read does not restrict voucher identity, so other active entries of the pair at the same instant are reprocessed on cancellation.

**Evidence** [stock_ledger.py L1465–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1465-L1473) `update_entries_after.process_sle_against_current_timestamp`; [stock_ledger.py L1475–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1475-L1484) `update_entries_after.seed_previous_sle_for_cancellation`; [stock_ledger.py L2743–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2774) `get_sle_against_current_voucher`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`

**Tests cited** `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`

---

<a id="e-stk-ledger-285"></a>

### E-STK-LEDGER-285 · Warn on receipts after shortages

`integration` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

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

`validation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

For Standard Cost, resolve the latest submitted item cost for the company effective on or before the posting date, breaking ties by creation time descending. The ledger rejects a null result. An explicit zero rate passes this check.

**Conditions**

- The item is being valued at Standard Cost. Refusal requires a null result for the company, item and posting day.

**Refused when**

- When the effective standard rate is null, reject valuation with the item, company and posting date and request an Item Standard Cost record.

**Evidence** [stock_ledger.py L1512–1521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1512-L1521) `update_entries_after.process_standard_cost`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-287"></a>

### E-STK-LEDGER-287 · Carry the standard balance

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Use a supplied non-null balance for an unbundled nonadjustment Stock Reconciliation. Otherwise add signed movement. Set valuation rate to standard, replace the queue with one balance and rate pair and set incoming rate only for positive movement.

**Conditions**

- An adjustment or bundle always moves quantity.

**Edge cases**

- The balance-setting test here ignores batch numbers and inventory dimensions, unlike the ordinary valuation path.
- The stock value is rounded later in the finalization step, not here.

**Formula**

`stock_value` = `qty_after_transaction` × standard rate.

**Evidence** [stock_ledger.py L1523–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1523-L1539) `update_entries_after.process_standard_cost`

---

<a id="e-stk-ledger-288"></a>

### E-STK-LEDGER-288 · Initialize each live movement

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Each entry first refreshes the item settings and takes the pair's running balance, reading the predecessor on a cache miss; with no history it starts from zero quantity, rate and values and an empty queue. A textual queue is decoded and a falsy previous value is taken from the stock value, and a shortage warning check runs. Availability is checked for entries with inline serial numbers outside landed cost mode, and for all entries when negative stock is not allowed: quantity plus movement minus the reserved stock to keep, rounded to float precision, must not be below zero. A failing entry is recorded as a shortage, only the running quantity is advanced, and the entry itself is left unvalued and unwritten.

**Conditions**

- Load the predecessor only on a cache miss and decode a queue only if supplied as text.
- Check availability for inline serials outside landed cost or whenever the negative-stock permission is off.
- A failed check advances quantity and bypasses all remaining valuation work for the movement.

**Evidence** [stock_ledger.py L1541–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1541-L1577) `update_entries_after.process_sle`; [stock_ledger.py L1950–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1950-L1959) `update_entries_after.validate_negative_stock`

**Tests cited** `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`, `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-289"></a>

### E-STK-LEDGER-289 · Replace transaction rates before valuation

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Rates are re-derived from the source transaction only in forward replay (no `sle_id`). The next three replacements apply in both current-voucher processing and replay. An inward transfer leg without bundle valuation takes its rate from the outward leg; then a produced Manufacture or Repack row without bundle valuation takes its produced rate. Finally, for an internal-transfer Purchase Receipt or Purchase Invoice row with a detail number, the transfer rate becomes the outgoing rate for a negative movement even when zero, or otherwise the incoming rate only when it is nonzero.

**Conditions**

- Bundle valuation means the entry has a bundle and serial and batch valuation is not skipped for the item.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Steps**

1. In replay only, refresh the dynamic rate.
2. Apply the transfer and then the production replacement.
3. Apply the internal purchase transfer rate.

**Evidence** [stock_ledger.py L1578–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1578-L1602) `update_entries_after.process_sle`; [stock_ledger.py L1987–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1987-L1988) `update_entries_after.has_bundle_valuation`; [stock_ledger.py L2019–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2024) `update_entries_after.is_produced_row`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`

**Tests cited** `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`, `TestStockLedgerEntry.test_transfer_invariants`, `TestStockLedgerEntry.test_internal_transfer_check_reads_only_the_receipt_header`

---

<a id="e-stk-ledger-290"></a>

### E-STK-LEDGER-290 · Prioritize tracked and standard valuation

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Standard Cost wins over all tracking paths, followed by active bundle valuation. Only during forward replay with tracking valuation enabled, process legacy serials before individually valued direct batches. Add movement after serial pricing but replace the result by recorded balance on a qualifying Stock Reconciliation without direct batch if the preceding balance is absent or zero or there is an active negative movement for that detail. The preceding balance uses [E-STK-LEDGER-365](/kb/rules/e-stk-ledger-3/#e-stk-ledger-365) and can include later creations at the same posting instant.

**Conditions**

- Standard Cost takes precedence over bundle pricing.
- Both legacy branches require forward processing without a specific ledger identifier and with tracking valuation enabled.
- The legacy serial branch requires inline serial data. The legacy batch branch requires a direct batch and its cached `use_batchwise_valuation` flag.
- An absolute serial count requires Stock Reconciliation, no direct batch and either no preceding stock or a matching outgoing leg.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

Serial balance value = updated quantity × updated valuation rate.

**Evidence** [stock_ledger.py L1604–1627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1627) `update_entries_after.process_sle`; [stock_ledger.py L3805–3827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3805-L3827) `has_correct_data`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`, `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

---

<a id="e-stk-ledger-291"></a>

### E-STK-LEDGER-291 · Assert an ordinary reconciliation balance

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

In the remaining path use recorded rate and quantity for Stock Reconciliation only without adjustment, direct batch, batch tracking, populated dimension or specific serial or batch count. Set value to their product and replace the queue with one lot unless Moving Average. A specific count here means a bundle with the detail full-count switch falsy, including a missing switch.

**Conditions**

- The remaining movement is a Stock Reconciliation without adjustment, batch identifier, batch tracking, populated dimensions or a specific tracked count.
- Replace the queue only outside Moving Average.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Edge cases**

- Serial tracking is not excluded here, so a serialized reconciliation that reaches this path, for example during current-voucher processing, asserts its recorded balance.

**Formula**

Value = recorded balance quantity × recorded valuation rate.

**Evidence** [stock_ledger.py L1628–1647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1628-L1647) `update_entries_after.process_sle`; [stock_ledger.py L1728–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1728-L1729) `update_entries_after.has_inventory_dimensions`; [stock_ledger.py L1163–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1163-L1167) `update_entries_after.is_specific_serial_batch_count`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_stock_reco`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-292"></a>

### E-STK-LEDGER-292 · Normalize live moving averages

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

For other Moving Average movements derive the rate, add signed quantity and multiply the new balance by that rate. Only when quantity rounded to float precision is nonzero divide currency-rounded value by that rounded quantity to refresh the rate. Other methods invoke queue valuation.

**Conditions**

- The division is skipped for rounded zero quantity.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

New rate = currency-rounded balance value / float-rounded quantity.

**Evidence** [stock_ledger.py L1648–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1648-L1663) `update_entries_after.process_sle`

**Tests cited** `TestRepostItemValuation.test_repost_multi_line_moving_average_return`, `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-293"></a>

### E-STK-LEDGER-293 · Finalize movement value

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Round the running value at currency precision and force it to zero when the float-rounded balance quantity is zero. Set the incoming rate to zero for issues. Calculate the change from the previous value and advance that baseline. Remember the old change and assign the new change, float-rounded quantity, running valuation rate without additional rounding, rounded value and serialized queue to the entry.

**Conditions**

- Only negative movement clears incoming rate.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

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

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

When an adjustment’s value change rounds to zero, the movement can still have a residual carrying value to remove. Sum earlier active value changes for the item and warehouse, excluding the specified detail but retaining null details. At the same posting instant include only earlier creations when creation is known, otherwise include the whole instant. Replace the change with the rounded difference between the new balance value and that sum. Keep an already material change unchanged.

**Conditions**

- The adjustment flag and rounded zero change are both necessary.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

Replacement = rounded(`stock_value` − cumulative change).

**Evidence** [stock_ledger.py L1685–1698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1685-L1698) `update_entries_after.process_sle`; [stock_ledger.py L3714–3737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3714-L3737) `get_stock_value_difference`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockClosingEntry.test_adjustment_entry_write_off_uses_ledger_basis_for_batched_item`

---

<a id="e-stk-ledger-295"></a>

### E-STK-LEDGER-295 · Write only active valuation fields

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Stamp modification time and update incoming, outgoing and valuation rates, balance quantity, stock value, value change, queue and modification time by name only while uncancelled. Replace the in-memory predecessor. Propagate source rates during forward replay, for automatic bundles or for negative Delivery Note or Sales Invoice entries with a dependency.

**Conditions**

- An active database row is required to persist valuation fields.
- Source propagation requires forward replay, an automatically created bundle or a negative Delivery Note or Sales Invoice movement with a dependent detail.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Porting notes**

- Writing selected columns avoids reviving concurrently cancelled rows.

**Evidence** [stock_ledger.py L1700–1712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1700-L1712) `update_entries_after.process_sle`; [stock_ledger.py L1731–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1731-L1749) `update_entries_after.update_sle_valuation_fields`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`

**Tests cited** `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

---

<a id="e-stk-ledger-296"></a>

### E-STK-LEDGER-296 · Record indirect accounting changes

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

When old and new changes differ at currency precision and perpetual inventory is enabled, record the voucher type and number in the affected set if item or warehouse differs from the run root or the pair already has a replay limit. Otherwise leave the set alone. Round each side independently before comparing. Use the company perpetual inventory switch, read through the request cache, with a falsy setting treated as disabled.

**Conditions**

- The recorded and recomputed value changes differ at currency precision and perpetual inventory applies.
- The pair differs from the starting item or warehouse, or it already has a recorded replay limit.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Evidence** [stock_ledger.py L1713–1726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1713-L1726) `update_entries_after.process_sle`; [__init__.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L90) `is_perpetual_inventory_enabled`

**Tests cited** `TestStockLedgerEntry.test_dependent_gl_entry_reposting`

---

<a id="e-stk-ledger-297"></a>

### E-STK-LEDGER-297 · Value legacy serial stock

`calculation` · trigger `called-by:update_entries_after.process_sle during forward replay` · applies to Stock Ledger Entry · confidence high

Replace a negative incoming rate with running valuation. Positive units use that incoming rate. For other active movements parse serials on a copy and obtain the serial provider rate, using stored outgoing rate for cancellations. Update average only if resulting units are positive and resulting value nonnegative. A null rate with a detail falls back unless zero is permitted. Only forward valuation of inline serials with tracking enabled after Standard Cost and bundle paths reaches this calculation. The serial provider follows [E-STK-LEDGER-406](/kb/rules/e-stk-ledger-4/#e-stk-ledger-406) and [E-STK-LEDGER-407](/kb/rules/e-stk-ledger-4/#e-stk-ledger-407).

**Conditions**

- A nonpositive balance or negative new value retains the previous rate.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

New rate = (previous units × previous rate + signed units × selected rate) / new units.

**Evidence** [stock_ledger.py L1751–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1751-L1795) `update_entries_after.get_serialized_values`; [stock_ledger.py L1604–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1619) `update_entries_after.process_sle`

**Tests cited** `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-298"></a>

### E-STK-LEDGER-298 · Refresh a tracked bundle

`state` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

Skip a nonexistent bundle. Negative reconciliation, asset capitalization and other nonreturn issues use the outgoing tracking calculator. Otherwise save bundle incoming rates using negative policy and previous balance, then recalculate bundle quantity and amount. If available, decode the last populated child queue by descending index into warehouse state. On the document path save the header quantity, total and average without advancing modification time even if rate selection does nothing. Recompute each child’s in-memory change as signed units times incoming rate and sum changes and units. Use zero average at zero net units. The selection and child writes are detailed in [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488) through [E-STK-LEDGER-494](/kb/rules/e-stk-ledger-4/#e-stk-ledger-494).

**Conditions**

- The outgoing path requires negative movement and a listed type or nonreturn.

**Evidence** [stock_ledger.py L1797–1821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1821) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_repost_keeps_the_fifo_lot_of_a_serial_finished_good`

---

<a id="e-stk-ledger-299"></a>

### E-STK-LEDGER-299 · Apply bundle value to frozen units

`calculation` · trigger `called-by:update_entries_after.process_sle, reached from both current-voucher processing (make_sl_entries) and forward replay (reposting)` · applies to Stock Ledger Entry · confidence high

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

`defaulting` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

Without bundle rows set local totals and average to zero and return. If any child has a serial, parse the joined serials and use serial valuation. Otherwise map nonempty batches to child rows and initialize batch valuation with the previous ledger state. Read children in index order by parent without status restrictions. In a batch map repeated batch numbers retain the last matching row. Empty input does not persist bundle totals. The caller takes this path only for a negative movement with bundle valuation whose voucher is a Stock Reconciliation or Asset Capitalization, or is not flagged as a return.

**Conditions**

- Serial presence takes priority over batches.

**Porting notes**

- The child rows are read through a request-level cache, so a second pricing of the same bundle in one request starts from the rows as first read and as since modified in memory, not from a fresh database read. A port should decide explicitly whether to reload.

**Evidence** [stock_ledger.py L1846–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1846-L1870) `update_entries_after.update_serial_batch_no_valuation`; [stock_ledger.py L3740–3747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3740-L3747) `get_serial_from_sabb`; [stock_ledger.py L1797–1806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1806) `update_entries_after.calculate_valuation_for_serial_batch_bundle`

---

<a id="e-stk-ledger-301"></a>

### E-STK-LEDGER-301 · Accumulate bundle issues

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

Compute each child’s rate and signed value and add to totals. Skip a child write only if rates agree at currency precision and no queue is present. Otherwise write rate and value difference plus a truthy queue. Set bundle totals and average both locally and in storage without modification timestamps. Remove temporary serial and batch collections from the entry. Child writes also preserve modification time. The rate and queue algorithm is [E-STK-LEDGER-363](/kb/rules/e-stk-ledger-3/#e-stk-ledger-363). A matching rounded rate can suppress a value-only correction.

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

`validation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

For negative Stock Reconciliation with nonzero reservation keep only the excess of reserved over counted detail quantity, floored at zero. Otherwise keep all reserved units. Round remaining availability at float precision. If negative append an entry copy with deficit to the warehouse exception list and return false. Otherwise return true. Use the reservation sum at the run’s posting instant under [E-STK-LEDGER-265](/kb/rules/e-stk-ledger-3/#e-stk-ledger-265). Missing counted quantity converts to zero. The caller runs this check for inline serials outside landed cost or when negative stock is disallowed.

**Conditions**

- Reduce the reservation only for a negative Stock Reconciliation with a nonzero reservation.
- The availability rounded to float precision must be strictly negative to record a failure.

**Refused when**

- A shortage records a negative stock failure for later reporting.

**Formula**

Availability = previous quantity + `actual_qty` − protected reservation.

**Evidence** [stock_ledger.py L1927–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1927-L1937) `update_entries_after.get_reserved_stock_to_keep`; [stock_ledger.py L1945–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1945-L1959) `update_entries_after.validate_negative_stock`; [stock_ledger.py L914–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L914-L935) `update_entries_after.get_reserved_stock`; [stock_ledger.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1572-L1577) `update_entries_after.process_sle`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-303"></a>

### E-STK-LEDGER-303 · Compute a batch exit average

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

The method `get_outgoing_rate_for_batched_item` returns zero when the running quantity of the warehouse is exactly zero, and otherwise the floating running stock value divided by the floating running quantity, including negative balances. No caller of this method exists in the application at this commit, so it changes no posting.

**Conditions**

- The balance must be nonzero for division.

**Open questions**

- A search of the application sources found no caller; a custom app could still call it on the class instance.

**Formula**

Rate = `stock_value` / `qty_after_transaction` when nonzero.

**Evidence** [stock_ledger.py L1939–1943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1939-L1943) `update_entries_after.get_outgoing_rate_for_batched_item`

---

<a id="e-stk-ledger-304"></a>

### E-STK-LEDGER-304 · Remove obsolete outgoing rates

`state` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

For any negative Stock Entry clear the outgoing rate and stop dynamic pricing. Also clear nonzero issue rates on nonreturn Delivery Note, Sales Invoice and Subcontracting Receipt unless tracking valuation is skipped under Moving Average. Nonnegative movements never qualify. Only forward replay invokes dynamic pricing. Clearing an obsolete outgoing rate takes precedence and returns before all recalculation triggers. For a Stock Entry this applies to every negative row, whether or not it holds an outgoing rate. The cleared value is written back with the other valuation fields of the entry.

**Conditions**

- The serial pricing exception applies only to the latter voucher group.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Evidence** [stock_ledger.py L1961–1965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1965) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2105–2118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2105-L2118) `update_entries_after.has_stale_outgoing_rate`; [stock_ledger.py L2120–2126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2120-L2126) `update_entries_after.has_stale_serial_no_wise_outgoing_rate`; [stock_ledger.py L1579–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1580) `update_entries_after.process_sle`; [stock_ledger.py L1737–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1737-L1749) `update_entries_after.update_sle_valuation_fields`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_stock_entry`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_sales_rows`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_subcontracting_receipt`

---

<a id="e-stk-ledger-305"></a>

### E-STK-LEDGER-305 · Refresh transaction-derived rates

`defaulting` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Recalculate for the row flag, configured Purchase Receipt landed costs, positive repack Stock Entry, manufactured finished goods or a rate-recalculation request matching both voucher type and number. Apply the result to incoming rate for nonnegative units and outgoing rate otherwise. Failing all triggers replace a nonzero Moving Average issue rate with the running rate if tracking pricing is disabled. Only forward replay invokes dynamic pricing. Clearing an obsolete outgoing rate takes precedence and returns before all recalculation triggers. A manufactured finished good requires positive Stock Entry quantity, Manufacture purpose and the finished-item detail flag.

**Conditions**

- The stale serial fallback requires negative quantity and a nonzero outgoing rate.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` triggers receipt recalculation.

**Evidence** [stock_ledger.py L1967–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1967-L1985) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2120–2126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2120-L2126) `update_entries_after.has_stale_serial_no_wise_outgoing_rate`; [stock_ledger.py L2128–2134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2128-L2134) `update_entries_after.recalculates_voucher`; [stock_ledger.py L2136–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2136-L2142) `update_entries_after.has_landed_cost_based_on_pi`; [stock_ledger.py L1579–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1580) `update_entries_after.process_sle`; [stock_ledger.py L1961–1965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1965) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`, `TestRepostItemValuation.test_recalculate_valuation_rate_skips_later_vouchers`

---

<a id="e-stk-ledger-306"></a>

### E-STK-LEDGER-306 · Transfer exact outward value

`calculation` · trigger `called-by:update_entries_after.process_sle and update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

An inward leg requires recalculation and positive movement. Accept Stock Entry or a Delivery Note or Sales Invoice whose detail matches the item and target warehouse. Find the active negative leg by voucher, detail and item. Keep incoming rate when its value change is absent. Otherwise take absolute value and add detail additional cost only for Stock Entry. The replacement is applied in two places. Without bundle valuation the incoming rate of the ledger entry is replaced before the valuation method runs. With bundle valuation the outward value also replaces the bundle amount added to stock value, and the incoming rate is set to that value divided by the incoming quantity.

**Conditions**

- The movement requires rate recalculation and is strictly positive.
- A Stock Entry qualifies directly. A Delivery Note or Sales Invoice needs a detail with matching item and target warehouse.
- A replacement rate requires a non-null value change for an active negative leg matching the type, number, detail and item. Only Stock Entry adds detail costs.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Edge cases**

- Every Stock Entry row with positive quantity and the recalculation flag passes the leg test, including produced goods; with no negative ledger entry for the same detail and item the incoming rate is left as it was.

**Formula**

Incoming rate = (absolute outward value + applicable additional cost) / incoming quantity.

**Evidence** [stock_ledger.py L1990–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1990-L2003) `update_entries_after.is_inward_transfer_leg`; [stock_ledger.py L2012–2017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2012-L2017) `update_entries_after.get_incoming_rate_from_outward_leg`; [stock_ledger.py L2082–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2082-L2103) `update_entries_after.get_outward_leg_value`; [stock_ledger.py L1582–1583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1582-L1583) `update_entries_after.process_sle`; [stock_ledger.py L1823–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1823-L1828) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L1987–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1987-L1988) `update_entries_after.has_bundle_valuation`

**Tests cited** `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`, `TestStockLedgerEntry.test_transfer_invariants`

---

<a id="e-stk-ledger-307"></a>

### E-STK-LEDGER-307 · Synchronize produced bundle rates

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

Only children whose incoming rate differs receive the new rate and recomputed signed value. Save changed rates and recalculate and save bundle amounts and quantities. Group named changes by rate, signed value and queue, writing those fields plus current time and user in batches of 1000. Mirror modification metadata in memory. Recompute each child value as signed units times rate and sum quantities and values. Save header totals and average without changing modification time, using zero average when net units are zero. This runs only for a produced row with bundle valuation, which is a positive Stock Entry movement of purpose Manufacture or Repack; the bundle amount added to stock value then becomes the production rate times the ledger quantity.

**Conditions**

- Exact rate equality leaves a child unchanged.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

Child stock value change = child quantity × production rate.

**Evidence** [stock_ledger.py L2026–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2026-L2034) `update_entries_after.update_bundle_rate`; [serial_and_batch_bundle.py L4539–4556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4539-L4556) `save_entry_rates`; [serial_and_batch_bundle.py L4559–4565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4559-L4565) `group_by_rate`; [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`; [stock_ledger.py L1830–1833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1830-L1833) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L2019–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2024) `update_entries_after.is_produced_row`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`

**Tests cited** `TestStockLedgerEntry.test_repost_keeps_the_fifo_lot_of_a_serial_finished_good`

---

<a id="e-stk-ledger-308"></a>

### E-STK-LEDGER-308 · Choose a production rounding recipient

`calculation` · trigger `called-by:update_entries_after.process_sle and update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

Order details by descending amount then ascending index. Restrict outputs to target-only rows. Choose the first finished output disallowing zero valuation. Retain incoming rate if the current row is missing, no recipient exists or any output uses manual basic rate. Other eligible nonrecipient rows use their own amounts.

**Conditions**

- Only target-only details participate as outputs. The recipient must be a finished output disallowing zero valuation.
- The current detail and an eligible recipient must exist and no output may use a manual basic rate.
- The row is a produced row: a positive Stock Entry movement whose entry purpose is Manufacture or Repack. It is applied without bundle valuation before the valuation method runs, and with bundle valuation after the bundle is priced.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

Nonrecipient rate = row amount / movement quantity.

**Evidence** [stock_ledger.py L2036–2061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2036-L2061) `update_entries_after.get_produced_row_rate`; [stock_ledger.py L2019–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2024) `update_entries_after.is_produced_row`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L1585–1586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1585-L1586) `update_entries_after.process_sle`; [stock_ledger.py L1830–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1830-L1831) `update_entries_after.calculate_valuation_for_serial_batch_bundle`

**Tests cited** `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-309"></a>

### E-STK-LEDGER-309 · Allocate residual production value

`calculation` · trigger `called-by:update_entries_after.process_sle and update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry · confidence high

For the chosen output sum all active negative Stock Entry ledger value changes of this voucher. Without consumed rows retain incoming rate. Otherwise add header additional costs and all output landed costs to the negated consumption sum, subtract all other output amounts and floor at zero before division.

**Conditions**

- Consumed rows must exist.
- The row is a produced row: a positive Stock Entry movement whose entry purpose is Manufacture or Repack. It is applied without bundle valuation before the valuation method runs, and with bundle valuation after the bundle is priced.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Edge cases**

- The result is not rounded here. The consumed rows must already carry their recalculated value changes, so replay order between consumption and output rows matters.

**Formula**

Recipient rate = max(−sum of consumed changes + additional costs + output landed costs − other output amounts, 0) / movement quantity.

**Evidence** [stock_ledger.py L2063–2080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2063-L2080) `update_entries_after.get_produced_row_rate`; [stock_ledger.py L2019–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2024) `update_entries_after.is_produced_row`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L1585–1586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1585-L1586) `update_entries_after.process_sle`; [stock_ledger.py L1830–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1830-L1831) `update_entries_after.calculate_valuation_for_serial_batch_bundle`

**Tests cited** `TestStockLedgerEntry.test_fifo_dependent_consumption`, `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

---

<a id="e-stk-ledger-310"></a>

### E-STK-LEDGER-310 · Resolve production and supplier rates

`defaulting` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

Start with zero. For Stock Entry recalculate voucher amounts then read the detail valuation rate. Otherwise a positive Subcontracting Receipt with a dependent detail uses the first supplied-item rate calculated for the matching supplied row. The supplied-item lookup first reads the receipt by voucher number and the supplied child by ledger detail. For a nonstandard return use zero for rejected returns, then a matching consumed identity rate, then the original material average. When none applies, including Standard Cost, use internal incoming pricing as in [E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468).

**Conditions**

- The supplied-item branch precedes general return handling.

**Evidence** [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`

---

<a id="e-stk-ledger-311"></a>

### E-STK-LEDGER-311 · Price return movements

`calculation` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

During forward dynamic recalculation first price positive Subcontracting Receipt movements with a dependent detail from the matching supplied item under [E-STK-LEDGER-310](/kb/rules/e-stk-ledger-3/#e-stk-ledger-310), even without a return flag. For remaining returns of Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice and Subcontracting Receipt, use the running Moving Average when tracking pricing is skipped or no serial, batch or bundle is present. On a falsy running rate use the latest active pair rate strictly before posting excluding this voucher number, then fallback only on null. Delivery Note and Sales Invoice retry a falsy result through [E-STK-LEDGER-414](/kb/rules/e-stk-ledger-4/#e-stk-ledger-414) through [E-STK-LEDGER-416](/kb/rules/e-stk-ledger-4/#e-stk-ledger-416). Outside this average branch use zero for skipped-tracking issues and return pricing otherwise. Persist a positive result as the detail incoming rate only for bundled sales returns.

**Conditions**

- The forward dynamic pricing triggers of [E-STK-LEDGER-305](/kb/rules/e-stk-ledger-3/#e-stk-ledger-305) must apply after stale-rate handling.
- A positive dependent Subcontracting Receipt precedes the return test. The ordinary branch requires a listed type and a return header.
- Only Moving Average with tracking pricing skipped or all tracking inputs absent uses the running rate. Only bundled Delivery Note and Sales Invoice returns with a strictly positive rate receive the detail write.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

Moving average preference = running rate, then preceding rate, then fallback if null.

**Evidence** [stock_ledger.py L2153–2202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2153-L2202) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2268–2290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2268-L2290) `update_entries_after.get_moving_average_rate_for_return`; [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [stock_ledger.py L1967–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1967-L1985) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2120–2126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2120-L2126) `update_entries_after.has_stale_serial_no_wise_outgoing_rate`; [stock_ledger.py L2128–2134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2128-L2134) `update_entries_after.recalculates_voucher`; [stock_ledger.py L2136–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2136-L2142) `update_entries_after.has_landed_cost_based_on_pi`; [stock_ledger.py L1579–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1580) `update_entries_after.process_sle`; [stock_ledger.py L1961–1965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1965) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`

**Tests cited** `TestRepostItemValuation.test_repost_multi_line_moving_average_return`, `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_sales_return_valuation_reposting`, `TestStockLedgerEntry.test_reposting_of_sales_return_for_packed_item`, `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-312"></a>

### E-STK-LEDGER-312 · Price nonreturn details

`defaulting` · trigger `called-by:update_entries_after.get_dynamic_incoming_outgoing_rate` · applies to Stock Ledger Entry · confidence high

Internal purchase transfers with detail use the intercompany rate. Otherwise read purchase valuation rate, subcontract receipt rate or sales incoming rate. Matching items use that value except unvalued rejected receipts use zero. For a different item match parent detail and item on Packed Item for sales, Subcontracting Receipt Supplied Item for subcontracting or Purchase Receipt Item Supplied otherwise, using the same rate field. This branch requires a supported nonreturn voucher after the positive dependent supplied-material check. Unrecognized types retain the initial zero. Internal status requires an internal supplier representing the same company.

**Conditions**

- Rejected warehouse equality applies only to purchase or subcontracting receipts and purchase invoices.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` permits purchase rejection value. Subcontracting rejections are always unvalued.

**Edge cases**

- The code assumes the voucher item row named by the ledger detail exists; there is no handling for a missing row.
- A component lookup in Packed Item filters only by parent detail and item, so with several component rows of one item the row read is not determined.

**Porting notes**

- The component lookup for subcontracting and purchase vouchers filters Subcontracting Receipt Supplied Item or Purchase Receipt Item Supplied by a parent detail column, and for purchases reads a valuation rate column. The shipped definitions of those two child types appear to declare neither parent detail field, so this branch is likely to fail if ever reached. A port should not copy it without deciding the intended rule.

**Open questions**

- Whether the supplied-item component branch is ever reached with these filters could not be established from the code.

**Evidence** [stock_ledger.py L2203–2238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2203-L2238) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2255–2266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2255-L2266) `update_entries_after.is_unvalued_rejected_material`; [stock_ledger.py L2144–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2152) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [stock_ledger.py L2250–2253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2250-L2253) `update_entries_after.get_returned_supplied_item_rate`; [stock_ledger.py L2153–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2153-L2160) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L3702–3711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3702-L3711) `is_internal_transfer`

---

<a id="e-stk-ledger-313"></a>

### E-STK-LEDGER-313 · Route source rate updates

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Stock Reconciliation updates only during forward replay and then returns. Other rows require nonzero movement and detail. Route both signs to delivery or sales handlers, only issues to Stock Entry, purchase and Asset Capitalization handlers, and issues or returned supplied rows to Subcontracting Receipt. Propagation requires forward replay, an automatic linked bundle or a negative dependent Delivery Note or Sales Invoice. A returned supplied movement is a positive Subcontracting Receipt with a dependent detail. For Asset Capitalization propagate the computed rate to the consumed stock detail, then apply the asset cost checks of [E-STK-LEDGER-470](/kb/rules/e-stk-ledger-4/#e-stk-ledger-470). The outgoing rate is the absolute value change divided by the absolute quantity and is not rounded here.

**Conditions**

- Missing detail or zero movement skips ordinary propagation.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Formula**

Outgoing rate = absolute `stock_value_difference` / absolute movement quantity.

**Evidence** [stock_ledger.py L2292–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_ledger.py L1706–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1706-L1711) `update_entries_after.process_sle`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_stock_entry`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_sales_rows`, `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_subcontracting_receipt`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-314"></a>

### E-STK-LEDGER-314 · Recalculate stock entry amounts

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

Write detail basic rate and remove the voucher from the recalculated set. Immediately recalculate only during replay without a dependent detail. Skip already cached recalculations. Lock the lazy Stock Entry, mark replay, calculate without resetting outgoing rates or raising for missing rates and update the header. Persist the selected detail, target-only rows, every manufacture or repack row and every target row when additional costs exist. Cache completion only with additional costs and sources on every target row. The controller retains source basic rates but recomputes the amounts and valuation rates described in [E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471) through [E-STK-LEDGER-476](/kb/rules/e-stk-ledger-4/#e-stk-ledger-476).

**Conditions**

- A new outgoing detail rate invalidates the voucher cache.
- An immediate amount refresh requires replay without a dependent detail. An already completed cached refresh is skipped.
- Cache completion only for a voucher with additional costs and a source on each target row.

**Steps**

1. Write the outgoing detail’s basic rate and invalidate prior recalculation state.
2. When recalculation is due and uncached, lock the source, recalculate amounts and update the header.
3. Save the selected detail rows and cache completion only when the additional-cost and source requirements hold.

**Edge cases**

- An entry with additional cost rows and no target rows at all also counts as cached.

**Evidence** [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`; [stock_ledger.py L2328–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2348) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`

**Tests cited** `TestRepostItemValuation.test_recalculate_stock_entry_additional_cost_updates_all_incoming_rows`, `TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-315"></a>

### E-STK-LEDGER-315 · Refresh sales cost

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

When the detail item matches the ledger item, write outgoing cost into its incoming rate. Otherwise update the Packed Item component matching parent detail, item and the location filters derived from the ledger. Match by bundle when present, otherwise by warehouse. This runs for a nonzero Delivery Note or Sales Invoice movement with detail after the source-update gate. A component packed from several locations has one row per bundle or warehouse, so the location filter selects the row of this ledger entry; no batch filter is added.

**Conditions**

- The component path requires different item codes.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Evidence** [stock_ledger.py L2350–2364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2350-L2364) `update_entries_after.update_rate_on_delivery_and_sales_return`; [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`; [stock_ledger.py L2292–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_ledger.py L1706–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1706-L1711) `update_entries_after.process_sle`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`

**Tests cited** `TestRepostItemValuation.test_repost_clears_stale_outgoing_rate_on_sales_rows`, `TestStockLedgerEntry.test_reposting_of_sales_return_for_packed_item`

---

<a id="e-stk-ledger-316"></a>

### E-STK-LEDGER-316 · Update purchase costing

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

For a negative Purchase Receipt or Purchase Invoice movement with a detail, the system first checks whether an item row of the voucher type has that detail identifier. If none exists, it writes the computed outgoing rate to the `rate` of the Purchase Receipt Item Supplied row. If the item row exists, it changes `valuation_rate` only when the header is marked `is_internal_supplier`, or is a return (`is_return`) with no `return_against`; the represented company is not compared here. A return gets the computed outgoing rate (absolute value change per unit). Any other internal receipt gets the rate of [E-STK-LEDGER-512](/kb/rules/e-stk-ledger-5/#e-stk-ledger-512). Independently, a voucher marked `is_subcontracted` then recalculates its valuation rates without resetting outgoing rates and saves every item row and supplied row. The recalculation applies the tax, denominator and costing steps of [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-4/#e-stk-ledger-482) through [E-STK-LEDGER-487](/kb/rules/e-stk-ledger-4/#e-stk-ledger-487), and matching supplied rows keep their rates and recompute amounts at row amount precision.

**Conditions**

- Only subcontracted vouchers receive the full refresh.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Edge cases**

- A return against an original receipt from an external supplier leaves the item valuation rate unchanged.

**Evidence** [stock_ledger.py L2366–2393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2366-L2393) `update_entries_after.update_rate_on_purchase_receipt`; [stock_ledger.py L2395–2403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2395-L2403) `update_entries_after.get_internal_receipt_valuation_rate`; [stock_ledger.py L2292–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2318) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_ledger.py L1706–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1706-L1711) `update_entries_after.process_sle`; [stock_ledger.py L2005–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2005-L2010) `update_entries_after.is_outward_internal_transfer_leg`; [stock_ledger.py L2241–2247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2241-L2247) `update_entries_after.is_returned_supplied_item`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [stock_ledger.py L3693–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3693-L3699) `get_landed_cost_rate`; [buying_controller.py L902–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L989) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1851) `SubcontractingController.get_supplied_items_cost`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`

---

<a id="e-stk-ledger-317"></a>

### E-STK-LEDGER-317 · Update subcontract receipt costs

`calculation` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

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

`state` · trigger `called-by:update_entries_after.update_outgoing_rate_on_transaction` · applies to Stock Ledger Entry · confidence high

On forward Stock Reconciliation replay lock the voucher for update and pass the ledger detail identifier. Adjustment Entry documents replace only the header difference with the rounded sum of active voucher changes. Otherwise refresh the selected row, or all rows for a null identifier. For ordinary rows store amount, current units, current rate and amount, quantity difference and amount difference using [E-STK-LEDGER-457](/kb/rules/e-stk-ledger-4/#e-stk-ledger-457). Value-only rows follow [E-STK-LEDGER-458](/kb/rules/e-stk-ledger-4/#e-stk-ledger-458). Sum every row’s floating amount difference, including untouched rows, and persist the total rounded at document difference precision. Preserve modification times.

**Conditions**

- Only forward replay reaches this refresh. Adjustment purpose returns before row updates. A null identifier selects every row.

**Evidence** [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `update_entries_after.update_rate_on_stock_reconciliation`; [stock_ledger.py L2292–2300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2300) `update_entries_after.update_outgoing_rate_on_transaction`; [stock_reconciliation.py L1448–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1461) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_reconciliation.py L1463–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1463-L1489) `StockReconciliation.set_row_values_from_ledger`; [stock_reconciliation.py L1491–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1491-L1508) `StockReconciliation.is_adjustment_row`; [stock_reconciliation.py L1510–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1510-L1533) `StockReconciliation.set_adjustment_row_values`; [valuation_adjustment.py L708–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L708-L724) `AdjustmentEntry.set_difference_amount_from_ledger`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_stock_reco`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-319"></a>

### E-STK-LEDGER-319 · Value serials across companies

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

The method `get_incoming_value_for_serial_nos` of the replay engine sums `purchase_rate` over the named serial master records that belong to the company of the entry. For each serial of another company it adds the `incoming_rate` of the newest active ledger entry of positive quantity in the entry company whose serial list contains it, ordered by posting date alone, or zero when none matches. No caller of this method exists at this commit; serial pricing of legacy ledgers uses a separate method of the same name in the deprecated serial valuation class.

**Conditions**

- Only returned serial master records participate.

**Open questions**

- A search of the application sources found no caller of the replay engine method; a custom app could still call it.

**Formula**

Total = local purchase rates + matched cross-company receipt rates.

**Evidence** [stock_ledger.py L2435–2467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2435-L2467) `update_entries_after.get_incoming_value_for_serial_nos`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-320"></a>

### E-STK-LEDGER-320 · Average stock with nonnegative result

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

If resulting quantity is nonnegative, a receipt from zero or shortage sets incoming rate directly. With positive prior units weight existing and received values. For a nonpositive movement with truthy outgoing rate, floor new value at zero before division or adopt outgoing rate if depleted. Without that outgoing rate retain the old average. After selecting a rate, add the floating signed units and multiply the resulting balance by the rate. When balance rounded at float precision is nonzero, replace the rate with currency-rounded value divided by that rounded balance.

**Conditions**

- Use the ordinary movement branch only after ruling out Standard Cost, eligible bundle or inline tracking valuation and a balance-setting count. The method must be Moving Average.
- The closing quantity must be at least zero.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Edge cases**

- The new quantity is tested for being nonzero without rounding, so a tiny floating remainder is still divided by.

**Formula**

Receipt average = (old quantity × old rate + `actual_qty` × `incoming_rate`) / new quantity. Exit average = max(old quantity × old rate + `actual_qty` × `outgoing_rate`, 0) / nonzero new quantity.

**Evidence** [stock_ledger.py L2469–2492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2469-L2492) `update_entries_after.get_moving_average_values`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`

**Tests cited** `TestRepostItemValuation.test_repost_multi_line_moving_average_return`, `TestStockLedgerEntry.test_purchase_return_valuation_reposting`

---

<a id="e-stk-ledger-321"></a>

### E-STK-LEDGER-321 · Price a moving average shortage

`defaulting` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

With negative resulting quantity use a truthy outgoing rate when prior quantity was nonnegative. If rate remains falsy and movement is positive adopt incoming rate. If still falsy with a detail, fetch fallback only if the row does not permit zero. After this negative-balance branch the caller recomputes value and rate as in [E-STK-LEDGER-320](/kb/rules/e-stk-ledger-3/#e-stk-ledger-320). A missing detail skips the fallback. A receipt that still leaves a shortage therefore keeps an existing nonzero rate instead of taking its incoming rate.

**Conditions**

- The resulting quantity must be negative on the Moving Average path of [E-STK-LEDGER-320](/kb/rules/e-stk-ledger-3/#e-stk-ledger-320).
- Use the ordinary movement branch only after ruling out Standard Cost, eligible bundle or inline tracking valuation and a balance-setting count. The method must be Moving Average.
- The fallback requires a detail and no zero permission.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Evidence** [stock_ledger.py L2470–2472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2470-L2472) `update_entries_after.get_moving_average_values`; [stock_ledger.py L2493–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2493-L2507) `update_entries_after.get_moving_average_values`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`; [stock_ledger.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2619) `update_entries_after.check_if_allow_zero_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

---

<a id="e-stk-ledger-322"></a>

### E-STK-LEDGER-322 · Apply live lot movements

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Add signed quantity with near-zero cleanup. Use LIFO only for that method, otherwise FIFO. Snapshot queue value, add positive units at incoming rate or remove absolute units with outgoing rate. The empty-queue generator returns zero if allowed by detail, otherwise the fallback. Purchase return matching requires tracking valuation not skipped and a return Purchase Invoice, Purchase Receipt or Subcontracting Receipt. Convert movement and both rates to floats before queue operations. Use the strict cutoff in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054).

**Conditions**

- Use the ordinary movement branch only after ruling out Standard Cost, eligible bundle or inline tracking valuation and a balance-setting count. The method must differ from Moving Average.
- Positive movement never invokes withdrawal logic.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Porting notes**

- The fallback rate requested for an empty queue can refuse the posting for a missing valuation rate ([E-STK-LEDGER-344](/kb/rules/e-stk-ledger-3/#e-stk-ledger-344)).

**Formula**

Updated quantity = near-zero-normalized(previous quantity + `actual_qty`).

**Evidence** [stock_ledger.py L2509–2543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2509-L2543) `update_entries_after.update_queue_values`; [stock_ledger.py L2529–2536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2529-L2536) `update_entries_after.update_queue_values.rate_generator`; [stock_ledger.py L2561–2568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2561-L2568) `update_entries_after.is_return_purchase_entry`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [stock_ledger.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2619) `update_entries_after.check_if_allow_zero_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`

**Tests cited** `TestStockLedgerEntry.test_purchase_return_valuation_reposting`, `TestStockLedgerEntry.test_negative_fifo_valuation`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-323"></a>

### E-STK-LEDGER-323 · Carry exact queue pricing

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Add the change in queue value to running stock value with near-zero cleanup. Preserve resulting lots. When empty append a zero quantity lot at incoming rate, outgoing rate or running rate in that priority. Replace rate only if queue quantity rounded to float precision is nonzero. Use the independent quantity and value cleanup in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054) before testing the rounded quantity. The placeholder uses the original movement rates.

**Conditions**

- A tiny balance retains the previous rate.

**Formula**

Rate = raw queue value / raw queue quantity. Value change = queue value after − queue value before.

**Evidence** [stock_ledger.py L2545–2559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2545-L2559) `update_entries_after.update_queue_values`; [stock_ledger.py L2523–2523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2523-L2523) `update_entries_after.update_queue_values`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestStockLedgerEntry.test_fifo_rate_survives_a_balance_below_qty_precision`, `TestStockLedgerEntry.test_queue_rate_for_small_leftover`, `TestStockLedgerEntry.test_queue_rate_for_small_leftover`

---

<a id="e-stk-ledger-324"></a>

### E-STK-LEDGER-324 · Price legacy batch activity

`calculation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Add signed movement to quantity with near-zero cleanup. For positive movement use incoming rate. Otherwise price a copy carrying a single batch mapping and signed quantity with batch valuation. Fall back only on a null result. Add the signed value with near-zero cleanup and refresh rate only for nonzero balance. Use the strict near-zero test in [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054) for both sums. The batch calculation in [E-STK-LEDGER-411](/kb/rules/e-stk-ledger-4/#e-stk-ledger-411) returns zero for an empty effective quantity, so this does not trigger the null fallback. Under Moving Average with the Stock Settings option `do_not_use_batchwise_valuation` on, the batch valuation object treats the batch as not individually valued even though the ledger dispatched it here ([E-STK-LEDGER-412](/kb/rules/e-stk-ledger-4/#e-stk-ledger-412)). After a closed stock period it starts from the closing balances ([E-STK-LEDGER-409](/kb/rules/e-stk-ledger-4/#e-stk-ledger-409)).

**Conditions**

- Only forward replay after Standard Cost, bundle and serial checks, with tracking valuation enabled and a direct batch priced individually, reaches this calculation.
- A returned zero batch rate is valid.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation`: under Moving Average the batch is priced as not individually valued.

**Formula**

New value = previous value + movement × chosen rate. Rate = new value / new quantity when nonzero.

**Evidence** [stock_ledger.py L2570–2606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2570-L2606) `update_entries_after.update_batched_values`; [stock_ledger.py L1604–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1663) `update_entries_after.process_sle`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [utils.py L468–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L468-L482) `_get_incoming_rate`; [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [serial_batch_bundle.py L1086–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1086-L1095) `BatchNoValuation.prepare_batches`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`, `TestStockLedgerEntry.test_legacy_item_valuation_stock_entry`

---

<a id="e-stk-ledger-325"></a>

### E-STK-LEDGER-325 · Resolve permission for zero cost

`defaulting` · trigger `called-by:update_entries_after.get_moving_average_values, update_queue_values, get_serialized_values and serial and batch valuation` · applies to Stock Ledger Entry · confidence high

The check reads `allow_zero_valuation_rate` from the Stock Entry Detail row for a Stock Entry, or from the item row for a Purchase Invoice, Sales Invoice, Delivery Note or Purchase Receipt, using the detail identifier. Every other voucher type, including Subcontracting Receipt, Stock Reconciliation and Asset Capitalization, gets zero, so the flag never suppresses a fallback for them. A missing row gives an empty value, which also counts as not permitted.

**Conditions**

- Only the listed types consult a detail row.

**Evidence** [stock_ledger.py L2608–2619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2619) `update_entries_after.check_if_allow_zero_valuation_rate`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`, `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-326"></a>

### E-STK-LEDGER-326 · Unused single predecessor and successor reads

`integration` · trigger `called-by:update_entries_after.get_future_entries_to_fix (itself uncalled); predecessor read has no caller` · applies to Stock Ledger Entry · confidence high

The method `get_sle_before_datetime` reads one active ledger entry strictly earlier than the given position, newest first and without a lock, and returns an empty mapping when there is none. The method `get_sle_after_datetime` returns all strictly later entries oldest first, locked for update and without serial matching. No caller of the first method exists, and the second is called only by `get_future_entries_to_fix`, which itself has no caller at this commit.

**Open questions**

- A custom app could call these methods.

**Evidence** [stock_ledger.py L2636–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2636-L2640) `update_entries_after.get_sle_before_datetime`; [stock_ledger.py L2642–2644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2642-L2644) `update_entries_after.get_sle_after_datetime`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [stock_ledger.py L1486–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1486-L1492) `update_entries_after.get_future_entries_to_fix`

---

<a id="e-stk-ledger-327"></a>

### E-STK-LEDGER-327 · Describe aggregate shortages

`calculation` · trigger `called-by:update_entries_after.build` · applies to Stock Ledger Entry · confidence high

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

`validation` · trigger `called-by:update_entries_after.build` · applies to Stock Ledger Entry · confidence high

Join nonempty warehouse messages with blank lines and stop the operation. An empty message list returns normally. The check runs at the end of the replay, after ledger rows and bins have been written, and relies on the surrounding transaction to roll those writes back.

**Conditions**

- The list contains at least one shortage.

**Refused when**

- With collected shortages and verbose reporting, refuse posting and show the combined insufficient-stock explanation.
- With collected shortages and nonverbose reporting, raise `NegativeStockError` directly with the combined shortage details.

**Evidence** [stock_ledger.py L2690–2695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2690-L2695) `update_entries_after.raise_exceptions`; [stock_ledger.py L1002–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1002-L1003) `update_entries_after.build`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

---

<a id="e-stk-ledger-329"></a>

### E-STK-LEDGER-329 · Write bins after a replay

`state` · trigger `called-by:update_entries_after.build` · applies to Bin · confidence high

After a replay, the system finds or creates the bin of every item and warehouse pair still held in the running-balance cache and writes floating `actual_qty` and `stock_value`, plus floating `valuation_rate` only when it is not null. The write goes through the column updater, which also sets the modification time and recalculates projected quantity ([E-STK-LEDGER-015](/kb/rules/e-stk-ledger-1/#e-stk-ledger-015)). A pair removed from the cache because its replay was paused is not written here. Afterwards the reset of [E-STK-LEDGER-330](/kb/rules/e-stk-ledger-3/#e-stk-ledger-330) runs. A replay that starts from a single ledger entry (`sle_id`) updates bins only when no later ledger entry exists for the arguments.

**Conditions**

- With `sle_id`, `future_sle_exists` must be false; a repost always writes.
- A null valuation rate leaves the stored bin rate unchanged.

**Edge cases**

- A pair whose previous entry was only loaded to seed balances, with no row replayed, is still written.

**Evidence** [stock_ledger.py L2709–2723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2709-L2723) `update_entries_after.update_bin`; [stock_ledger.py L989–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L989-L998) `update_entries_after.build`; [stock_ledger.py L1217–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1217-L1223) `update_entries_after.pause_item_wh`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [utils.py L322–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L322-L328) `get_or_make_bin`

**Tests cited** `TestBin.test_repost_recomputes_projected_qty`, `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestBin.test_repost_resets_bin_without_sle`, `TestBin.test_cancelling_last_entry_resets_bin`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-330"></a>

### E-STK-LEDGER-330 · Reset a bin without history

`state` · trigger `called-by:update_entries_after.update_bin` · applies to Bin · confidence high

Require both root keys, absence from running balances, no active ledger row for the pair and an existing bin. Only then send zero actual quantity, stock value and valuation rate through the column updater. Do not create a missing bin.

**Conditions**

- Both root identifiers exist and their pair has no running balance.
- There is no active history and the bin already exists.

**Evidence** [stock_ledger.py L2725–2740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2725-L2740) `update_entries_after.reset_bin_without_stock_ledger_entries`

**Tests cited** `TestBin.test_repost_resets_bin_without_sle`, `TestBin.test_cancelling_last_entry_resets_bin`, `TestBin.test_deleting_last_voucher_resets_bin`

---

<a id="e-stk-ledger-331"></a>

### E-STK-LEDGER-331 · Lock the current time bucket

`integration` · trigger `called-by:update_entries_after.process_sle_against_current_timestamp` · applies to Stock Ledger Entry · confidence high

To replay the voucher entries of one time position, the system first settles the posting instant: it keeps a supplied `posting_datetime`, otherwise reads the stored value of the ledger entry named `name`, otherwise combines `posting_date` and `posting_time`. It writes the result back into the caller arguments. It then returns, as dictionaries with every column, all active entries of the item and warehouse at exactly that instant, ordered by creation ascending and locked for update, with no voucher filter and no limit. Unless the arguments mark a cancellation, creation must also equal the supplied `creation`. On MariaDB the item, warehouse, posting instant and creation index is forced.

**Conditions**

- Cancelled ledger entries are never returned, so during cancellation, after the voucher entries have been flagged, the query usually returns nothing and the arguments serve as the anchor for the previous balance.

**Porting notes**

- The stored posting instant is matched rather than rebuilt from date and time, because rows whose stored value differs would otherwise be missed.

**Evidence** [stock_ledger.py L2743–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2774) `get_sle_against_current_voucher`; [stock_ledger.py L1465–1470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1465-L1470) `update_entries_after.process_sle_against_current_timestamp`

**Tests cited** `TestStockLedgerEntry.test_same_time_entries_keep_bin_value_without_repost`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`, `TestStockLedgerEntry.test_cancel_shifts_same_timestamp_delivery_notes`, `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`, `TestStockLedgerEntry.test_locking_read_of_current_voucher_sle_scans_only_its_item_warehouse`, `TestStockLedgerEntry.test_locking_read_of_current_voucher_sle_scans_only_its_item_warehouse`

---

<a id="e-stk-ledger-332"></a>

### E-STK-LEDGER-332 · Validate predecessor comparison

`validation` · trigger `called-by:update_entries_after.process_sle and other callers of get_previous_sle_of_current_voucher` · applies to Stock Ledger Entry · confidence high

Use midnight on 1900-01-01 when no posting date exists. Otherwise derive a missing timestamp from posting fields. Allow strictly earlier by default and also earlier-or-equal, later or later-or-equal. Store the resolved timestamp in the input. Missing date overrides even a supplied timestamp.

**Conditions**

- Only the four inequality comparisons are supported.

**Refused when**

- Refuse any other operator and identify the invalid comparison.

**Evidence** [stock_ledger.py L2777–2798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2798) `get_previous_sle_of_current_voucher`

---

<a id="e-stk-ledger-333"></a>

### E-STK-LEDGER-333 · Lock a voucher predecessor

`integration` · trigger `called-by:update_entries_after.initialize_previous_data, prepare_item_wh_for_entry, seed_previous_sle_for_cancellation, process_sle, get_moving_average_rate_for_return and get_stock_reco_qty_shift` · applies to Stock Ledger Entry · confidence high

Choose one active pair row descending by posting timestamp and creation with an update lock. When excluding the current voucher remove its number regardless of type. Otherwise, for strictly earlier comparison with creation and entry identifier outside cancellation, include equal timestamp rows created earlier. Apply no creation restriction to earlier posting times. Return an empty mapping on a miss. Return all columns plus the posting instant as timestamp. The same descending order and single-row limit apply even to later-than comparisons.

**Conditions**

- Creation breaks ties only with both anchors and no cancellation or voucher exclusion.

**Edge cases**

- When the current voucher is to be excluded but no voucher number is supplied, the inequality compares with a null value and no row can match.

**Evidence** [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`

**Tests cited** `TestStockLedgerEntry.test_tie_breaking`, `TestStockLedgerEntry.test_previous_sle_with_clashed_timestamp`, `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`, `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`

---

<a id="e-stk-ledger-334"></a>

### E-STK-LEDGER-334 · Find the inclusive preceding balance

`integration` · trigger `called-by:stock entry, stock reconciliation, asset capitalization, sales and purchase return, stock balance utilities and has_correct_data` · applies to Stock Ledger Entry · confidence high

Set the exclusion name from the supplied ledger reference or blank. Request one descending row through the timestamp inclusive, forwarding lock, extra conditions and report mode. Return an empty mapping when none match. Match active rows in descending posting and creation order, with optional inline serial matching. An equal-time sibling created later can qualify because only the supplied name is excluded. The call writes the exclusion name, and a derived posting instant when none was supplied, back into the arguments. The read is limited to the item and to the warehouse only when each is truthy. When no posting instant is supplied, a missing date defaults it to 1900-01-01 at 00:00:00 and a missing time to 00:00:00 ([E-STK-LEDGER-335](/kb/rules/e-stk-ledger-3/#e-stk-ledger-335), [E-STK-LEDGER-336](/kb/rules/e-stk-ledger-3/#e-stk-ledger-336)).

**Conditions**

- The default read is unlocked.

**Evidence** [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [stock_ledger.py L2897–2909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2909) `get_stock_ledger_entries`

**Tests cited** `TestStockLedgerEntry.test_previous_sle_with_clashed_timestamp`, `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-335"></a>

### E-STK-LEDGER-335 · Filter ledger ranges by stock identity

`integration` · trigger `called-by:get_previous_sle, update_entries_after.get_future_entries_to_repost and the Serial No Ledger report` · applies to Stock Ledger Entry · confidence high

Apply the supplied timestamp comparison. For each truthy item or warehouse use membership for lists or tuples and equality otherwise. With serial checking enabled by default and a supplied serial, match exact inline text or a whole newline-separated first, last or intermediate serial.

**Conditions**

- An absent key contributes no identity predicate.

**Evidence** [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`

---

<a id="e-stk-ledger-336"></a>

### E-STK-LEDGER-336 · Bound and order ledger ranges

`integration` · trigger `called-by:get_previous_sle, update_entries_after.get_future_entries_to_repost and the Serial No Ledger report` · applies to Stock Ledger Entry · confidence high

Keep a supplied posting timestamp. Otherwise default missing date to 1900-01-01 at midnight or combine the date and supplied time defaulting to midnight. Exclude the named entry only for strictly later or earlier-or-equal queries. Append extra conditions and restrict project only in report mode with a project. Return active requested fields or all columns plus timestamp, ordered by posting instant then creation in the requested direction with optional limit and update lock. Write the derived timestamp into the input. Defaults are descending order, no limit, no lock and no report filtering. Return dictionary rows. The repost queue reads with `>=`, ascending, without serial matching and with only the queue fields, so no name is excluded there.

**Conditions**

- Missing project or report mode skips project filtering.

**Porting notes**

- The extra condition text is inserted into the query as it is given, so callers are responsible for quoting it.

**Evidence** [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L1404–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1404-L1410) `update_entries_after.get_future_entries_to_repost`

**Tests cited** `TestStockLedgerEntry.test_repost_with_diverged_posting_datetime`

---

<a id="e-stk-ledger-337"></a>

### E-STK-LEDGER-337 · Load replay rows and simple dependants

`integration` · trigger `called-by:update_entries_after.get_sle_to_repost and include_dependant_sle_in_reposting` · applies to Stock Ledger Entry · confidence high

For nonempty names fetch full active entries with timestamp under update lock, otherwise return an empty list. A dependency lookup by detail returns only active rows with no dependency of their own, projecting pair and timing fields. The detail lookup is used for dependants of entries other than Manufacture or Repack Stock Entries, whose outputs are collected by another method.

**Conditions**

- Cancelled rows never qualify.

**Evidence** [stock_ledger.py L2943–2957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2943-L2957) `get_sle_entries_by_names`; [stock_ledger.py L2960–2969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2960-L2969) `get_sle_by_voucher_detail_no`; [stock_ledger.py L1291–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1291-L1292) `update_entries_after.get_sle_to_repost`; [stock_ledger.py L1317–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1317-L1320) `update_entries_after.include_dependant_sle_in_reposting`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_repost_does_not_revive_entry_cancelled_midway`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-338"></a>

### E-STK-LEDGER-338 · Find the next linked rate

`integration` · trigger `called-by:update_entries_after.get_next_linked_rate_entry` · applies to Stock Ledger Entry · confidence high

For the same pair require active status, rate recalculation and Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice or Subcontracting Receipt. Choose the first later timestamp or later creation at the same timestamp by ascending timestamp and creation. Return null if none.

**Conditions**

- All eligibility tests apply together.

**Evidence** [stock_ledger.py L2972–3001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2972-L3001) `get_next_linked_rate_entry`; [stock_ledger.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L82-L88) `<module>`

---

<a id="e-stk-ledger-339"></a>

### E-STK-LEDGER-339 · Collect unsettled change times

`integration` · trigger `called-by:update_entries_after.get_change_datetimes` · applies to Repost Item Valuation, Stock Ledger Entry · confidence high

Select submitted Queued, In Progress or Failed requests excluding accounting-only work and the supplied name. Include direct pair matches plus transaction requests joined by voucher type and number to matching pair entries. Concatenate nonempty combined request times without deduplication.

**Conditions**

- The transaction join includes cancelled ledger rows.

**Evidence** [stock_ledger.py L3004–3038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3004-L3038) `get_open_repost_datetimes`; [stock_ledger.py L81–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L81-L81) `<module>`

---

<a id="e-stk-ledger-340"></a>

### E-STK-LEDGER-340 · Bound history by creation

`integration` · trigger `called-by:get_valuation_rate and get_stock_value_difference` · applies to Stock Ledger Entry · confidence high

With creation use strictly earlier posting instants plus equal instants created strictly earlier. Without creation include all entries through the posting instant.

**Conditions**

- The tie-break requires a truthy creation value.

**Evidence** [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`, `TestStockLedgerEntry.test_previous_sle_includes_backdated_entry_created_later`, `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

---

<a id="e-stk-ledger-341"></a>

### E-STK-LEDGER-341 · Try a batch balance rate

`calculation` · trigger `called-by:update_entries_after.get_fallback_rate, Stock Entry row rating, Subcontracting Receipt secondary rating and get_incoming_rate` · applies to Stock Ledger Entry · confidence high

The valuation lookup takes a missing company from the warehouse. When a warehouse and a batch with `use_batchwise_valuation` enabled are supplied, it divides the sum of value changes by the sum of quantities over active ledger entries of the item and warehouse that carry that batch in their own `batch_no` field. It excludes the entries of the voucher with the same type and number only when a voucher number is supplied. With a posting instant it counts only earlier postings and, at the same instant, entries created earlier, or every entry at that instant when no creation is given. A non-null result, including zero, is returned at once; no matching rows or a zero quantity sum gives null and the lookup continues.

**Conditions**

- A warehouse and a batch are supplied and the batch has `use_batchwise_valuation` enabled.

**Edge cases**

- No company filter is applied to the sum beyond the warehouse.
- The quotient of a zero quantity sum is null on MariaDB; behaviour on another database was not established.

**Formula**

Rate = sum(`stock_value_difference`) / sum(`actual_qty`).

**Evidence** [stock_ledger.py L3050–3091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3091) `get_valuation_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`

---

<a id="e-stk-ledger-342"></a>

### E-STK-LEDGER-342 · Try bundle valuation

`calculation` · trigger `called-by:update_entries_after.get_fallback_rate, Stock Entry row rating, Subcontracting Receipt secondary rating and get_incoming_rate` · applies to Stock Ledger Entry · confidence high

When the direct batch lookup of [E-STK-LEDGER-341](/kb/rules/e-stk-ledger-3/#e-stk-ledger-341) gives nothing and both a warehouse and a serial and batch bundle are supplied, the lookup reads the `total_qty` and `posting_datetime` of the bundle and prices a synthetic issue of the absolute floating quantity at that instant, passing only item, warehouse and bundle, not the voucher or creation of the caller. It returns that absolute value change per unit directly ([E-STK-LEDGER-411](/kb/rules/e-stk-ledger-4/#e-stk-ledger-411)), replacing zero units with the summed availability and returning zero if that is also zero. The result ends the lookup even when it is zero, so history, item master fallbacks and the missing-rate refusal are all skipped.

**Conditions**

- The direct batch lookup returned nothing and a warehouse and bundle are both supplied; otherwise the lookup falls through to ordinary history.

**Edge cases**

- A bundle that holds no batch yields no batch value and therefore normally a zero rate.

**Formula**

Issue quantity = −abs(bundle `total_qty`).

**Evidence** [stock_ledger.py L3093–3113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3093-L3113) `get_valuation_rate`; [stock_ledger.py L3070–3091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3070-L3091) `get_valuation_rate`; [serial_batch_bundle.py L1143–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1157) `BatchNoValuation.get_incoming_rate`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-343"></a>

### E-STK-LEDGER-343 · Choose historical valuation

`integration` · trigger `called-by:update_entries_after.get_fallback_rate, Stock Entry row rating, Subcontracting Receipt secondary rating and get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Select the latest active nonnegative valuation rate for the pair by descending posting instant then creation. Exclude a matching type and number only when voucher number is supplied. Apply prior-ledger bounds only with posting timestamp. Return a found rate even if zero. This search follows the direct and bundled paths of [E-STK-LEDGER-342](/kb/rules/e-stk-ledger-3/#e-stk-ledger-342). With a timestamp include earlier postings and ties only for strictly earlier creations, allowing every tie when creation is absent. The entry must have a valuation rate of zero or more, so negative rates are skipped.

**Conditions**

- Undated lookup can see the latest entry.

**Evidence** [stock_ledger.py L3115–3142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3115-L3142) `get_valuation_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [stock_ledger.py L3093–3113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3093-L3113) `get_valuation_rate`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`, `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`, `TestStockLedgerEntry.test_undated_rate_lookup_reads_the_latest_entry`, `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

---

<a id="e-stk-ledger-344"></a>

### E-STK-LEDGER-344 · Fall back or require valuation

`validation` · trigger `called-by:update_entries_after.get_fallback_rate, Stock Entry row rating, Subcontracting Receipt secondary rating and get_incoming_rate` · applies to Stock Ledger Entry · confidence high

If enabled, try the first truthy item valuation rate, standard rate or buying price per stock unit. If none resolves, refuse only when zero is disallowed, errors are requested and perpetual inventory is active. Otherwise fall through without an explicit value. After the history searches fail, the defaults enable fallbacks and missing-rate errors and disallow zero. The buying price uses [E-STK-LEDGER-345](/kb/rules/e-stk-ledger-3/#e-stk-ledger-345).

**Conditions**

- The missing-rate exception requires all three flags after lookup failure.

**Settings**

- Company `enable_perpetual_inventory`: when off, a missing rate is not refused.

**Refused when**

- Explain that accounting needs a rate, identify item and voucher, suggest a zero allowance or receipt and suggest the item rate with fallbacks or detail costing rate without them.

**Edge cases**

- A zero item valuation rate or standard rate is treated as absent and the next fallback is tried. When nothing is found and nothing is refused, no value is returned.

**Evidence** [stock_ledger.py L3144–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3144-L3190) `get_valuation_rate`; [stock_ledger.py L3050–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3063) `get_valuation_rate`; [__init__.py L86–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L86-L91) `is_perpetual_inventory_enabled`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`, `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`, `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

---

<a id="e-stk-ledger-345"></a>

### E-STK-LEDGER-345 · Convert buying price

`calculation` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry · confidence high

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

`calculation` · trigger `called-by:repost_current_voucher` · applies to Stock Ledger Entry · confidence high

Recombine posting fields and use movement as quantity shift except for Stock Reconciliation which computes its own shift. Update active rows of the same pair strictly later, also including later creations at equal timestamp when creation exists outside cancellation. Stop strictly before the next limiting reconciliation by combined instant then creation. The ledger poster runs this for stock items with a nonzero movement or a Stock Reconciliation, after the current entry has been replayed (replay is skipped for a cancellation through a landed cost voucher).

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

**Evidence** [stock_ledger.py L3209–3247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3209-L3247) `update_qty_in_future_sle`; [stock_ledger.py L3453–3458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3453-L3458) `get_datetime_limit_condition`; [stock_ledger.py L2743–2774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2743-L2774) `get_sle_against_current_voucher`; [stock_ledger.py L1465–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1465-L1473) `update_entries_after.process_sle_against_current_timestamp`; [stock_ledger.py L1475–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1475-L1484) `update_entries_after.seed_previous_sle_for_cancellation`; [stock_ledger.py L320–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L320-L327) `make_sl_entries`; [stock_ledger.py L361–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L361-L387) `repost_current_voucher`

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

`calculation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Without a value shift leave rate, value and queue alone. Otherwise add the shift to stored value and divide by the new quantity unless zero, when the old rate survives. For FIFO or LIFO without serial or batch tracking replace the queue by a single shifted quantity and rate pair.

**Conditions**

- The queue rewrite requires an untracked queue method and nonzero shift.

**Porting notes**

- The update assigns value before quantity on purpose: MariaDB applies assignments left to right, so a port must compute value and rate from the pre-shift quantity.

**Formula**

New value = `stock_value` + shift. New rate = new value / new quantity for nonzero quantity.

**Evidence** [stock_ledger.py L3276–3287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3276-L3287) `set_value_shift_in_future_sle`; [stock_ledger.py L3263–3270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3263-L3270) `update_qty_in_future_sle`

**Tests cited** `TestStockLedgerEntry.test_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_fifo_transfer_after_cancel_with_pending_repost`, `TestStockLedgerEntry.test_issue_after_backdated_receipt_with_pending_repost`

---

<a id="e-stk-ledger-349"></a>

### E-STK-LEDGER-349 · Recover the shifted amount

`calculation` · trigger `called-by:set_value_shift_in_future_sle` · applies to Stock Ledger Entry · confidence high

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

`calculation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Bundles on submission or cancellation and active adjustments use signed movement. Other cancellations use current balance less a truthy previous supplied balance or movement when absent or zero. Other submissions look up the inclusive prior balance excluding the voucher and use the new balance alone if absent. The submission lookup locks the first active pair entry by descending posting instant and creation through the timestamp, excluding every entry with the same voucher number regardless of type. Equal-time creation is unrestricted.

**Conditions**

- The cancellation override requires truthy `previous_qty_after_transaction`.

**Formula**

Submission shift = asserted quantity − preceding balance, treating missing balance as zero.

**Evidence** [stock_ledger.py L3324–3354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3324-L3354) `get_stock_reco_qty_shift`; [stock_ledger.py L2777–2794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2777-L2794) `get_previous_sle_of_current_voucher`; [stock_ledger.py L2800–2826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2800-L2826) `get_previous_sle_of_current_voucher`; [stock_ledger.py L316–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L316-L318) `make_sl_entries`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-351"></a>

### E-STK-LEDGER-351 · Find the next reconciliation

`integration` · trigger `called-by:update_qty_in_future_sle and the repost scheduling test for Standard Cost items` · applies to Stock Ledger Entry · confidence high

The search returns the first active Stock Reconciliation entry of the item and warehouse whose voucher number differs from the current one, ordered by posting instant and then creation. It must be later than the current position: a later instant, or the same instant with a later creation; without a creation anchor the instant bound is inclusive. On MariaDB the pair index is forced and the row is locked. When that first entry is batch tracked (`has_batch_no` set or a direct `batch_no`), the search is repeated with the extra filter of [E-STK-LEDGER-352](/kb/rules/e-stk-ledger-3/#e-stk-ledger-352), which can leave no entry at all. The result is a list of at most one entry. For Standard Cost items the repost scheduler also uses this search: with no later reconciliation it queues no repost.

**Conditions**

- Only a batch-tracked first result triggers the second search.

**Edge cases**

- With no result, the future quantity shift has no upper limit.

**Evidence** [stock_ledger.py L3357–3370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3357-L3370) `get_next_reco_datetime_condition`; [stock_ledger.py L3373–3412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3373-L3412) `get_next_stock_reco`; [stock_ledger.py L3415–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3415-L3416) `is_batch_reco`; [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

**Tests cited** `TestStockLedgerEntry.test_get_next_stock_reco_respects_creation_order`, `TestStockLedgerEntry.test_get_next_stock_reco_uses_locking_read`, `TestStockLedgerEntry.test_locking_read_of_next_stock_reco_scans_only_its_item_warehouse`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-352"></a>

### E-STK-LEDGER-352 · Limit batch reconciliation scope

`integration` · trigger `called-by:get_next_stock_reco` · applies to Stock Ledger Entry · confidence high

Gather nonempty direct and bundle child batches. Always allow rows with batch flag zero and blank or null batch. Only with gathered batches also allow a matching direct batch or a bundle with a Stock Reconciliation child for one of those batches in the specified warehouse. The bundle search on reconciliation children applies no status or cancellation filter.

**Conditions**

- Without gathered batches only the unbatched condition remains.

**Evidence** [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_stock_reco`

---

<a id="e-stk-ledger-353"></a>

### E-STK-LEDGER-353 · Select future shortage checks

`validation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Skip negative bundled reconciliation legs whose detail counts positive units. Explicit negative permission skips remaining checks. Policy permission alone still checks reserved quantity on active negative movements with reserved stock and global negative permission off. Without permission skip nonnegative movements except reconciliation. Explicit permission defaults off.

**Conditions**

- Exclude negative bundled reconciliation legs for a positive detail count and requests that explicitly allow negative stock.
- With policy permission, check reservations only for an active issue with a reservation when global negative permission is off.
- Without permission, scan future balances for issues and reconciliations.

**Settings**

- Stock Settings `allow_negative_stock` exempts even the reservation check on this path.

**Evidence** [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestStockLedgerEntry.test_future_negative_qty_with_precision`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-354"></a>

### E-STK-LEDGER-354 · Reject a later warehouse deficit

`validation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

Take the first raw negative balance among active pair entries from the posting timestamp inclusive excluding this voucher number, ordered by posting instant then creation. Round just this first quantity and pass if absent or no longer negative.

**Conditions**

- After the bundled count exemption, neither explicit nor policy permission may apply and the row must be an issue or a Stock Reconciliation.
- Only a rounded deficit below zero fails.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- If the first raw deficit remains negative at the configured precision, raise `NegativeStockError` and give its unrounded magnitude, item, warehouse, later time and voucher.

**Edge cases**

- The search starts at the posting instant inclusive, so a negative balance on another voucher at the same instant counts even if it was created earlier.

**Evidence** [stock_ledger.py L3478–3490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3478-L3490) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3520–3533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3520-L3533) `is_negative_with_precision`; [stock_ledger.py L3536–3555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3536-L3555) `get_future_sle_with_negative_qty`; [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestStockLedgerEntry.test_future_negative_qty_with_precision`, `TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-355"></a>

### E-STK-LEDGER-355 · Reject later batch shortages

`validation` · trigger `called-by:update_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

For a direct batch compute cumulative signed movements over all its active pair history by posting timestamp then creation. Take one raw negative cumulative result at or beyond the posting time and test its rounded sign. Afterwards validate truthy reserved stock even without a direct batch. The cumulative query includes this voucher and has no same-time creation cutoff.

**Conditions**

- After the bundled count exemption, neither explicit nor policy permission may apply and the row must be an issue or a Stock Reconciliation. The pair check must have passed.
- A batch failure requires a direct batch and negative rounded cumulative quantity.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- Reject a deficit with batch, warehouse, raw magnitude, posting time and voucher.

**Edge cases**

- The outer query over the cumulative rows names no order, so which qualifying row is reported is not guaranteed by the statement itself.

**Porting notes**

- The outer limiting query specifies no independent order.

**Evidence** [stock_ledger.py L3492–3508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3492-L3508) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3520–3533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3520-L3533) `is_negative_with_precision`; [stock_ledger.py L3558–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3558-L3581) `get_future_sle_with_negative_batch_qty`; [stock_ledger.py L3461–3476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3461-L3476) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

---

<a id="e-stk-ledger-356"></a>

### E-STK-LEDGER-356 · Protect current reservations

`validation` · trigger `called-by:validate_negative_qty_in_future_sle` · applies to Stock Ledger Entry · confidence high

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

`validation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

Look up serial reservation details for the pair and requested serials. Intersect supplied serials with returned keys and allow the operation when empty. Join submitted Stock Reservation Entries in Serial and Batch mode for this pair with delivered quantity below reserved quantity to children by parent. Limit children to the supplied serials only when the list is nonempty. Build the serial-to-reservation map in ascending child creation order, keeping the last repeated key. The set intersection gives no guaranteed order for the example. No caller of this check exists at this commit.

**Conditions**

- A nonempty intersection is required to block.

**Refused when**

- When any requested serial is reserved, require release before use and show one conflicting serial and its linked reservation.

**Open questions**

- No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them.

**Evidence** [stock_ledger.py L3601–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3601-L3614) `validate_reserved_serial_nos`; [stock_reservation_entry.py L1195–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1195-L1220) `get_sre_reserved_serial_nos_details`

---

<a id="e-stk-ledger-358"></a>

### E-STK-LEDGER-358 · Protect reserved batches

`validation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

Only when batch reservations exist, fetch automated batch availability for the pair at the current instant. For each requested batch default missing available and reserved amounts to zero. Round their difference and permit deficits through 0.0001 in magnitude. Stop immediately on an empty reservation map. Use [E-STK-LEDGER-462](/kb/rules/e-stk-ledger-4/#e-stk-ledger-462) through [E-STK-LEDGER-466](/kb/rules/e-stk-ledger-4/#e-stk-ledger-466) to obtain the quantities, including the additional subtraction even where automatic availability already accounts for reservations. No caller of this check exists at this commit. Available quantities are indexed by batch number alone, so a later row of the same batch overwrites an earlier one. The reservation map holds outstanding child units of submitted Serial and Batch reservations of the pair ([E-STK-LEDGER-462](/kb/rules/e-stk-ledger-4/#e-stk-ledger-462)). The availability call asks for no reservation bypass, so it has already subtracted these reservations and the check can subtract them a second time ([E-STK-LEDGER-463](/kb/rules/e-stk-ledger-4/#e-stk-ledger-463)), and it caps each batch by its later balance ([E-STK-LEDGER-464](/kb/rules/e-stk-ledger-4/#e-stk-ledger-464)).

**Conditions**

- Only a nonempty reservation map starts availability checks. Refuse the first requested batch whose rounded difference is negative with magnitude strictly above 0.0001.

**Settings**

- Database `float_precision` defaults to 2.

**Refused when**

- Report the shortfall, batch, warehouse and current instant when beyond tolerance.

**Open questions**

- No caller of the reservation checks in the stock ledger module was found at this commit; a custom app could call them.

**Formula**

Free batch units = rounded(available − reserved).

**Evidence** [stock_ledger.py L3617–3643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3617-L3643) `validate_reserved_batch_nos`; [stock_ledger.py L3628–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3628-L3634) `validate_reserved_batch_nos`

---

<a id="e-stk-ledger-359"></a>

### E-STK-LEDGER-359 · Resolve negative stock permission

`permission` · trigger `called-by:replay settings, future shortage validation, Stock Entry validation and point-of-sale availability` · applies to Stock Ledger Entry · confidence high

Permit negative stock when the global switch is enabled or when an item is provided and its cached switch converts to a nonzero integer. Otherwise deny the exemption.

**Conditions**

- A global allowance suffices. Otherwise a supplied item must have a nonzero integer allowance.

**Settings**

- Stock Settings and Item `allow_negative_stock` are additive permissions.

**Evidence** [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestStockLedgerEntry.test_negative_fifo_valuation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-360"></a>

### E-STK-LEDGER-360 · Recognize an internal receipt

`validation` · trigger `called-by:update_entries_after.process_sle and get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Read only the voucher header. Return true when the supplier is internal and the represented company equals the voucher company. Otherwise return no affirmative result.

**Conditions**

- Both header conditions must hold.

**Evidence** [stock_ledger.py L3702–3711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3702-L3711) `is_internal_transfer`

**Tests cited** `TestStockLedgerEntry.test_internal_transfer_check_reads_only_the_receipt_header`

---

<a id="e-stk-ledger-361"></a>

### E-STK-LEDGER-361 · Transfer sales cost to purchases

`calculation` · trigger `called-by:update_entries_after.process_sle and get_incoming_outgoing_rate_from_transaction` · applies to Stock Ledger Entry · confidence high

Use the original detail link named for the scrubbed child type when present, otherwise the current detail. Purchase Receipt looks for a delivery note detail then packed delivery component. Other types use a sales invoice detail. Read its incoming rate or start at zero without a reference. Return it unchanged for outbound or rejected movements. For accepted stock add detail landed costs per absolute movement unit.

**Conditions**

- No landed amount is added for zero stock quantity.

**Edge cases**

- A reference row that yields no incoming rate is not coerced to zero before the landed cost is added.

**Formula**

Accepted rate = linked incoming rate + `landed_cost_voucher_amount` / absolute quantity for nonzero units.

**Evidence** [stock_ledger.py L3654–3690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3654-L3690) `get_incoming_rate_for_inter_company_transfer`; [stock_ledger.py L3693–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3693-L3699) `get_landed_cost_rate`

**Tests cited** `TestStockLedgerEntry.test_transfer_invariants`

---

<a id="e-stk-ledger-362"></a>

### E-STK-LEDGER-362 · Sum earlier ledger changes

`calculation` · trigger `called-by:update_entries_after.process_sle for adjustment entries and by Stock Reconciliation` · applies to Stock Ledger Entry · confidence high

For the active item and warehouse sum value changes using the combined posting instant. With creation include equal instants only for earlier creations. Without it include the full instant. Exclude supplied detail while retaining null details, otherwise exclude supplied voucher number. Default the result to floating zero.

**Conditions**

- Detail exclusion takes precedence over voucher exclusion.

**Formula**

Cumulative amount = sum of eligible `stock_value_difference`.

**Evidence** [stock_ledger.py L3714–3737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3714-L3737) `get_stock_value_difference`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`

**Tests cited** `TestStockClosingEntry.test_adjustment_entry_write_off_uses_ledger_basis_for_batched_item`

---

<a id="e-stk-ledger-363"></a>

### E-STK-LEDGER-363 · Price tracked issue children

`calculation` · trigger `called-by:update_entries_after.update_serial_batch_no_valuation` · applies to Stock Ledger Entry · confidence high

Request-cache bundle children by parent in index order. A serial takes its absolute mapped incoming rate or zero. Other rows use absolute batch average unless a queue exists for FIFO or LIFO and the batch is pooled. In that case withdraw negative movement by magnitude or append a nonnegative layer at absolute batch average. Serialize the resulting queue onto the child. Resolve the method for this item and company under [E-STK-LEDGER-156](/kb/rules/e-stk-ledger-2/#e-stk-ledger-156). Decode the provider queue when present and measure value before and after withdrawal using [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054). The withdrawal uses no outgoing price preference. A missing batch average converts to zero.

**Conditions**

- Queue mutation requires all three queue, method and pooled batch tests.

**Porting notes**

- The decoded queue object held by the provider is changed in place, so later pooled rows of the same bundle see earlier withdrawals when the provider holds it as a list.

**Formula**

Queue issue rate = absolute queue value change / absolute movement quantity.

**Evidence** [stock_ledger.py L3741–3747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3741-L3747) `get_serial_from_sabb`; [stock_ledger.py L3740–3740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3740-L3740) `<module>`; [stock_ledger.py L3750–3784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3750-L3784) `get_incoming_rate_for_serial_and_batch`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`; [valuation.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L120) `FIFOValuation.remove_stock`; [valuation.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L230) `LIFOValuation.remove_stock`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-364"></a>

### E-STK-LEDGER-364 · Identify production outputs

`validation` · trigger `called-by:update_entries_after dynamic pricing, produced-row test and dependant collection` · applies to Stock Ledger Entry · confidence high

Recognize repack by cached Stock Entry purpose and the broader production category by Manufacture or Repack. A manufactured finished good specifically requires a positive Stock Entry movement, Manufacture purpose and a marked finished detail.

**Conditions**

- Only the finished-good check requires a positive signed quantity and detail flag.

**Evidence** [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`; [stock_ledger.py L3787–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3787-L3787) `<module>`

**Tests cited** `TestStockLedgerEntry.test_fifo_dependent_consumption`, `TestStockLedgerEntry.test_fifo_multi_item_repack_consumption`

---

<a id="e-stk-ledger-365"></a>

### E-STK-LEDGER-365 · Trust a serial reconciliation balance

`validation` · trigger `called-by:update_entries_after.process_sle` · applies to Stock Ledger Entry · confidence high

Request the previous pair balance at the posting time excluding the named entry. With no predecessor or a falsy balance accept the data. Otherwise require an active negative movement for the same voucher detail. A missing negative leg returns false. Use the last active pair row through that posting instant by descending posting and creation, without a lock or creation cutoff. This may select a later sibling. The negative leg lookup has no additional item, warehouse, time or voucher condition. The replay uses the answer on the serialised path: for a Stock Reconciliation without a direct batch that passes, the running quantity is set to the recorded `qty_after_transaction`.

**Conditions**

- A nonzero preceding balance activates the detail check.
- The entry passed the availability check of [E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288); a failing entry is left unvalued and none of this applies.

**Evidence** [stock_ledger.py L3805–3827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3805-L3827) `has_correct_data`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [stock_ledger.py L1610–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1610-L1619) `update_entries_after.process_sle`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-366"></a>

### E-STK-LEDGER-366 · Offer bin recalculation

`permission` · trigger `client` · applies to Bin · confidence high

Each time the Bin form refreshes, the browser adds a recalculation button only if the user may write the Repost Item Valuation document type. Pressing it calls the bin method `recalculate_values` with the screen frozen, and on a successful response shows an alert for 2 seconds. The server method repeats the same write check, as described by [E-STK-LEDGER-005](/kb/rules/e-stk-ledger-1/#e-stk-ledger-005).

**Conditions**

- A user without write permission on Repost Item Valuation gets no button.

**Edge cases**

- The callback only shows the alert; it does not itself reload the form.

**Evidence** [bin.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.js#L4-L25) `<module>`; [bin.py L51–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L51-L61) `Bin.recalculate_values`

---

<a id="e-stk-ledger-367"></a>

### E-STK-LEDGER-367 · Filter request choices

`integration` · trigger `client` · applies to Repost Item Valuation · confidence high

The request form limits the warehouse picker to non-group warehouses (`is_group` 0), adding the company of the request when it has one. It limits the voucher type picker to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice, Stock Entry, Stock Reconciliation and Subcontracting Receipt. A voucher number picker limited to submitted documents of the request company is installed only if the document already has a `company` when the form is set up.

**Conditions**

- The warehouse company filter is evaluated each time the picker is used.

**Edge cases**

- When the document has no company at form setup, the voucher number picker has no company or submission filter, even if a company is filled in later.

**Porting notes**

- The voucher type restriction shown here lives in the browser script; the schema option of `voucher_type` is any DocType ([E-STK-LEDGER-378](/kb/rules/e-stk-ledger-4/#e-stk-ledger-378)).

**Evidence** [repost_item_valuation.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.js#L4-L42) `<module>`

---
