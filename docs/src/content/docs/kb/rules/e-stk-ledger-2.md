---
title: "E-STK-LEDGER: rules 122 to 246"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-122"></a>

### E-STK-LEDGER-122 · Start or resume a repost

`state` · trigger `called-by:repost` · applies to Repost Item Valuation · confidence high

Set the framework repost flag and return if the request no longer exists. Multiply the database transaction write ceiling by 4. Recover the original start from the progress file or use now. Set In Progress, merge eligible work, invalidate closings and commit outside tests. Only submitted Completed company closings ending on or after posting are invalidated. Locked matches are skipped.

**Conditions**

- An existing request is required to start.

**Steps**

1. Set the repost execution flag and confirm the request still exists.
2. Increase the write ceiling and recover or assign the starting instant.
3. Set In Progress, consider merging eligible jobs and invalidate closings before the initial commit outside tests.

**Refused when**

- A progress file path is recorded on the request (`reposting_data_file`) but no File record attached under that field matches it: reading the original start instant is refused, and the user is told the file is missing, that resuming would silently skip affected transactions during accounting reposting, and to restart the repost.
- The recorded progress file exists but cannot be decompressed and parsed: reading it is refused, and the user is told the file is corrupted, with the same warning and the advice to restart the repost.

**Edge cases**

- The worker itself checks no status or submission state; its callers decide. A missing or corrupted progress file makes the read fail inside the protected block of the worker, which is handled as a failure of the repost.

**Porting notes**

- Neither the flag nor the increased ceiling is explicitly restored here.

**Evidence** [repost_item_valuation.py L657–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L657-L672) `repost`; [repost_item_valuation.py L510–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L510-L512) `RepostItemValuation.get_saved_repost_started_at`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_ledger.py L777–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L777-L808) `get_reposting_data`

**Tests cited** `TestRepostItemValuation.test_resumed_repost_keeps_its_first_start_time`, `TestStockClosingEntryDates.test_restarted_repost_outdates_closing_made_while_it_failed`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-123"></a>

### E-STK-LEDGER-123 · Finish repost stages

`state` · trigger `called-by:repost` · applies to Repost Item Valuation · confidence high

Recalculate rates first only for flagged purchase receipts or invoices and then perform requested recreation. Accounting-only work runs just the accounting stage. Other work replays stock, captures pair boundaries, derives vouchers, processes accounting and updates project consumed material costs. Skip merged members, mark Completed, clear the progress link and permanently force-delete matching progress files ignoring permissions.

**Conditions**

- Recalculation requires a flagged purchase receipt or invoice. Recreation requires its own request flag.
- Accounting-only work bypasses stock processing and project cost refresh.
- Only successful completion retires merged members and removes the durable progress data.

**Steps**

1. Perform any requested purchase repricing and stock recreation in that order.
2. For full replay, rebuild stock and collect coverage and affected vouchers before accounting. Accounting-only requests use the accounting stage directly.
3. Refresh projects after full replay. Retire merged requests, complete the parent and discard saved progress.

**Evidence** [repost_item_valuation.py L674–693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L693) `repost`; [repost_item_valuation.py L751–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L751-L753) `remove_attached_file`; [repost_item_valuation.py L756–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L756-L765) `get_reposting_data_file_names`

**Tests cited** `TestRepostItemValuation.test_remove_attached_file`, `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`, `TestRepostItemValuation.test_queued_item_reposts_are_merged_into_one_pass`

---

<a id="e-stk-ledger-124"></a>

### E-STK-LEDGER-124 · Classify worker failures

`state` · trigger `called-by:repost` · applies to Repost Item Valuation · confidence high

Rethrow immediately in tests. Otherwise roll back, log, pop the latest message or its message field and append available traceback. Persist In Progress for job timeout, database deadlock or query timeout exceptions, or tracebacks containing timeout or deadlock found ignoring case. Persist Failed otherwise. Rethrow job timeouts after saving. Notify on nonrecoverable failure only with an enabled default outgoing account. Always commit in the finalizer outside tests. Write diagnostic text to `error_log` with the status. Without a logged message start with empty text. Following notification the worker writes Failed again.

**Conditions**

- Test execution propagates the exception immediately.
- Outside tests, a job timeout, query timeout, deadlock or matching traceback text selects In Progress. Other failures select Failed.
- Only a nonrecoverable failure with an enabled default outgoing account triggers notification.

**Steps**

1. Propagate errors directly in tests. Otherwise roll back and log the error before collecting the diagnostic text.
2. Classify the exception and traceback, save the retry or failure state and rethrow job timeouts.
3. Send eligible failure notifications and commit in the non-test finalizer.

**Refused when**

- A job timeout aborts further work after recording the retry state.
- In tests any exception propagates.

**Edge cases**

- A later successful run writes only the status and progress link, so the earlier `error_log` text remains.

**Evidence** [repost_item_valuation.py L695–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L695-L748) `repost`; [repost_item_valuation.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L48-L48) `<module>`; [repost_item_valuation.py L689–693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L689-L693) `repost`

---

<a id="e-stk-ledger-125"></a>

### E-STK-LEDGER-125 · Select stock replay inputs

`integration` · trigger `called-by:repost_sl_entries` · applies to Repost Item Valuation · confidence high

For Transaction pass voucher type and number to future replay. Otherwise pass the item request list. Both paths forward the request, negative stock, landed cost and zero rate flags unchanged. The worker reaches this call only outside accounting-only work. Use a decoded saved pair list only if it has multiple rows, otherwise construct a singleton from the current request’s pair and timing information.

**Conditions**

- The basis selects exactly one input form.

**Evidence** [repost_item_valuation.py L768–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L768-L785) `repost_sl_entries`; [repost_item_valuation.py L541–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L541-L547) `RepostItemValuation.get_item_reposts`; [repost_item_valuation.py L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L641-L649) `get_repost_item`; [repost_item_valuation.py L549–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L549-L559) `RepostItemValuation.skip_merged_reposts`; [repost_item_valuation.py L680–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L680-L683) `repost`

**Tests cited** `TestRepostItemValuation.test_repost_uses_allow_zero_rate`, `TestRepostItemValuation.test_create_item_wise_repost_item_valuation_entries`

---

<a id="e-stk-ledger-126"></a>

### E-STK-LEDGER-126 · Route accounting replay

`integration` · trigger `called-by:repost_gl_entries` · applies to Repost Item Valuation · confidence medium

Skip accounting when perpetual inventory is off. Accounting-only transactions replay the single named voucher directly with posting date, company and request. Otherwise obtain vouchers only if the list is null. Queue separate accounting requests only for enabled item and warehouse work that includes stock. All other work uses direct accounting replay. Use the request-local company cache of the perpetual inventory switch, defaulting a falsy setting to zero. A missing company selects the test company in tests and the default company otherwise.

**Conditions**

- The company uses perpetual inventory.
- Accounting-only work for a transaction goes directly to the voucher processor.
- Separate accounting requires item and warehouse scope, stock processing and `enable_separate_reposting_for_gl`.

**Settings**

- Stock Reposting Settings `enable_separate_reposting_for_gl` separates eligible pair work.
- Company `enable_perpetual_inventory` enables this accounting check or replay.

**Edge cases**

- An accounting-only request whose basis is not Transaction cannot reach this point after validation, which clears the flag.

**Open questions**

- Which account roles and amounts does the external voucher posting routine regenerate?

**Evidence** [repost_item_valuation.py L788–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L788-L824) `repost_gl_entries`; [__init__.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L90) `is_perpetual_inventory_enabled`; [repost_item_valuation.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L131-L133) `RepostItemValuation.reset_repost_only_accounting_ledgers`

**Tests cited** `TestRepostItemValuation.test_gl_repost_progress`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`, `TestRepostItemValuation.test_gl_repost_leaves_a_cancelled_voucher_alone`, `TestRepostItemValuation.test_gl_complete_gl_reposting`, `TestRepostItemValuation.test_duplicate_ple_on_repost`

---

<a id="e-stk-ledger-127"></a>

### E-STK-LEDGER-127 · Bound accounting dependencies

`integration` · trigger `called-by:get_reposted_vouchers` · applies to Repost Item Valuation · confidence high

Affected vouchers are the directly dependent ones followed by the transactions recorded in the progress data of the replay, without removing duplicates between the two. For Transaction requests the item and warehouse sets come from the source document and from its repost pairs; otherwise from the request item list. The two sets are applied independently to the future ledger query of [E-STK-LEDGER-399](/kb/rules/e-stk-ledger-4/#e-stk-ledger-399), from the request posting date and time. An upper bound is passed only when the company uses perpetual inventory, the pair list is nonempty and every pair has a saved coverage end; the bound is the latest of those ends. The source document takes distinct populated item codes and warehouses from its item and packed rows, adding source and target warehouses for Stock Entry, and two empty lists when it has neither table.

**Conditions**

- An incomplete boundary set leaves the upper bound unset.

**Evidence** [repost_item_valuation.py L827–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L827-L828) `get_reposted_vouchers`; [repost_item_valuation.py L831–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L831-L859) `_get_directly_dependent_vouchers`; [repost_item_valuation.py L862–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L862-L870) `get_reposted_till`; [utils.py L1919–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1919-L1951) `get_future_stock_vouchers`; [stock_controller.py L1269–1290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1269-L1290) `StockController.get_items_and_warehouses`; [stock_ledger.py L745–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L745-L752) `get_affected_transactions`

**Tests cited** `TestStockLedgerEntry.test_dependent_gl_entry_reposting`

---

<a id="e-stk-ledger-128"></a>

### E-STK-LEDGER-128 · Notify role members

`automation` · trigger `called-by:notify_error_to_stock_managers` · applies to Repost Item Valuation · confidence high

Email all users of the configured role or Stock Manager when blank. Link the request and ask recipients to resolve the problem and restart. The supplied traceback is not included in the mail body. Resolve distinct enabled users by matching role assignment parent to user name, excluding Administrator. Notification requires failure outside tests, a nonrecoverable error and an enabled default outgoing email account.

**Settings**

- Stock Reposting Settings `notify_reposting_error_to_role` selects recipients.

**Evidence** [repost_item_valuation.py L873–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L873-L888) `notify_error_to_stock_managers`; [repost_item_valuation.py L891–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L891-L899) `get_recipients`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`; [repost_item_valuation.py L695–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L695-L744) `repost`

**Tests cited** `TestStockRepostingSettingsNotification.test_notify_reposting_error_to_role`

---

<a id="e-stk-ledger-129"></a>

### E-STK-LEDGER-129 · Schedule parallel replay

`automation` · trigger `scheduler:0/15 * * * *` · applies to Repost Item Valuation · confidence high

Every 15 minutes when parallel mode and the time window permit, inspect up to 100 times the configured parallel count, defaulting the count to 4. Skip active names. Run nonpair or accounting-only requests inline. For pair work skip active or already selected items across warehouses. Add each new item, stop if the distinct count now exceeds capacity and otherwise enqueue it. Use submitted Queued or In Progress requests created through now in ascending combined posting time, creation and status order. Apply the time rules of [E-STK-LEDGER-135](/kb/rules/e-stk-ledger-2/#e-stk-ledger-135).

**Conditions**

- Parallel mode and an allowed instant are required.

**Steps**

1. Check parallel mode and the time window and load a bounded slice of pending work.
2. Ignore active requests and run transaction or accounting-only work inline.
3. Reserve each new eligible item across warehouses. Stop when the selected count exceeds capacity, otherwise enqueue the request.

**Settings**

- Stock Reposting Settings `enable_parallel_reposting` and `no_of_parallel_reposting` control dispatch.

**Edge cases**

- Items of jobs already active count toward the capacity, and reaching capacity ends the loop, so later transaction or accounting-only entries in that slice are not run either.
- Inline entries run inside the dispatcher job and get no continuation dispatch.

**Evidence** [repost_item_valuation.py L905–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L905-L939) `run_parallel_reposting`; [hooks.py L543–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L543-L548) `<module>`; [repost_item_valuation.py L1026–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1026-L1045) `get_repost_item_valuation_entries`

**Tests cited** `TestRepostItemValuation.test_parallel_reposting_excludes_items_with_active_jobs`

---

<a id="e-stk-ledger-130"></a>

### E-STK-LEDGER-130 · Detect occupied items

`integration` · trigger `called-by:get_entries_with_active_jobs` · applies to Repost Item Valuation · confidence high

Combine queued and started job identifiers from the long queue. Keep only identifiers prefixed by the site, two vertical bars and the repost entry prefix. Strip that prefix, read the named requests and collect distinct nonempty item codes. No names gives an empty set.

**Conditions**

- Only jobs with the site-specific prefix count.

**Evidence** [repost_item_valuation.py L964–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L964-L971) `get_entries_with_active_jobs`; [repost_item_valuation.py L974–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L974-L984) `get_items_with_active_reposting`; [repost_item_valuation.py L902–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L902-L902) `<module>`

**Tests cited** `TestRepostItemValuation.test_parallel_reposting_excludes_items_with_active_jobs`

---

<a id="e-stk-ledger-131"></a>

### E-STK-LEDGER-131 · Continue parallel batches

`automation` · trigger `called-by:enqueue_reposting_entry` · applies to Repost Item Valuation · confidence high

Dispatch each entry on the long queue with an identifier built from the prefix and name and continuation enabled. When continuation is requested enqueue the parallel dispatcher in a finalizer even on failure. Both jobs use deduplication and a timeout of 1800 seconds. Direct execution defaults to no continuation.

**Conditions**

- The continuation flag controls follow-up dispatch.

**Evidence** [repost_item_valuation.py L942–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L942-L951) `enqueue_reposting_entry`; [repost_item_valuation.py L954–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L954-L961) `enqueue_parallel_reposting`; [repost_item_valuation.py L1002–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1002-L1007) `execute_reposting_entry`; [repost_item_valuation.py L902–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L902-L902) `<module>`

**Tests cited** `TestRepostItemValuation.test_reposting_entry_continues_with_next_batch`, `TestRepostItemValuation.test_enqueue_reposting_entry_is_deduplicated`

---

<a id="e-stk-ledger-132"></a>

### E-STK-LEDGER-132 · Run hourly serial replay

`automation` · trigger `scheduler:hourly_maintenance` · applies to Repost Item Valuation · confidence high

During hourly maintenance skip parallel sites and disallowed times. Otherwise load pending requests without a limit and execute each by name in returned order. Use submitted Queued or In Progress requests created through now in ascending combined posting time, creation and status order. Apply the time rules of [E-STK-LEDGER-135](/kb/rules/e-stk-ledger-2/#e-stk-ledger-135).

**Conditions**

- Parallel processing is disabled and the time slot permits work.

**Settings**

- Stock Reposting Settings `enable_parallel_reposting` suppresses serial execution.

**Edge cases**

- A job timeout raised by one entry propagates and ends the loop.

**Evidence** [repost_item_valuation.py L987–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L987-L999) `repost_entries`; [hooks.py L557–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L559) `<module>`; [repost_item_valuation.py L1026–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1026-L1045) `get_repost_item_valuation_entries`; [repost_item_valuation.py L733–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L733-L735) `repost`

---

<a id="e-stk-ledger-133"></a>

### E-STK-LEDGER-133 · Check prerequisites immediately before replay

`state` · trigger `called-by:_execute_reposting_entry` · applies to Repost Item Valuation · confidence high

Reload by name. For accounting-only work with a reference wait unless its status is Completed or Skipped. Run only Queued or In Progress requests and deduplicate similar requests only after a Completed result.

**Conditions**

- An accounting-only request with a reference requires that reference to be Completed or Skipped.
- The reloaded request must be Queued or In Progress. Only completion activates deduplication.

**Edge cases**

- If the referenced request no longer exists, its status reads empty and the accounting-only request is never run by these lines.
- Deduplication runs only when the in-memory status of this run ends as Completed.

**Evidence** [repost_item_valuation.py L1010–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1010-L1023) `_execute_reposting_entry`

**Tests cited** `TestRepostItemValuation.test_later_repost_is_skipped_only_after_a_completed_repost`

---

<a id="e-stk-ledger-134"></a>

### E-STK-LEDGER-134 · Order the pending queue

`integration` · trigger `called-by:get_repost_item_valuation_entries` · applies to Repost Item Valuation · confidence high

Select submitted Queued and In Progress requests created no later than now. Order ascending by combined posting instant, creation then status. Apply an integer limit only for a truthy limit argument.

**Conditions**

- Future creation and other statuses are excluded.

**Evidence** [repost_item_valuation.py L1026–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1026-L1045) `get_repost_item_valuation_entries`

---

<a id="e-stk-ledger-135"></a>

### E-STK-LEDGER-135 · Evaluate allowed times

`validation` · trigger `called-by:in_configured_timeslot` · applies to Repost Item Valuation · confidence high

Use supplied settings or cached settings. Permit all times when limits are off or today is the exempt weekday. Otherwise parse both endpoints and supplied time or now as durations. For start before end include the closed interval. Otherwise include times at or after start or at or before end, so equal endpoints admit all times.

**Conditions**

- Limits are effective only outside the exempt weekday.

**Settings**

- Stock Reposting Settings `limit_reposting_timeslot` uses `start_time`, `end_time` and `limits_dont_apply_on`.

**Evidence** [repost_item_valuation.py L1048–1068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1048-L1068) `in_configured_timeslot`

**Tests cited** `TestRepostItemValuation.test_repost_time_slot`, `TestStockRepostingSettings.test_widened_overnight_timeslot_runs_past_midnight`, `TestStockRepostingSettings.test_timeslot_compares_unpadded_end_time`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-136"></a>

### E-STK-LEDGER-136 · Request site-wide execution

`automation` · trigger `api:erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.execute_repost_item_valuation` · applies to Repost Item Valuation · confidence high

On POST require Repost Item Valuation write access. With time limits disabled or today exempt, allow dispatch at any time. Otherwise include both endpoints, wrapping overnight when start exceeds end and accepting every time for equal endpoints. Outside the window point to settings and return false. Otherwise force-enqueue the registered parallel dispatcher if parallelism is enabled or the serial dispatcher if disabled. Return true even without a matching scheduled job.

**Conditions**

- The caller uses POST with write permission.
- Only an allowed time permits the scheduler lookup and enqueue attempt.
- Limits are effective only outside the exempt weekday.

**Settings**

- Stock Reposting Settings `enable_parallel_reposting` selects the parallel job.
- Stock Reposting Settings `limit_reposting_timeslot` uses `start_time`, `end_time` and `limits_dont_apply_on`.

**Refused when**

- Deny manual dispatch without write access.
- Outside permitted hours, decline to start the job, direct the user to the repost settings and return false.

**Evidence** [repost_item_valuation.py L1072–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1072-L1096) `execute_repost_item_valuation`; [repost_item_valuation.py L1071–1071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1071-L1071) `<module>`; [repost_item_valuation.py L1048–1068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1048-L1068) `in_configured_timeslot`

**Tests cited** `TestStockRepostingSettings.test_manual_start_outside_timeslot_is_not_reported_as_started`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-137"></a>

### E-STK-LEDGER-137 · Queue accounting children

`automation` · trigger `called-by:make_reposting_for_accounting_ledgers` · applies to Repost Item Valuation · confidence high

A map of the submitted Queued accounting-only requests that already reference this parent is built by voucher type and number. For every transaction not in that map a new Repost Item Valuation is submitted with the company, voucher type, voucher number, the accounting-only flag and the parent as `reposting_reference`, ignoring permissions. Its basis defaults to Transaction, so the framework fills posting date and time from the source voucher when the new document is inserted. A failure is caught per voucher; after the loop all failures are logged together on the parent and the parent itself continues.

**Conditions**

- Only an existing queued child in the initial map suppresses creation.

**Steps**

1. Index pending accounting children of this request by voucher identity.
2. For each input absent from that initial index, try to submit a linked accounting request.
3. Continue after errors and log the collected failures on the parent.

**Edge cases**

- The loop does not extend that map as it submits.
- A child that already ran or failed is no longer Queued, so a resumed parent can queue another child for the same voucher.
- Each child passes the normal validation, so closed periods and freezes on the voucher date make its submission fail and be logged.

**Evidence** [repost_item_valuation.py L1099–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1099-L1120) `make_reposting_for_accounting_ledgers`; [repost_item_valuation.py L1123–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1123-L1143) `get_existing_reposting_only_gl_entries`; [repost_item_valuation.json L64–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L64-L77) `<module>`; [document.py L3166–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3166-L3175) `Document.get_invalid_links`; [repost_item_valuation.json L144–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.json#L144-L149) `<module>`

**Tests cited** `TestRepostItemValuation.test_accounting_ledger_repost_that_cannot_be_queued_is_logged`

---

<a id="e-stk-ledger-138"></a>

### E-STK-LEDGER-138 · Sum live bin values

`calculation` · trigger `called-by:none (no caller found)` · applies to Bin · confidence high

Join bins to items and omit disabled items, treating null as enabled. Optionally match one item and include warehouse nodes whose left boundary lies within the requested node’s inclusive tree range. Return the raw database aggregate result. No caller of this function exists at this commit. It returns the fetched result rows rather than a single number.

**Conditions**

- Filters apply only when supplied.

**Open questions**

- A custom app could call this function.

**Formula**

Value = sum of matching `stock_value`.

**Evidence** [utils.py L34–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L34-L60) `get_stock_value_from_bin`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-139"></a>

### E-STK-LEDGER-139 · Sum historical movement values

`calculation` · trigger `called-by:Period Closing Voucher, account versus stock value comparison and Quick Stock Balance` · applies to Stock Ledger Entry · confidence high

Default the date to today and sum noncancelled value changes through it inclusive with optional item and company equality. Normalize a supplied warehouse string to a list, deduplicate names and add children for each original group. No warehouse input leaves all eligible. Group expansion includes the group itself and all descendants in left-bound order without permission filtering.

**Conditions**

- Only active rows through the date contribute.

**Edge cases**

- An empty warehouse list is treated like no list, so every warehouse is summed.
- Only the posting date is compared; the posting time is ignored.

**Formula**

Value = sum of `stock_value_difference` or zero when null.

**Evidence** [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-140"></a>

### E-STK-LEDGER-140 · Enforce company restrictions

`permission` · trigger `called-by:get_incoming_rate, Stock Entry and Asset Capitalization item detail lookups` · applies to Stock Ledger Entry · confidence high

Ignore an absent company. Obtain the current user’s allowed companies for Item. An empty result permits all companies. Include Company permissions with no application scope or with Item scope. A missing Company permission list or no applicable rows is unrestricted.

**Conditions**

- A supplied company is outside a nonempty allowed set.

**Refused when**

- Raise a permission denial identifying that company.

**Evidence** [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`; [company_restriction.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L70) `get_allowed_companies`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="e-stk-ledger-141"></a>

### E-STK-LEDGER-141 · Authorize balance queries

`permission` · trigger `api:erpnext.stock.utils.get_stock_balance` · applies to Stock Ledger Entry · confidence high

Require Item read and user permission for the named item and warehouse before forwarding the date, time, optional rate and serial flags and dimension mapping to the balance reader. For each required user-permission check convert the name to text and deny blank or missing documents. Check the loaded document against the session user’s permissions, restoring the caller’s message log afterwards.

**Conditions**

- All required permissions must pass.

**Refused when**

- Reject a caller lacking Item read access.
- Reject a disallowed item or warehouse.

**Evidence** [utils.py L112–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L112-L133) `get_stock_balance`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L253) `_is_within_user_permissions`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-142"></a>

### E-STK-LEDGER-142 · Select historical balance

`validation` · trigger `called-by:get_stock_balance, validate_reserved_stock, stock reconciliation, stock reservation, putaway rules and the warehouse capacity dashboard` · applies to Stock Ledger Entry · confidence high

Require Item read again. Default null date and null time independently to current values. For every supplied dimension require a configured field name, add an equality condition with the supplied value and request the preceding ledger entry using all those predicates.

**Conditions**

- Only supplied dimensions add conditions.

**Refused when**

- Deny access without Item read.
- Reject an unknown dimension key and identify the invalid field.

**Evidence** [utils.py L136–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L180) `_get_stock_balance`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-143"></a>

### E-STK-LEDGER-143 · Shape balance responses

`integration` · trigger `called-by:get_stock_balance, validate_reserved_stock, stock reconciliation, stock reservation, putaway rules and the warehouse capacity dashboard` · applies to Stock Ledger Entry · confidence high

Return the preceding quantity or zero by default. When valuation is requested include rate with both values zero on a miss. Only when serials are also requested fetch availability at the combined instant with `ignore_warehouse` and `ignore_reserved_stock` enabled. Append newline-separated serials or an empty string for no serials, but null when the ledger entry itself is absent. The serial query still uses active movements for the pair through the instant, ordered by posting then creation. Count each bundled or parsed inline serial positively on receipts and negatively otherwise. Keep positive counts, ignoring stock reservations but excluding outstanding unconsolidated point-of-sale serials net of returns. Lock matching item serial masters by creation then name up to 10000000, without filtering their current warehouse. Dimension filters are not forwarded to this query.

**Conditions**

- Serial output requires both `with_valuation_rate` and `with_serial_no`.

**Porting notes**

- The serial lookup locks serial master rows even though the caller only reads a balance.

**Evidence** [utils.py L182–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L182-L208) `_get_stock_balance`; [serial_and_batch_bundle.py L3140–3165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3165) `get_available_serial_nos`; [serial_and_batch_bundle.py L3199–3238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3199-L3238) `get_available_serial_nos`; [serial_and_batch_bundle.py L3298–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3298-L3347) `get_serial_nos_based_on_filters`; [serial_and_batch_bundle.py L3389–3390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3389-L3390) `get_serial_nos_based_on_posting_date`; [serial_and_batch_bundle.py L3393–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3393-L3413) `get_in_stock_serial_nos`; [serial_and_batch_bundle.py L3507–3521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3507-L3521) `get_reserved_serial_nos_for_pos`; [serial_and_batch_bundle.py L4293–4363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4293-L4363) `get_stock_ledgers_for_serial_nos`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-144"></a>

### E-STK-LEDGER-144 · Query current quantity

`calculation` · trigger `api:erpnext.stock.utils.get_latest_stock_qty, called from the Work Order form and a shared client utility` · applies to Bin · confidence high

Require Item read and user permission on a supplied warehouse. Sum the item’s bin quantity across all warehouses if omitted, an exact leaf if supplied, or all nodes contained inclusively within a group’s left and right bounds. Return the database sum without a null replacement. For each required user-permission check convert the name to text and deny blank or missing documents. Check the loaded document against the session user’s permissions, restoring the caller’s message log afterwards.

**Conditions**

- Warehouse restriction applies only to a supplied warehouse.

**Refused when**

- Deny callers without Item read or permission on the requested warehouse.

**Formula**

Quantity = sum of `actual_qty`.

**Evidence** [utils.py L218–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L218-L245) `get_latest_stock_qty`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L253) `_is_within_user_permissions`

---

<a id="e-stk-ledger-145"></a>

### E-STK-LEDGER-145 · Bulk bin totals

`calculation` · trigger `called-by:Work Order availability check` · applies to Bin · confidence high

An empty warehouse mapping returns an empty result before permission checks. Otherwise require Item read and group requested bin quantities by item separately per requested warehouse. Match a leaf exactly or use inclusive nested bounds for groups. Key results by item and requested warehouse, omitting missing groups.

**Conditions**

- The input mapping is nonempty.

**Refused when**

- Deny a nonempty request lacking Item read.

**Formula**

Total per key = sum of `actual_qty`.

**Evidence** [utils.py L248–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L248-L267) `get_latest_stock_qty_for_items`; [utils.py L270–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L270-L277) `get_bin_warehouse_condition`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-146"></a>

### E-STK-LEDGER-146 · Build a bin quantity map for document rows

`integration` · trigger `called-by:POS Invoice and Sales Invoice stock checks` · applies to Bin · confidence high

From the rows that carry both an item and a warehouse, the lookup collects the distinct items and warehouses and reads `actual_qty`, `projected_qty` and `reserved_stock` of every bin in their cross-product, keyed by item and warehouse. With no complete row it returns an empty map without querying.

**Conditions**

- Only complete input pairs seed the quantity lookup.

**Evidence** [utils.py L292–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L292-L309) `get_bin_qty_map`

---

<a id="e-stk-ledger-147"></a>

### E-STK-LEDGER-147 · Resolve a bin safely

`state` · trigger `called-by:get_bin and get_or_make_bin users across stock, buying, manufacturing and subcontracting` · applies to Bin · confidence high

Look up the item and warehouse pair and create a missing bin without permission checks behind a savepoint. When uniqueness fails, roll back only to that savepoint and read the latest matching document. The name helper returns the identifier while the document helper marks even existing bins to bypass permissions.

**Conditions**

- Creation requires a missing pair. Only uniqueness errors trigger recovery.

**Steps**

1. Look up the pair and establish a savepoint if it is missing.
2. Attempt the permission-bypassing insert.
3. On a uniqueness conflict return to the savepoint and read the concurrently created bin.

**Evidence** [utils.py L312–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L312-L319) `get_bin`; [utils.py L322–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L322-L328) `get_or_make_bin`; [utils.py L359–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L359-L372) `_create_bin`

**Tests cited** `TestBin.test_concurrent_inserts`, `TestStockLedgerEntry.test_bin_after_a_failed_submit_reuses_its_name`

---

<a id="e-stk-ledger-148"></a>

### E-STK-LEDGER-148 · Lock existing bins deterministically

`state` · trigger `called-by:StockController when it locks the bins of a voucher` · applies to Bin · confidence high

For nonempty pairs read existing names by sorted tuple membership, then lock matching rows for update in name order. Skip an empty match. Only MariaDB gets a statement-local lock wait override.

**Conditions**

- The second query requires existing bin names.

**Settings**

- Site `bin_lock_wait_timeout` is converted to an integer and defaults to 600 if falsy.

**Evidence** [utils.py L331–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L348) `lock_bins`; [utils.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L351-L356) `get_bin_lock_wait_clause`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-149"></a>

### E-STK-LEDGER-149 · Authorize rate lookup

`permission` · trigger `api:erpnext.stock.utils.get_incoming_rate, called from the transaction, Stock Entry and Asset Repair forms` · applies to Stock Ledger Entry · confidence high

Parse the incoming arguments. Require Item select on the named document when the mapping supplies an item and otherwise require type-level select. Read item and warehouse only from mappings. Both missing-rate errors and fallback pricing default on. After all authorization checks both options are forwarded unchanged to the internal calculator.

**Conditions**

- A named item triggers a document-specific check.

**Refused when**

- Deny callers lacking the applicable select permission.

**Evidence** [utils.py L376–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L376-L388) `get_incoming_rate`; [utils.py L375–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L375-L388) `<module>`; [utils.py L405–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L405-L412) `get_incoming_rate`

---

<a id="e-stk-ledger-150"></a>

### E-STK-LEDGER-150 · Constrain the rate lookup to permitted warehouses

`permission` · trigger `api:erpnext.stock.utils.get_incoming_rate, called from the transaction, Stock Entry and Asset Repair forms` · applies to Stock Ledger Entry · confidence high

When a warehouse is supplied, the lookup collects from the session user permissions only the Warehouse grants that name a document and have no application scope (`applicable_for`). If that set is not empty and the warehouse is not in it, the request is refused. An empty set imposes no restriction. The company checks of [E-STK-LEDGER-436](/kb/rules/e-stk-ledger-4/#e-stk-ledger-436) follow.

**Conditions**

- Only a truthy warehouse read from a mapping of arguments is checked.

**Refused when**

- Deny a warehouse outside the nonempty set of unscoped Warehouse permissions.

**Evidence** [utils.py L382–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L382-L403) `get_incoming_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-151"></a>

### E-STK-LEDGER-151 · Prioritize standard rates

`defaulting` · trigger `called-by:get_incoming_rate and server rate lookups for stock entry, selling, buying, subcontracting, reconciliation, asset capitalization, sales return and gross profit` · applies to Stock Ledger Entry · confidence high

Decode string inputs and derive a missing posting timestamp when a date exists. Read tracking flags and method. Standard Cost selects the company item standard rate for the posting date before any tracked valuation. A serialized item with serial-wise pricing disabled skips both serial and batch branches. Use the latest submitted company cost effective through the posting date or today, breaking ties by newest creation. A missing cost reaches general valuation under [E-STK-LEDGER-154](/kb/rules/e-stk-ledger-2/#e-stk-ledger-154). Zero is retained.

**Conditions**

- Standard Cost bypasses batch pricing regardless of other switches.

**Settings**

- Item `use_serial_no_wise_valuation` controls tracked pricing for serialized items.

**Evidence** [utils.py L415–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L452) `_get_incoming_rate`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [utils.py L511–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L540) `_get_incoming_rate`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-152"></a>

### E-STK-LEDGER-152 · Decide batch pooling

`validation` · trigger `called-by:get_incoming_rate and server rate lookups for stock entry, selling, buying, subcontracting, reconciliation, asset capitalization, sales return and gross profit` · applies to Stock Ledger Entry · confidence high

Use the named batch alone unless a bundle replaces the list with its child batches. A nonempty list with any matching Batch marked for batchwise valuation overrides global pooling. Standard Cost always skips batch valuation. This gate does not look at the valuation method apart from Standard Cost, so with the global option on it also suppresses batch pricing for FIFO and LIFO batches that are not marked for batchwise valuation.

**Conditions**

- The global skip requires no qualifying batch.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` suppresses batch pricing unless a Batch has `use_batchwise_valuation` enabled.

**Evidence** [utils.py L444–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L444-L447) `_get_incoming_rate`; [utils.py L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L543-L554) `has_batchwise_valued_batch`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

---

<a id="e-stk-ledger-153"></a>

### E-STK-LEDGER-153 · Dispatch tracked incoming rates

`integration` · trigger `called-by:get_incoming_rate and server rate lookups for stock entry, selling, buying, subcontracting, reconciliation, asset capitalization, sales return and gross profit` · applies to Stock Ledger Entry · confidence high

When tracked valuation is permitted, copy requested quantity to movement quantity. Prefer serialized bundle pricing, then batch-tracked bundle pricing if batch valuation is allowed. Without a bundle prefer nonblank legacy serial text parsed into serials, then a supplied batch mapped to the arguments when batch valuation is allowed. Return the selected provider’s incoming rate immediately. A bundle whose item fails both bundle tests leaves every tracked branch unused and falls to ordinary pricing. A tracked result is returned as the provider gives it, with no general fallback or missing-rate refusal from this function.

**Conditions**

- Bundle methods require the respective item tracking flag. Legacy paths require no bundle. All require serial and batch processing not to be suppressed.

**Steps**

1. Confirm tracked valuation is enabled and copy the quantity to the movement input.
2. With a bundle try serial valuation before permitted batch pricing.
3. Without a bundle prefer parsed serial text to a permitted direct batch. Return the selected incoming rate.

**Evidence** [utils.py L453–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L453-L482) `_get_incoming_rate`; [utils.py L484–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L484-L510) `_get_incoming_rate`

---

<a id="e-stk-ledger-154"></a>

### E-STK-LEDGER-154 · Resolve ordinary incoming rate

`calculation` · trigger `called-by:get_incoming_rate and server rate lookups for stock entry, selling, buying, subcontracting, reconciliation, asset capitalization, sales return and gross profit` · applies to Stock Ledger Entry · confidence high

For ordinary pricing outside Standard Cost after the tracking paths, clear the serial filter on a copy. Take one latest active entry through the posting instant by descending instant then creation, excluding a supplied ledger reference but allowing other equal-time siblings. For FIFO or LIFO decode the stored queue, treating absent or falsy queue data as empty. With lots, average the queue for nonnegative quantities or just the withdrawn units for negative quantities under [E-STK-LEDGER-157](/kb/rules/e-stk-ledger-2/#e-stk-ledger-157). Moving Average uses the recorded rate. Only a null result, including missing Standard Cost, reaches general valuation passing the pair, voucher type and number or name, zero choice, company currency, company, fallback and error flags, timestamp and creation, without batch or bundle. Return a float.

**Conditions**

- No tracked branch returned. Zero is retained without fallback.

**Edge cases**

- Without a posting date the preceding-entry search is bounded at 1900-01-01 and finds nothing, so the general valuation lookup runs without a time bound and reads the latest entry.

**Formula**

Ordinary rate = queue rate or preceding moving average rate with a null-only fallback.

**Evidence** [utils.py L511–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L540) `_get_incoming_rate`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [utils.py L600–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L600-L602) `get_fifo_rate`; [utils.py L605–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L605-L607) `get_lifo_rate`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [valuation.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L120) `FIFOValuation.remove_stock`; [valuation.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L230) `LIFOValuation.remove_stock`; [utils.py L441–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L441-L452) `_get_incoming_rate`

**Tests cited** `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`, `TestStockLedgerEntry.test_undated_rate_lookup_reads_the_latest_entry`, `TestStockLedgerEntry.test_undated_rate_lookup_reads_the_latest_entry`

---

<a id="e-stk-ledger-155"></a>

### E-STK-LEDGER-155 · Average serial purchase prices

`calculation` · trigger `called-by:none (no caller found)` · applies to Stock Ledger Entry · confidence high

Validate the serial input and take the database average of purchase rates for matching serial names. Convert the aggregate to a float. Use [E-STK-LEDGER-158](/kb/rules/e-stk-ledger-2/#e-stk-ledger-158) without a count check. A null mean converts to zero. No caller of this function exists at this commit.

**Conditions**

- Only matching names enter the aggregate.

**Refused when**

- When a parsed serial number occurs again, refuse the list and identify the first duplicate.

**Open questions**

- A custom app could call this function.
- An empty parsed serial list would build an empty membership list in the query; how the database treats that was not tested.

**Formula**

Mean = sum of non-null purchase rates / count of non-null purchase rates.

**Evidence** [utils.py L557–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L557-L568) `get_avg_purchase_rate`; [utils.py L624–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L636) `get_valid_serial_nos`

---

<a id="e-stk-ledger-156"></a>

### E-STK-LEDGER-156 · Resolve valuation policy

`defaulting` · trigger `called-by:ledger replay, rate lookups, stock documents and reports; the cache is cleared from the Item controller` · applies to Stock Ledger Entry · confidence high

Prefer the cached item method. If absent and a company was supplied return its cached method, even when empty. Only without a company use Stock Settings then FIFO. Cache per request and remove the wrapped function’s cache entry when invalidation is requested and a cache exists.

**Conditions**

- The global fallback requires no item override and no company.

**Settings**

- Item, Company and Stock Settings `valuation_method` have this conditional precedence.

**Evidence** [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L579–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L579) `<module>`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`

**Tests cited** `TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method`

---

<a id="e-stk-ledger-157"></a>

### E-STK-LEDGER-157 · Price queue withdrawals

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Use LIFO only for that method and FIFO otherwise. For nonnegative quantities average all lots. For negative quantities withdraw the absolute demand and average only the removed lots. A zero total quantity yields zero. Convert quantity to float before choosing the branch. The withdrawal uses default zero outgoing rate without a generator or purchase-return preference. Apply the independent near-zero tests of [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054) before division. The `get_fifo_rate` and `get_lifo_rate` wrappers have no caller.

**Conditions**

- The sign selects the averaging population.

**Edge cases**

- When the demand exceeds the queued lots, the shortfall is added to the removed lots at the last consumed rate, so the average covers the whole demand.

**Porting notes**

- The withdrawal operates on the supplied queue.

**Formula**

Rate = total value / total quantity when nonzero.

**Evidence** [utils.py L600–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L600-L602) `get_fifo_rate`; [utils.py L605–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L605-L607) `get_lifo_rate`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [valuation.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L120) `FIFOValuation.remove_stock`; [valuation.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L230) `LIFOValuation.remove_stock`

---

<a id="e-stk-ledger-158"></a>

### E-STK-LEDGER-158 · Parse unique serials

`validation` · trigger `called-by:Delivery Note mapping, Installation Note and get_avg_purchase_rate` · applies to Stock Ledger Entry · confidence high

Trim the whole text, treat commas as line separators, skip initially empty parts and trim each remaining part. Preserve order. Compare count with absolute quantity only when a nonzero quantity was supplied.

**Conditions**

- Duplicate detection follows individual trimming.

**Refused when**

- When a parsed serial number occurs again, refuse the list and identify the first duplicate.
- When a nonzero quantity was supplied and the count differs from its absolute value, refuse the list and report the required count and item.

**Edge cases**

- A whitespace-only internal part can become an empty serial after the initial emptiness check.

**Evidence** [utils.py L624–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L641) `get_valid_serial_nos`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-159"></a>

### E-STK-LEDGER-159 · Match warehouse company

`validation` · trigger `called-by:Stock Ledger Entry validation and stock-related documents` · applies to Stock Ledger Entry · confidence high

Read the cached warehouse company. A blank owner passes, as does an owner equal to the transaction company.

**Conditions**

- A nonblank owner differs from the supplied company.

**Refused when**

- If the nonblank owner differs, identify the warehouse and the supplied transaction company and reject the mismatch.

**Edge cases**

- A missing transaction company differs from any nonblank warehouse company and is refused.

**Evidence** [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

---

<a id="e-stk-ledger-160"></a>

### E-STK-LEDGER-160 · Require a leaf warehouse

`validation` · trigger `called-by:Stock Ledger Entry validation and stock controllers` · applies to Stock Ledger Entry · confidence high

Read the warehouse group flag with caching. A non-group passes. For a group include the item in the diagnostic only when available.

**Conditions**

- The warehouse is a group.

**Refused when**

- A group warehouse is refused with a request to use a leaf instead.

**Evidence** [utils.py L653–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L653-L666) `is_group_warehouse`

---

<a id="e-stk-ledger-161"></a>

### E-STK-LEDGER-161 · Reject disabled warehouses

`validation` · trigger `called-by:Stock Ledger Entry, Stock Reservation Entry and stock controllers` · applies to Stock Ledger Entry · confidence high

The cached disabled flag controls eligibility. A falsy flag permits use of the warehouse.

**Conditions**

- The warehouse is disabled.

**Refused when**

- When the disabled flag is set, refuse the warehouse and link its record.

**Evidence** [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`

---

<a id="e-stk-ledger-162"></a>

### E-STK-LEDGER-162 · Convert report units by row

`report` · trigger `report:Stock Ledger, report:Stock Projected Qty` · applies to Stock Ledger Entry · confidence high

With both unit and factors, inspect the first row to distinguish mapping and positional rows. After each convertible column insert a column labelled as the original label per the chosen unit (quantity columns too), with a scrubbed unit suffix on its field name, of type Currency for rates and Float otherwise. Use the factor by row index, inserting positional results immediately and deferring mapping assignments until iteration ends. A falsy factor yields null.

**Conditions**

- Missing unit or factors leaves the report untouched.

**Edge cases**

- Both reports append one factor for each result row and skip conversion when the factor list is empty, so the first row read exists when the helper proceeds.

**Formula**

Converted rate = float value × factor. Other converted value = float value / factor.

**Evidence** [utils.py L678–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L678-L724) `update_included_uom_in_report`; [stock_ledger.py L146–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L146-L151) `execute`; [stock_projected_qty.py L86–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L86-L89) `execute`

---

<a id="e-stk-ledger-163"></a>

### E-STK-LEDGER-163 · Convert report units by item

`report` · trigger `report:Stock Balance` · applies to Stock Ledger Entry · confidence high

When both unit and factors exist, visit columns backwards and copy each mapping marked as rate or quantity immediately after itself with an `_alt` suffix. Label rates per unit and quantities with the unit. Populate each row by item factor and set null when missing or zero. Convert source values to floats before multiplication or division. Neither branch explicitly rounds.

**Conditions**

- Other column types are unchanged.

**Edge cases**

- Stock Balance builds the factor map from UOM Conversion Detail rows of Items for the chosen unit. An Item without such a row gets blank converted values.

**Formula**

Converted rate = original × factor. Converted quantity = original / factor.

**Evidence** [utils.py L727–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L727-L758) `add_additional_uom_columns`; [stock_balance.py L772–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L772-L777) `StockBalanceReport.add_additional_uom_columns`; [stock_balance.py L865–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L865-L882) `StockBalanceReport.get_itemwise_conversion_factor`

---

<a id="e-stk-ledger-164"></a>

### E-STK-LEDGER-164 · Recover a cancellation rate

`calculation` · trigger `called-by:make_sl_entries on cancellation` · applies to Stock Ledger Entry · confidence high

Take the newest creation matching item, voucher type, number and detail without filtering warehouse or cancellation. Missing history or zero movement gives zero.

**Conditions**

- The division requires nonzero `actual_qty`.
- The ledger asks for this rate only on cancellation: as the outgoing rate when the negated quantity is negative and no outgoing rate was supplied, and as the incoming rate when it is positive and no incoming rate was supplied. The opposite rate is set to zero.

**Formula**

Rate = absolute value of (`stock_value_difference` / `actual_qty`) for nonzero movement, otherwise zero.

**Evidence** [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L290–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L290-L304) `make_sl_entries`

**Tests cited** `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-165"></a>

### E-STK-LEDGER-165 · Warn report users

`integration` · trigger `report:Stock Ledger, Stock Projected Qty, Stock Analytics, Available Serial No, Warehouse Wise Item Balance Age and Value` · applies to Stock Ledger Entry · confidence high

When any submitted request is Queued or In Progress show a nonblocking warning that reported valuations may be inaccurate. Otherwise show nothing.

**Conditions**

- A warning requires at least one submitted request in Queued or In Progress. No company or posting date restriction applies.

**Edge cases**

- This alert leaves the report available.

**Evidence** [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`

---

<a id="e-stk-ledger-166"></a>

### E-STK-LEDGER-166 · Prevent freezing pending dates

`validation` · trigger `called-by:Company.validate_pending_reposts, StockSettings.validate_pending_reposts, StockClosingEntry.has_pending_reposts` · applies to Stock Ledger Entry · confidence high

Check submitted Queued and In Progress requests dated on or before the supplied day, optionally restricted by company. Return the existence boolean when throwing is disabled or none exist.

**Conditions**

- The refusal requires pending work and `throw_error`, enabled by default.
- Company calls it, with its own name, when `accounts_frozen_till_date` changed and is now set. Stock Settings calls it without a company whenever `stock_frozen_upto` is set. Stock Closing Entry calls it with its `to_date`, company and throwing disabled.

**Refused when**

- Block freezing, advise retry after processing and provide an action to view matching requests.

**Evidence** [utils.py L786–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L814) `check_pending_reposting`; [company.py L726–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L726-L729) `Company.validate_pending_reposts`; [stock_settings.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L214-L216) `StockSettings.validate_pending_reposts`; [stock_closing_entry.py L294–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L294-L297) `StockClosingEntry.has_pending_reposts`

**Tests cited** `TestRepostItemValuation.test_stock_freeze_validation`, `TestStockClosingEntryDates.test_closing_balance_waits_for_pending_reposts`, `TestStockClosingEntryDates.test_queued_closing_waits_for_reposts_added_after_queueing`

---

<a id="e-stk-ledger-167"></a>

### E-STK-LEDGER-167 · Authorize and cache scans

`permission` · trigger `api:erpnext.stock.utils.scan_barcode, client barcode scanner` · applies to Stock Ledger Entry · confidence high

Require Item select before scanning. Default null context to an empty mapping. Cache by scan text for 120 seconds and refresh item information on both insertion and a truthy hit. Require document select for any resolved item before returning it, including cache hits.

**Conditions**

- A result without an item skips the row check.

**Steps**

1. Require Item selection permission before inspecting the cache.
2. Resolve a cache miss and refresh item context on successful hits or insertions.
3. Check selection rights for the resulting item before returning it.

**Refused when**

- Deny a caller without select permission on Item.
- Deny a caller without select permission on the resolved Item.
- A batch of a serialized item is refused on a cache miss ([E-STK-LEDGER-168](/kb/rules/e-stk-ledger-2/#e-stk-ledger-168)).

**Edge cases**

- The cache key holds only the scanned text, so entries are shared by all users and contexts; the permission check runs again for each caller.
- For 120 seconds a cached hit is returned without repeating the lookups, the serial item refusal for batches or the disabled warehouse test.
- A warehouse result has no item, so no permission is checked on the warehouse itself.

**Evidence** [utils.py L818–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L818-L845) `scan_barcode`; [utils.py L823–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L823-L827) `scan_barcode.authorised`; [utils.py L829–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L829-L831) `scan_barcode.set_cache`; [utils.py L833–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L833-L839) `scan_barcode.get_cache`; [utils.py L870–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L870-L891) `scan_barcode`

---

<a id="e-stk-ledger-168"></a>

### E-STK-LEDGER-168 · Resolve scan text

`integration` · trigger `api:erpnext.stock.utils.scan_barcode` · applies to Stock Ledger Entry · confidence high

On a cache miss ([E-STK-LEDGER-167](/kb/rules/e-stk-ledger-2/#e-stk-ledger-167)) look up the scanned text in this order and stop at the first match: an Item Barcode with that exact barcode, giving barcode, parent item and unit; a Serial No of that name, giving serial, item and batch; a Batch of that name, giving batch and item; an enabled Warehouse of that name, giving only the warehouse. A batch whose Item has serial numbers is refused. Each successful match is cached, and item matches are enriched as in [E-STK-LEDGER-169](/kb/rules/e-stk-ledger-2/#e-stk-ledger-169). With no match return an empty mapping.

**Conditions**

- Each lookup requires all preceding lookups to miss.

**Refused when**

- Reject a batch on a serialized item and request a serial scan instead.

**Edge cases**

- The barcode, serial and batch lookups apply no disabled filter.

**Evidence** [utils.py L847–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L847-L893) `scan_barcode`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-169"></a>

### E-STK-LEDGER-169 · Enrich scan results

`defaulting` · trigger `called-by:_update_item_info` · applies to Stock Ledger Entry · confidence high

Leave nonitem results alone. For a resolved item add cached batch and serial flags if available. With context, request warehouse selection with overwrite enabled and assign `default_warehouse` only for a truthy result.

**Conditions**

- Context and a selected warehouse are both required for defaulting.

**Evidence** [utils.py L896–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L896-L916) `_update_item_info`

---

<a id="e-stk-ledger-170"></a>

### E-STK-LEDGER-170 · Combine posting fields

`calculation` · trigger `called-by:Stock Ledger Entry validation, adjustment planning and many stock transactions, reports and reposting` · applies to Stock Ledger Entry · confidence high

Parse date and time strings independently. For duration-valued time add it to the minimum datetime and take just the clock part. Combine the resulting date and clock without supplying missing values.

**Conditions**

- Duration conversion discards the resulting day component.

**Formula**

Posting instant = supplied date combined with normalized time.

**Evidence** [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`; [stock_ledger_entry.py L109–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L109-L112) `StockLedgerEntry.set_posting_datetime`

---

<a id="e-stk-ledger-171"></a>

### E-STK-LEDGER-171 · Select default stock unit

`defaulting` · trigger `called-by:Opening Invoice Creation Tool invoice building, Italian purchase invoice import` · applies to Stock Ledger Entry · confidence high

Return the configured stock unit if present. Otherwise try Nos, its system-language translation and its user-language translation in that order, removing duplicates. Return the first existing unit or null and cache per request.

**Conditions**

- Only an absent configured unit activates lookup.

**Settings**

- Stock Settings `stock_uom` overrides translated defaults.

**Evidence** [utils.py L935–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L935-L954) `get_default_stock_uom`; [utils.py L934–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L934-L934) `<module>`

---

<a id="e-stk-ledger-173"></a>

### E-STK-LEDGER-173 · Replay average receipts

`calculation` · trigger `called-by:receive_stock; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Initialize pool quantity and rate at zero. A receipt taking nonpositive stock to zero or above replaces the rate. Otherwise use a weighted average for positive resulting stock. For a remaining shortage retain a truthy old rate or adopt the receipt rate. Always update quantity.

**Conditions**

- The weighted branch follows the crossing test.

**Formula**

New quantity = old quantity + received. Weighted rate = (old quantity × old rate + received × incoming rate) / new quantity.

**Evidence** [expected_valuation.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L145-L147) `MovingAveragePool.__init__`; [expected_valuation.py L150–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L150-L151) `MovingAveragePool.value`; [expected_valuation.py L153–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L153-L165) `MovingAveragePool.receive`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-174"></a>

### E-STK-LEDGER-174 · Replay average issues

`calculation` · trigger `called-by:issue_stock; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Subtract the issued quantity and return its value at the unchanged pool rate, ignoring preferred rate. Setting a balance replaces quantity and rate. Clearing zeroes only quantity and retains the rate for fallback.

**Conditions**

- An issue uses the current pool rate regardless of any preferred rate.

**Formula**

Issued value = issued quantity × pool rate.

**Evidence** [expected_valuation.py L167–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L167-L170) `MovingAveragePool.issue`; [expected_valuation.py L172–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L172-L174) `MovingAveragePool.set_balance`; [expected_valuation.py L176–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L176-L177) `MovingAveragePool.clear`; [expected_valuation.py L180–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L180-L181) `MovingAveragePool.last_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-175"></a>

### E-STK-LEDGER-175 · Represent replay layers

`data-model` · trigger `called-by:ItemWarehouseStock.__post_init__; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Start with no layers, zero last rate and oldest-first consumption unless newest-first was requested. Setting a balance replaces all layers with one and remembers a truthy rate. Clearing removes layers only. Sum quantities and add quantity-rate products sequentially from zero for value.

**Porting notes**

- Floating summation order can change currency rounding.

**Evidence** [expected_valuation.py L187–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L187-L190) `QueuePool.__init__`; [expected_valuation.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L193-L194) `QueuePool.qty`; [expected_valuation.py L197–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L197-L199) `QueuePool.value`; [expected_valuation.py L254–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L254-L256) `QueuePool.set_balance`; [expected_valuation.py L258–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L258-L259) `QueuePool.clear`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-176"></a>

### E-STK-LEDGER-176 · Replay layered receipts

`state` · trigger `called-by:ItemWarehouseStock.receive_into_pool; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Remember a truthy incoming rate. Net a receipt against a nonpositive tail, switching its rate only when the new balance is positive. Otherwise merge an exactly equal tail rate or append a new layer when different or empty.

**Conditions**

- The nonpositive tail rule precedes equality.

**Edge cases**

- A receipt that exactly fills a shortfall leaves a layer of zero quantity at the old rate.

**Evidence** [expected_valuation.py L201–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L201-L211) `QueuePool.receive`

---

<a id="e-stk-ledger-177"></a>

### E-STK-LEDGER-177 · Pick a replay layer

`integration` · trigger `called-by:QueuePool.issue; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Search in consumption order for exact equality when a preferred rate is non-null. If absent or unmatched choose the newest layer for last-in-first-out and oldest otherwise.

**Conditions**

- Zero is a searchable preferred rate.

**Evidence** [expected_valuation.py L242–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L242-L252) `QueuePool.get_layer_to_consume`

---

<a id="e-stk-ledger-178"></a>

### E-STK-LEDGER-178 · Replay layered withdrawals

`calculation` · trigger `called-by:ItemWarehouseStock.issue_from_pool; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

While demand is positive, seed an empty list with zero units at a non-null preferred rate or the remembered rate. Remember a truthy selected rate. Reduce a larger layer by demand or remove the whole layer and subtract its quantity from demand. If exhausted with demand remaining, append a negative layer at the truthy preferred rate or the last removed rate and stop.

**Conditions**

- No demand means no iteration.

**Edge cases**

- Consuming a layer of negative quantity increases the remaining demand by its shortfall.

**Formula**

Issued value = layer value before withdrawal − layer value after withdrawal.

**Evidence** [expected_valuation.py L213–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L213-L240) `QueuePool.issue`

---

<a id="e-stk-ledger-179"></a>

### E-STK-LEDGER-179 · Combine expected holdings

`calculation` · trigger `called-by:value_ledger_entry; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Preserve a supplied pool or create a queue for FIFO or LIFO and a moving average pool otherwise. Track batch quantities and values plus one receipt rate per held or prematurely issued serial. The pool pricing explanation distinguishes FIFO, LIFO and moving average.

**Conditions**

- Only LIFO selects newest first.

**Formula**

Quantity = pool + batch quantities + held serial count − short serial count. Value = pool value + batch values + held rates − short rates.

**Evidence** [expected_valuation.py L272–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L272-L285) `<module>`; [expected_valuation.py L287–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L287-L292) `ItemWarehouseStock.__post_init__`; [expected_valuation.py L295–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L295-L301) `ItemWarehouseStock.qty`; [expected_valuation.py L304–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L304-L310) `ItemWarehouseStock.value`; [expected_valuation.py L313–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L313-L314) `ItemWarehouseStock.pool_basis`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-180"></a>

### E-STK-LEDGER-180 · Estimate an unpriced issue

`calculation` · trigger `called-by:ItemWarehouseStock.issue_from_batch, issue_serial and issue_from_pool; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Use the warehouse-wide average only with strictly positive quantity and value. Otherwise use the first truthy last valuation or pool rate, then the current ledger movement rate. A zero movement has zero ledger rate. The same fallback also prices the zero-unit priming receipt that precedes an issue from a pool with no positive quantity and no remembered rate, unless a preferred rate is supplied ([E-STK-LEDGER-181](/kb/rules/e-stk-ledger-2/#e-stk-ledger-181)).

**Conditions**

- Both quantity and value must be positive for the average.

**Formula**

Average = value / quantity. Ledger rate = absolute value of (`stock_value_difference` / `actual_qty`) for nonzero movement.

**Evidence** [expected_valuation.py L316–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L316-L322) `ItemWarehouseStock.get_rate_to_fall_back_on`; [expected_valuation.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L575-L579) `get_ledger_rate`; [expected_valuation.py L327–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L327-L331) `ItemWarehouseStock.issue_from_pool`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-181"></a>

### E-STK-LEDGER-181 · Prime an empty replay pool

`state` · trigger `called-by:issue_stock; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Pass receipts straight into the pool. Before an issue, if quantity is not positive and the pool has no remembered rate, receive zero units at the preferred rate or fallback rate. Then issue the requested units with the preferred rate. The fallback rate is defined by [E-STK-LEDGER-180](/kb/rules/e-stk-ledger-2/#e-stk-ledger-180).

**Conditions**

- A positive balance or remembered rate skips priming.

**Evidence** [expected_valuation.py L324–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L324-L325) `ItemWarehouseStock.receive_into_pool`; [expected_valuation.py L327–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L327-L331) `ItemWarehouseStock.issue_from_pool`

---

<a id="e-stk-ledger-182"></a>

### E-STK-LEDGER-182 · Replay batch lots

`calculation` · trigger `called-by:receive_stock and issue_stock; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Create missing lots at zero. Receipts add units and their incoming value. Issues use the batch average when initial quantity is positive, otherwise the warehouse fallback. Subtract units and their value, delete the whole lot when absolute remaining quantity is below 1e-9 and return whether stock was initially positive.

**Conditions**

- Exactly the tolerance retains the lot.

**Formula**

Average = lot value / quantity or zero without quantity. Value movement = signed quantity × selected rate.

**Evidence** [expected_valuation.py L333–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L333-L336) `ItemWarehouseStock.receive_into_batch`; [expected_valuation.py L338–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L338-L351) `ItemWarehouseStock.issue_from_batch`; [expected_valuation.py L268–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L268-L269) `BatchLot.average_rate`; [expected_valuation.py L262–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L262-L265) `<module>`

---

<a id="e-stk-ledger-183"></a>

### E-STK-LEDGER-183 · Replay serial ownership

`state` · trigger `called-by:receive_stock and issue_stock; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

A receipt first cancels a prior short serial without recording a new holding. Otherwise store its receipt rate by serial. An issue removes an existing holding and reports success. If missing, store a short serial at fallback rate and report failure.

**Conditions**

- A short serial and a held serial are tracked separately.

**Evidence** [expected_valuation.py L353–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L353-L359) `ItemWarehouseStock.receive_serial`; [expected_valuation.py L361–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L361-L372) `ItemWarehouseStock.issue_serial`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-184"></a>

### E-STK-LEDGER-184 · Distinguish reset from write-off

`state` · trigger `called-by:value_adjustment_entry and value_ledger_entry; report:Stock Valuation Comparison` · applies to Stock Ledger Entry · confidence high

Full reset reconstructs the pool, clears batch and both serial maps and zeroes carried value. Residual write-off instead clears the pool and keeps only batches with absolute quantity at least 1e-9, leaving the serial maps untouched. Neither operation explicitly clears the last warehouse valuation rate or the current ledger fallback rate.

**Conditions**

- The residual path does not recreate the pool.

**Evidence** [expected_valuation.py L377–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L377-L384) `ItemWarehouseStock.clear`; [expected_valuation.py L386–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L386-L389) `ItemWarehouseStock.write_off_leftover_value`; [expected_valuation.py L272–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L272-L292) `ItemWarehouseStock`

---

<a id="e-stk-ledger-185"></a>

### E-STK-LEDGER-185 · Stream expected ledgers in bulk

`integration` · trigger `report:Stock Valuation Comparison (iterate_expected_valuations with the To Date filter); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

The replay reads one settings snapshot for the whole run and then reads the requested item and warehouse pairs in groups of `ITEM_WAREHOUSES_PER_READ` (100). For each group it loads the ledger entries up to and including `to_date` (all entries when no date is given) and the supporting data. Pairs are visited in the order requested, a pair without entries is skipped, and the company of its first entry is used for the whole pair. Each pair's entries are valued one at a time as the caller asks for them, so a caller may stop early. The single-pair function `get_expected_valuation` returns the full list of entry and expected-value pairs, or an empty list when the pair has no entries.

**Conditions**

- Only pairs that have at least one ledger entry produce a result.
- Replay always starts from a fresh holding object unless the caller supplies one, and applies entries in the order they were read.

**Steps**

1. Take one settings snapshot.
2. For each group of pairs, read the entries through the optional date and preload the supporting data.
3. For each pair with history, value the entries in order and yield each entry with its expected values.

**Edge cases**

- A replay limited by date still starts at the first entry of the pair; there is no opening balance.

**Evidence** [expected_valuation.py L392–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L392-L405) `get_expected_valuation`; [expected_valuation.py L408–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L408-L427) `iterate_expected_valuations`; [expected_valuation.py L464–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L464-L471) `replay_ledger`; [expected_valuation.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L93-L93) `<module>`; [expected_valuation.py L878–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L878-L879) `get_ledger_entries`

**Tests cited** `TestStockValuationComparison.test_queries_do_not_grow_with_item_warehouses`

---

<a id="e-stk-ledger-186"></a>

### E-STK-LEDGER-186 · Reconstruct holdings at an instant

`integration` · trigger `called-by:get_adjustment_plans in valuation_adjustment.py (drafting or posting an Adjustment Entry)` · applies to Stock Ledger Entry · confidence high

To find the stock a pair should hold at a given instant, the replay reads groups of 100 pairs through the calendar date of `posting_datetime` and preloads their supporting data. It then keeps only entries whose posting instant is at or before the cutoff and whose voucher number differs from `exclude_voucher_no`. A pair with no remaining entry is left out. The remaining entries are all replayed into fresh holdings, and the caller receives the item, warehouse, final holdings, the last retained ledger entry (what the ledger itself holds) and the valuation details, built with the first retained entry's company.

**Conditions**

- The exclusion compares the voucher number only, not the voucher type; with no excluded number nothing is removed.
- The cutoff comparison includes entries posted exactly at the cutoff instant.

**Steps**

1. Convert the cutoff to a datetime and read history through its date.
2. Drop entries after the instant and entries of the excluded voucher.
3. Replay the rest fully and hand back the final holdings.

**Evidence** [expected_valuation.py L430–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L430-L461) `iterate_expected_stock_at`; [expected_valuation.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L93-L93) `<module>`; [valuation_adjustment.py L104–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L104-L113) `get_adjustment_plans`

---

<a id="e-stk-ledger-187"></a>

### E-STK-LEDGER-187 · Dispatch one expected ledger entry

`state` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Each ledger entry is valued by the first branch that applies. An entry of a Stock Reconciliation whose purpose is Adjustment Entry goes to the adjustment replay; otherwise, when the item's valuation method is Standard Cost, it goes to the standard cost replay. All other entries first record the carried value, the unrounded holding value and the entry's ledger rate. Then: a balance-setting reconciliation replaces the pool balance; else an entry flagged `is_adjustment_entry` with zero `actual_qty` changes no holdings and is labelled a write-off; else a positive quantity is received; else a negative quantity is issued; else holdings are unchanged and the incoming-rate label is used.

**Conditions**

- The balance-setting test is applied before the zero-quantity write-off test.
- A zero-quantity write-off entry does not itself change the holdings; the carried value changes only through the closing rounding rules.

**Steps**

1. Test for an Adjustment Entry voucher.
2. Test for Standard Cost.
3. Snapshot the carried and raw values and the ledger rate.
4. Apply the reset, write-off, receipt, issue or no-change branch.
5. Apply the closing rounding rules and publish the result.

**Edge cases**

- A Stock Reconciliation entry with zero quantity that is not a balance reset leaves the holdings unchanged.

**Evidence** [expected_valuation.py L474–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L497) `value_ledger_entry`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`

**Tests cited** `TestStockValuationComparison.test_fifo_ledger_matches_expected`, `TestStockValuationComparison.test_moving_average_ledger_matches_expected`

---

<a id="e-stk-ledger-189"></a>

### E-STK-LEDGER-189 · Accept adjustment count-outs

`state` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

The entries of an Adjustment Entry are grouped by voucher, item and warehouse, and every entry except the last of its group is accepted as recorded: the carried value becomes the entry's `stock_value`, and its own balance quantity, value difference, value and rate are returned as floats with the counted-out label, without touching the pool or lots or the remembered rate. At the last entry the opening carried value is taken as that entry's `stock_value` minus its `stock_value_difference`, and all holdings are cleared before the rows are counted in. Clearing builds a new empty pool, empties batch lots, serial lots and serial shortfalls and zeroes the carried value, but keeps the remembered valuation rate.

**Conditions**

- The voucher is a Stock Reconciliation with purpose Adjustment Entry.

**Evidence** [expected_valuation.py L515–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L515-L530) `value_adjustment_entry`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`; [expected_valuation.py L377–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L377-L384) `ItemWarehouseStock.clear`

---

<a id="e-stk-ledger-190"></a>

### E-STK-LEDGER-190 · Replay adjustment counts

`calculation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

After clearing, each row of the Adjustment Entry for this item and warehouse is counted in, in row index order, at the row's `valuation_rate`. A row with serial numbers receives one unit per parsed serial number (the row quantity is not used): into the pool for Standard Cost or for items valued wholly in the pool, otherwise as serial lots. A row without serial numbers goes into its batch lot when it has a batch valued batch wise and the method is not Standard Cost, otherwise into the pool when its quantity is nonzero. After every row the carried value is rounded to currency precision, from the whole raw value for Standard Cost and incrementally otherwise. Finally the moving average rate is synchronized with the carried value and the result is published with the adjusted label and the opening carried value. No write-off test is applied to this entry.

**Conditions**

- Only the last entry of the voucher for the item and warehouse counts the rows in.
- The rate synchronization applies only when a moving average pool holds the entire nonzero quantity.

**Formula**

Standard Cost: carried = round(raw value). Otherwise: carried = round(carried + raw value change of the row).

**Evidence** [expected_valuation.py L529–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L529-L547) `value_adjustment_entry`; [expected_valuation.py L550–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L550-L565) `count_in_adjustment_row`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L568–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L568-L572) `carry_moving_average_rate_from_rounded_value`

---

<a id="e-stk-ledger-192"></a>

### E-STK-LEDGER-192 · Replay standard cost

`calculation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

For a Standard Cost item the rate is the standard rate effective on the entry's posting date. The new quantity is the reconciliation row's counted quantity (or, with no row, the entry's `qty_after_transaction`) when the entry is a balance reset without a serial and batch bundle; otherwise it is the previous pool quantity plus the signed `actual_qty`. The pool is set to that quantity and rate, the carried value is the whole value rounded to currency precision, and the result is labelled standard cost. Serial and batch identities are ignored, and no write-off or adjustment-flag test is applied.

**Conditions**

- The valuation method is Standard Cost and the voucher is not an Adjustment Entry.

**Edge cases**

- With no effective standard rate the value is zero.
- A reconciliation that posts bundle legs is replayed as movements.

**Formula**

carried = round(quantity x standard rate, currency precision); value difference = carried - previous carried.

**Evidence** [expected_valuation.py L618–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L618-L631) `value_at_standard_cost`; [expected_valuation.py L776–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L776-L778) `ValuationDetails.get_reconciled_balance`; [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`

**Tests cited** `TestStockValuationComparison.test_standard_cost_serial_no_reconciliation_without_serial_no_wise_valuation`

---

<a id="e-stk-ledger-193"></a>

### E-STK-LEDGER-193 · Publish expected quantity, value and rate

`calculation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

The result carries the total quantity held, the carried value, the carried value minus the carried value saved before the entry, the valuation rate and the basis label. When the entry is rated by the queue and the pool quantity is nonzero and exactly equals the total quantity, the rate is the unrounded pool value divided by the pool quantity. Otherwise, when the total quantity is nonzero, it is the carried value divided by the total quantity. At zero total quantity the previous rate is kept. The queue value is summed layer by layer in order to match the ledger's rounding.

**Conditions**

- Queue rating is requested only for pooled FIFO or LIFO entries and Adjustment Entry resets; the standard cost replay never requests it.

**Formula**

value difference = carried - carried before; rate = pool value / pool quantity (pure queue) or carried / total quantity.

**Evidence** [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`; [expected_valuation.py L196–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L196-L199) `QueuePool.value`; [expected_valuation.py L512–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L512-L512) `value_ledger_entry`; [expected_valuation.py L547–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L547-L547) `value_adjustment_entry`; [expected_valuation.py L631–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L631-L631) `value_at_standard_cost`

**Tests cited** `TestStockValuationComparison.test_small_fifo_lifo_balance_expects_the_queue_rate`

---

<a id="e-stk-ledger-194"></a>

### E-STK-LEDGER-194 · Set replay tolerances

`defaulting` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Once per run the replay reads the System Settings `float_precision`, taking 3 when it is missing or zero; the currency precision of the ledger's `stock_value` field; the fieldnames of all configured inventory dimensions; and the Stock Settings switch `do_not_use_batchwise_valuation` as an integer. The quantity tolerance is 1 / 10 to the power of the float precision and the value tolerance is 1 / 10 to the power of the currency precision.

**Conditions**

- The quantity precision defaults to 3 when no usable setting is returned.

**Settings**

- System Settings `float_precision` controls quantity tolerance and Stock Settings `do_not_use_batchwise_valuation` supplies the pooling choice.

**Formula**

Quantity and value tolerances each equal 1 / 10 raised to the corresponding precision.

**Evidence** [expected_valuation.py L657–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L665) `ValuationSettings.__init__`; [expected_valuation.py L1092–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1092-L1095) `get_inventory_dimension_fields`; [utils.py L957–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L957-L958) `get_stock_value_precision`

---

<a id="e-stk-ledger-195"></a>

### E-STK-LEDGER-195 · Preload replay context

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Flatten the pair histories and obtain bundle rows, direct and child batch names and valuation flags. Load counted balances, adjustment vouchers, rows and final entries, item and company methods and return rates. Fetch standard rates only for entries resolving to Standard Cost.

**Conditions**

- Missing batch identifiers do not enter the batch set.

**Evidence** [expected_valuation.py L673–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L673-L696) `LedgerData.__init__`; [expected_valuation.py L698–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L698-L703) `LedgerData.get_batches`

**Tests cited** `TestStockValuationComparison.test_queries_do_not_grow_with_item_warehouses`

---

<a id="e-stk-ledger-196"></a>

### E-STK-LEDGER-196 · Resolve expected valuation method

`defaulting` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

The replay loads each item's `valuation_method`, `has_serial_no`, `has_batch_no` and `use_serial_no_wise_valuation` for the items on the entries (nothing when there are none) and the `valuation_method` of every company. The method of an item in a company is the item's own, else the company's, else the Stock Settings `valuation_method`, else FIFO; an empty value moves on to the next choice.

**Conditions**

- Each fallback requires all preceding choices to be falsy.

**Settings**

- Item, Company and Stock Settings `valuation_method` are consulted in order.

**Edge cases**

- The general ledger-side helper used by the standard cost boundary does not fall back to Stock Settings or FIFO when a company is given and has no method, so the two can differ.

**Evidence** [expected_valuation.py L705–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L705-L711) `LedgerData.get_valuation_method`; [expected_valuation.py L981–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L981-L998) `get_item_settings`; [expected_valuation.py L1001–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1001-L1002) `get_company_valuation_methods`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-197"></a>

### E-STK-LEDGER-197 · Decide replay lot eligibility

`validation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

For serial-tracked items with individual serial pricing off, pool everything. Disable batch valuation also for Moving Average with the global batch disable option. Otherwise price a batch separately only if in the loaded enabled set. Carry settings precision, tolerances and dimensions into the pair.

**Conditions**

- A batch needs both eligibility and membership.

**Settings**

- Item `use_serial_no_wise_valuation` and the `do_not_use_batchwise_valuation` setting affect lot eligibility.

**Evidence** [expected_valuation.py L717–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L717-L735) `ValuationDetails.__init__`; [expected_valuation.py L737–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L737-L738) `ValuationDetails.is_valued_batch_wise`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-200"></a>

### E-STK-LEDGER-200 · Which entries are valued in the pool, whole or by queue

`validation` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

An entry counts as valued in the pool when the item is serialized with serial number wise valuation off, whatever the entry carries, or otherwise when it has no serial and batch bundle, no inline serial numbers and no direct batch that is valued batch wise. A pooled Moving Average entry has its balance recomputed as a whole, and a pooled FIFO or LIFO entry takes its rate from the queue. All other entries get neither treatment.

**Conditions**

- Other entries use neither flag.

**Evidence** [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`; [expected_valuation.py L725–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L725-L726) `ValuationDetails.__init__`

---

<a id="e-stk-ledger-201"></a>

### E-STK-LEDGER-201 · Expand replay lots

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

For all-pooled items emit one movement at absolute quantity and incoming rate, overriding the rate from available reconciliation detail for Stock Reconciliation. Otherwise use each available bundle child’s absolute quantity, rate, batch and serial. Without usable children emit one unit per inline serial at incoming rate or one absolute movement with the direct batch. For inline text split commas and newlines, trim entries and discard blanks. A list is accepted as supplied.

**Conditions**

- The first applicable representation wins.

**Evidence** [expected_valuation.py L801–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L801-L832) `ValuationDetails.get_lot_movements`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestStockValuationComparison.test_serial_nos_without_serial_no_wise_valuation_go_out_at_the_pool_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-202"></a>

### E-STK-LEDGER-202 · Locate purchase returns

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Only FIFO or LIFO outside all-pooled serial mode uses a return preference. For Purchase Receipt, Purchase Invoice and Subcontracting Receipt collect negative entries whose voucher is a return with an original reference. Resolve each linked detail’s original row through the type-specific return field. Absent mappings yield no preference. The original-row fields are `purchase_receipt_item`, `purchase_invoice_item` and `subcontracting_receipt_item` respectively. Without a row link try the voucher-level match of [E-STK-LEDGER-203](/kb/rules/e-stk-ledger-2/#e-stk-ledger-203).

**Conditions**

- Other types and methods receive no preferred rate.

**Evidence** [expected_valuation.py L834–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L834-L844) `ValuationDetails.get_purchase_return_rate`; [expected_valuation.py L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L89-L89) `<module>`; [expected_valuation.py L1005–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1005-L1044) `get_purchase_return_rates`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [expected_valuation.py L1046–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1046-L1069) `get_purchase_return_rates`

**Tests cited** `TestStockValuationComparison.test_fifo_purchase_return_goes_out_at_the_returned_receipt_rate`, `TestStockValuationComparison.test_lifo_purchase_return_goes_out_at_the_returned_receipt_rate`

---

<a id="e-stk-ledger-203"></a>

### E-STK-LEDGER-203 · Match original receipt cost

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Read noncancelled positive entries of the original voucher type and numbers in ascending posting then creation order. Keep the first floating incoming rate by original number, item and warehouse and separately by that key plus detail. If a returned detail is known use only its exact match. Otherwise use the broader match. Save non-null results by return ledger name.

**Conditions**

- A failed exact detail match has no broader fallback.

**Edge cases**

- The receipt match requires the same item and warehouse as the return entry, so a return issued from another warehouse gets no preferred rate.
- A matched incoming rate of zero is still used as the preferred rate.

**Evidence** [expected_valuation.py L1046–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1046-L1069) `get_purchase_return_rates`

**Tests cited** `TestStockValuationComparison.test_fifo_purchase_return_goes_out_at_the_returned_receipt_rate`

---

<a id="e-stk-ledger-204"></a>

### E-STK-LEDGER-204 · Select historical standard rate

`defaulting` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Collect submitted standard costs for the given items by item and company sorted by effective date then creation ascending. Use the last rate effective on or before posting and stop at the first future date. Missing history means zero.

**Conditions**

- Equal effective dates favor the later creation.

**Evidence** [expected_valuation.py L846–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L846-L854) `ValuationDetails.get_standard_rate`; [expected_valuation.py L1072–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1072-L1089) `get_standard_rates`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-205"></a>

### E-STK-LEDGER-205 · Read exact pair histories

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Select the ledger fields for identity, dates, voucher, quantities, rates, values, tracking and adjustment plus configured dimensions. Require noncancellation and an exact requested pair. Apply an inclusive posting date ceiling if supplied. Group in item, warehouse, posting timestamp and creation order.

**Conditions**

- Document status is unrestricted.

**Evidence** [expected_valuation.py L857–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L857-L885) `get_ledger_entries`; [expected_valuation.py L95–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L95-L118) `<module>`

---

<a id="e-stk-ledger-206"></a>

### E-STK-LEDGER-206 · Read batch valuation evidence

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Read bundle children in groups of 1000 parents, ordered by parent and row index with serial, batch, quantity and incoming rate. Also read batch names in groups of 1000, retaining only those with `use_batchwise_valuation` equal to 1.

**Conditions**

- Only flagged batch names enter the valuation set.

**Evidence** [expected_valuation.py L888–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L888-L900) `get_bundle_rows`; [expected_valuation.py L903–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L903-L915) `get_batch_wise_valued_batches`

---

<a id="e-stk-ledger-207"></a>

### E-STK-LEDGER-207 · Index adjustment boundaries

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Among referenced Stock Reconciliation documents find those with purpose Adjustment Entry. Read headers and their detail rows in groups of 1000, grouping rows by parent, item and warehouse in row order. Retain the last encountered ledger name per such combination as the reset endpoint.

**Conditions**

- A matching number with another voucher type does not qualify.

**Evidence** [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`

---

<a id="e-stk-ledger-208"></a>

### E-STK-LEDGER-208 · Index reconciliation details

`integration` · trigger `report:Stock Valuation Comparison; called-by:get_adjustment_plans (drafting or posting an Adjustment Entry); called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

For Stock Reconciliation entries with detail links read distinct referenced rows in groups of 1000. Index the quantity, valuation rate, current valuation rate and full-count switch by detail name.

**Conditions**

- Entries without a link supply no row.

**Evidence** [expected_valuation.py L962–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L962-L978) `get_reconciled_balances`

---

<a id="e-stk-ledger-209"></a>

### E-STK-LEDGER-209 · Plan only material discrepancies

`calculation` · trigger `called-by:get_adjustment_plans` · applies to Stock Reconciliation · confidence high

For each replayed pair store its last recorded quantity and value. If both absolute deviations from expected quantity and carried value are strictly below their tolerances record an already-correct reason. Otherwise build rows. Pairs without history are omitted. The quantity tolerance is 1 / 10 to the System Settings `float_precision` (3 when unset or zero) and the value tolerance is 1 / 10 to the stock value precision ([E-STK-LEDGER-425](/kb/rules/e-stk-ledger-4/#e-stk-ledger-425)). Use [E-STK-LEDGER-186](/kb/rules/e-stk-ledger-2/#e-stk-ledger-186) for the inclusive cutoff and voucher exclusion; see also [E-STK-LEDGER-194](/kb/rules/e-stk-ledger-2/#e-stk-ledger-194). Both recorded values are float-converted.

**Conditions**

- Equality to either tolerance requires planning.

**Edge cases**

- A pair marked already correct gets no rows, so an Adjustment Entry that names it is refused.

**Formula**

Plan quantity = sum of row quantities. Plan value = sum of row quantity × valuation rate.

**Evidence** [valuation_adjustment.py L104–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L104-L131) `get_adjustment_plans`; [valuation_adjustment.py L87–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L87-L88) `AdjustmentPlan.qty`; [valuation_adjustment.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L91-L92) `AdjustmentPlan.value`; [expected_valuation.py L657–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L661) `ValuationSettings.__init__`

---

<a id="e-stk-ledger-210"></a>

### E-STK-LEDGER-210 · Exclude impossible counts

`validation` · trigger `called-by:set_adjustment_rows` · applies to Stock Reconciliation · confidence high

Record an exclusion reason when the replay holds any serial number issued before its receipt, or any batch quantity strictly below the negative quantity tolerance. Build one standard layer at the date’s effective rate, existing queue layers in order or one average layer. Drop layers below tolerance in magnitude. A remaining negative layer gives a negative-stock exclusion reason. A batch exactly at negative tolerance neither blocks nor produces a positive batch row. A negative pool layer at that magnitude blocks.

**Conditions**

- Excluded plans produce no count rows.

**Edge cases**

- The Standard Cost layer takes the pool quantity at the standard rate effective on the adjustment date.

**Evidence** [valuation_adjustment.py L134–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L134-L145) `set_adjustment_rows`; [valuation_adjustment.py L170–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L170-L183) `get_pool_layers`; [valuation_adjustment.py L146–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L146-L167) `set_adjustment_rows`; [expected_valuation.py L363–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L363-L372) `ItemWarehouseStock.issue_serial`

---

<a id="e-stk-ledger-211"></a>

### E-STK-LEDGER-211 · Assemble expected count rows

`calculation` · trigger `called-by:set_adjustment_rows` · applies to Stock Reconciliation · confidence high

Group held serials by exact rate, emitting rates ascending and names sorted with count as quantity. Then visit sorted batches at or above quantity tolerance and append their average-priced quantities. Append pooled layer allocations. When no rows remain add a zero quantity and zero rate row to allow count-out alone.

**Conditions**

- Batches below tolerance contribute nothing.

**Formula**

Batch rate = lot value / lot quantity.

**Evidence** [valuation_adjustment.py L146–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L146-L167) `set_adjustment_rows`

---

<a id="e-stk-ledger-212"></a>

### E-STK-LEDGER-212 · Identify labels for pooled stock

`integration` · trigger `called-by:get_pooled_lots` · applies to Stock Reconciliation · confidence high

Untracked items and individually priced serials have no pooled labels. For serial items valued wholly in the pool or at Standard Cost take one unit per positive ledger serial. Otherwise take ledger batches meeting quantity tolerance only if standard-priced or not valued separately. Keep label insertion order, processing bundle movements by timestamp and creation before unordered legacy movements. A serial-tracked item never falls through to batch labels.

**Conditions**

- Use ledger holdings at the instant excluding the specified voucher.
- Serial numbers count as valued in the pool when the item has serial numbers and either `use_serial_no_wise_valuation` is off or the method is Standard Cost.

**Evidence** [valuation_adjustment.py L186–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L186-L206) `get_pooled_lots`; [valuation_adjustment.py L209–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L209-L215) `values_serial_nos_in_pool`; [valuation_adjustment.py L247–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L247-L287) `get_ledger_lots`; [serial_batch_bundle.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L40-L40) `<module>`; [valuation_adjustment.py L289–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L289-L304) `get_ledger_lots`; [expected_valuation.py L723–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L723-L727) `ValuationDetails.__init__`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-213"></a>

### E-STK-LEDGER-213 · Allocate pooled labels

`calculation` · trigger `called-by:spread_over_layers` · applies to Stock Reconciliation · confidence high

For each layer while at least tolerance remains, consume the first available label by the lesser remaining quantity, reducing both balances and discarding labels below tolerance. Emit a batch row per allocation or gather serial names into one row per layer priced at its rate with count as quantity. Emit any layer remainder at least tolerance without a label.

**Conditions**

- Allocation stops when labels run out or the layer drops below tolerance.

**Edge cases**

- For serial items a serial row carries the number of serial names collected as its quantity, not the sum of the allocated amounts, so a fractional layer can count a serial number in more than one layer.
- A label only partly used by one layer carries its remainder to the next layer.

**Formula**

Allocation = min(layer remainder, label remainder).

**Evidence** [valuation_adjustment.py L218–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L218-L244) `spread_over_layers`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-214"></a>

### E-STK-LEDGER-214 · Locate actual tracked holdings

`integration` · trigger `called-by:get_ledger_lots` · applies to Stock Reconciliation · confidence high

For the pair through the inclusive timestamp read submitted noncancelled bundle children excluding Pick List and POS Invoice parents, ordered by posting instant then creation. Also read active unbundled ledger rows with a nonempty batch or non-null serial text. When supplied exclude the same voucher number from both.

**Conditions**

- The legacy query does not require submission or specify ordering.

**Evidence** [valuation_adjustment.py L247–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L247-L287) `get_ledger_lots`; [serial_batch_bundle.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L40-L40) `<module>`

---

<a id="e-stk-ledger-215"></a>

### E-STK-LEDGER-215 · Sum actual tracked holdings

`calculation` · trigger `called-by:get_ledger_lots` · applies to Stock Reconciliation · confidence high

Process bundle rows first, adding signed child quantity to serial and batch balances as applicable and value difference to the batch. Then process legacy movements with parsed serials. Add one per serial for positive movement and subtract one otherwise, even on zero. Add signed movement and value difference for each legacy batch.

**Conditions**

- Only present labels receive totals.

**Formula**

Batch quantity and value are sums of signed child and legacy changes.

**Evidence** [valuation_adjustment.py L289–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L289-L304) `get_ledger_lots`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-216"></a>

### E-STK-LEDGER-216 · Draft a comparison adjustment

`defaulting` · trigger `called-by:Stock Valuation Comparison report method make_adjustment_entry (requires create permission on Stock Reconciliation)` · applies to Stock Reconciliation · confidence high

Plan the pairs at the combined posting instant. Create a Stock Reconciliation with Adjustment Entry purpose, comparison origin, fixed posting time and supplied company. Prefer supplied expense account then company stock adjustment account then a non-group company Stock Adjustment account. Default missing cost center from company. Append only plans without reasons, permitting zero valuation for falsy rates and enabling inline tracking for batch or newline-joined serials. Insert only if rows exist and return document and all plans.

**Conditions**

- An empty eligible set leaves an unsaved document.

**Steps**

1. Generate a plan at the combined date and time and prepare a comparison adjustment with company defaults.
2. Append eligible rows, including the tracking representation and any zero-rate allowance.
3. Insert only if rows were produced and return the document together with the plans.

**Settings**

- Company `stock_adjustment_account` and `cost_center` supply defaults.

**Edge cases**

- The report method reports each pair without a plan or with a reason as not adjusted and returns no document name when the draft has no rows.

**Evidence** [valuation_adjustment.py L307–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L307-L341) `make_adjustment_entry`; [valuation_adjustment.py L344–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L344-L347) `get_stock_adjustment_account`; [valuation_adjustment.py L350–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L350-L360) `make_item_row`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [stock_valuation_comparison.py L549–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L549-L564) `make_adjustment_entry`

---

<a id="e-stk-ledger-217"></a>

### E-STK-LEDGER-217 · Cache plans excluding self

`integration` · trigger `called-by:AdjustmentEntry.__init__` · applies to Stock Reconciliation · confidence high

Combine document date and time and group rows by item and warehouse preserving order. When the document plan flag is null, plan those pairs excluding the document number. Reuse the stored result on subsequent calls including an empty mapping.

**Conditions**

- Only null triggers computation.

**Edge cases**

- The plans are kept in the document flags and are not recomputed if rows or the posting time change within the same request.
- A pair all of whose rows were removed is not planned, checked or reset.

**Evidence** [valuation_adjustment.py L366–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L366-L368) `AdjustmentEntry.__init__`; [valuation_adjustment.py L370–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L370-L375) `AdjustmentEntry.get_rows_by_item_warehouse`; [valuation_adjustment.py L377–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L377-L385) `AdjustmentEntry.get_plans`

---

<a id="e-stk-ledger-218"></a>

### E-STK-LEDGER-218 · Restrict adjustment origin

`permission` · trigger `validate` · applies to Stock Reconciliation · confidence high

The adjustment purpose takes a separate validation path requiring the comparison origin flag. Default absent expense account and cost center from the company, validate time and account, verify plans and check reserved stock only on submission. For submission enforce [E-STK-LEDGER-446](/kb/rules/e-stk-ledger-4/#e-stk-ledger-446) after plan validation. Expense account checks follow [E-STK-LEDGER-230](/kb/rules/e-stk-ledger-2/#e-stk-ledger-230).

**Conditions**

- The document uses the adjustment purpose.
- The posting time is settled before the rows are checked, so turning off manual posting time moves the check to the current time.

**Refused when**

- Reject a missing origin flag as manual use and direct users to normal reconciliation or opening purposes.

**Edge cases**

- The origin flag `is_made_from_valuation_comparison` is not copied to duplicates, so a copied adjustment is refused.

**Evidence** [valuation_adjustment.py L436–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L436-L446) `AdjustmentEntry.validate_made_from_report`; [stock_reconciliation.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L83) `StockReconciliation.validate`; [stock_reconciliation.py L118–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L118-L135) `StockReconciliation.validate_adjustment_entry`; [stock_reconciliation.json L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L63-L71) `<module>`

---

<a id="e-stk-ledger-219"></a>

### E-STK-LEDGER-219 · Require an actionable plan

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Check each item and warehouse group against its plan at the adjustment instant. Only an existing plan without an exclusion reason permits row comparison.

**Conditions**

- A missing plan or recorded reason blocks the group.

**Refused when**

- When a plan is missing or ineligible, refuse the group, identify the item, warehouse and instant and report the exclusion reason or absence of prior movements.

**Evidence** [valuation_adjustment.py L387–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L387-L401) `AdjustmentEntry.validate`

---

<a id="e-stk-ledger-220"></a>

### E-STK-LEDGER-220 · Compare complete count contents

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence medium

Build keys from batch or null, sorted parsed serials and quantity rounded to 6 places. Sort supplied and planned rows by key then rate. Require equal lengths, identical keys and rates equal at the first supplied row’s valuation precision. Only matching groups have row amounts set. Convert supplied quantities and rates to floats before sorting. Split comma or newline serial text, trimming and dropping blanks. Use the rounding method of [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422) for precision comparisons.

**Conditions**

- Every row must match after sorting.

**Steps**

1. Build comparable keys using batch, sorted serial numbers and rounded quantity.
2. Sort both groups by key and then rate and compare length, keys and precision-adjusted rates.
3. Assign amounts only after the group matches.

**Refused when**

- When the row counts, keys or precision-adjusted rates differ, refuse the proposed count and instruct the user to regenerate it from Stock Valuation Comparison.

**Edge cases**

- The sort key starts with the batch number or null. A pair whose rows include both a batch row and a row without a batch compares null with text while sorting, which the source runtime rejects with an unhandled type error. Such a mix can be planned when pooled batches do not cover every layer quantity.

**Porting notes**

- Sorting mixed null and textual batch identifiers depends on runtime comparability.

**Open questions**

- The mixed batch and unbatched case was traced from the code and not run; no test reviewed covers it.

**Evidence** [valuation_adjustment.py L403–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L403-L430) `AdjustmentEntry.validate`; [valuation_adjustment.py L70–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L70-L71) `AdjustmentRow.key`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [valuation_adjustment.py L228–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L228-L244) `spread_over_layers`

---

<a id="e-stk-ledger-221"></a>

### E-STK-LEDGER-221 · Show the net correction

`calculation` · trigger `called-by:AdjustmentEntry.set_row_amounts` · applies to Stock Reconciliation · confidence high

Round each quantity times rate at amount precision. Only the first original row per pair carries ledger quantity, current amount at its field precision and current rate from unrounded ledger value divided by nonzero quantity at current-rate precision. Other current figures and the zero denominator rate are zero. Round differences individually then sum amount differences at document precision.

**Conditions**

- Only index zero shows the old balance.

**Formula**

Quantity difference = row quantity − current quantity at quantity precision. Amount difference = amount − current amount at `amount_difference` precision.

**Evidence** [valuation_adjustment.py L448–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L448-L462) `AdjustmentEntry.set_row_amounts`; [valuation_adjustment.py L432–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L432-L434) `AdjustmentEntry.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-222"></a>

### E-STK-LEDGER-222 · Sequence adjustment submission

`state` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

Reset each item and warehouse then verify the result before the next pair. Update batch quantities once for the voucher after all groups. The adjustment submission then makes accounting entries and requests future stock and accounting replay. Batch updating uses voucher-wide signed totals as described in [E-STK-LEDGER-447](/kb/rules/e-stk-ledger-4/#e-stk-ledger-447).

**Conditions**

- The reconciliation has adjustment purpose.

**Steps**

1. Reset a pair and verify its final position before starting the next pair.
2. Refresh batch quantities for the whole voucher.
3. Post accounting and request forward replay.

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`

---

<a id="e-stk-ledger-223"></a>

### E-STK-LEDGER-223 · Establish the reset opening

`state` · trigger `called-by:AdjustmentEntry.reset` · applies to Stock Reconciliation · confidence high

Read lots and the latest noncancelled ledger balance through the posting instant excluding this voucher, breaking timestamp ties by newest creation. If priming is needed post its total on the first row at zero rate with a separate primed detail suffix. Prefer serial balances to batch balances and otherwise an empty map. Add priming per original label and keep quantities at least 1e-9. Missing ledger history yields zero units. Use item tracking flags for the label choice and append the literal suffix `-primed` to the priming detail identifier.

**Conditions**

- Priming creates a separate movement only for a nonempty map.

**Edge cases**

- For an item with both serial and batch numbers the labelled holdings are the serial balances only, so primed batch quantities are not added to them although they are part of the priming total.

**Evidence** [valuation_adjustment.py L474–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L474-L501) `AdjustmentEntry.reset`; [valuation_adjustment.py L524–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L524-L531) `AdjustmentEntry.get_lots_on_hand`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-224"></a>

### E-STK-LEDGER-224 · Prime shortages and residual values

`calculation` · trigger `called-by:AdjustmentEntry.get_lots_to_prime` · applies to Stock Reconciliation · confidence high

Bring serial quantities at most −1e-9 to zero. Find batches flagged for individual valuation, clearing that set for Moving Average under global pooling using item method or company method. For a flagged batch below 1e-9 with nonzero value rounded to 2 places or quantity at most −1e-9, bring it to one. Bring other batches at most −1e-9 to zero.

**Conditions**

- A serial shortage must reach 1e-9 in magnitude.
- For separately valued batches below 1e-9 units, a value that remains nonzero at 2 decimal places or a shortage of at least 1e-9 triggers priming.
- Global batch pooling under Moving Average disables the separately valued batch treatment. Other batches require a shortage of at least 1e-9.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` disables individual priming for Moving Average.

**Edge cases**

- The Moving Average test reads the method from the Item and then the Company only. A method that comes only from Stock Settings does not switch off batch priming here, although the replay ([E-STK-LEDGER-209](/kb/rules/e-stk-ledger-2/#e-stk-ledger-209)) also falls back to Stock Settings.

**Formula**

Priming quantity = target − recorded quantity.

**Evidence** [valuation_adjustment.py L533–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L533-L566) `AdjustmentEntry.get_lots_to_prime`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`; [expected_valuation.py L704–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L704-L711) `LedgerData.get_valuation_method`

---

<a id="e-stk-ledger-225"></a>

### E-STK-LEDGER-225 · Count out then restore

`posting` · trigger `called-by:AdjustmentEntry.reset` · applies to Stock Reconciliation · confidence high

First offset unlabelled shortages at or below −1e-9 with a zero-rate receipt. Issue all positive on-hand lots together if present. Then issue unlabelled balances at least 1e-9. Finally post each nonzero row at its valuation rate, mapping each parsed serial to one or otherwise the batch to row quantity. Unlabelled rows use no lot map. Bundle write-back on count-in rows and posting with negative stock allowed are stated by [E-STK-LEDGER-226](/kb/rules/e-stk-ledger-2/#e-stk-ledger-226).

**Conditions**

- Prime the unlabelled balance only at or below −1e-9.
- Count out positive labelled holdings only when present and the remaining unlabelled quantity only at or above 1e-9.
- Restore a count row only for nonzero quantity. Serial labels take priority over a batch label.

**Steps**

1. Offset any material shortfall in stock without labels at zero cost.
2. Issue the positive tracked holdings together and then the remaining positive unlabelled balance.
3. Restore the nonzero counts at their row rates with their serial or batch allocations.

**Formula**

Unlabelled balance = ledger quantity + total priming − on-hand lot total.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Counted stock and shortage correction | Old stock removed | Signed units at reset and row rates | Reverse movements in reverse order. |

**Evidence** [valuation_adjustment.py L503–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L503-L522) `AdjustmentEntry.reset`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`; [valuation_adjustment.py L671–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L671-L706) `AdjustmentEntry.cancel`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-ledger-226"></a>

### E-STK-LEDGER-226 · Post each reset leg separately

`posting` · trigger `called-by:AdjustmentEntry.post_entry` · applies to Stock Reconciliation · confidence high

Mark each movement active and adjustment-related with voucher date, time, company, item stock unit and row identifier plus any suffix. Set incoming rate only for positive quantities. With lots create an unsubmitted inward or outward bundle for the signed quantity and floating rate using serial keys for serial items or batch mapping otherwise. Persist the bundle on count-in rows only without touching modification time. Post each leg individually allowing negative stock.

**Conditions**

- Set the incoming rate only for a receipt.
- Create a bundle only with a lot map and choose its direction by the sign of the movement.
- Write the bundle back to the detail only on count-in.

**Edge cases**

- For a serial item every key of the lot map is passed to the bundle as a serial number, including a batch key produced by priming.

**Open questions**

- What bundle creation does with a batch key passed as a serial number was not traced.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Inward at supplied rate | Outward at ledger valuation | Signed movement in stock units | Cancellation uses the saved bundle. |

**Evidence** [valuation_adjustment.py L568–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L568-L604) `AdjustmentEntry.post_entry`; [valuation_adjustment.py L606–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L606-L628) `AdjustmentEntry.make_bundle`; [valuation_adjustment.py L671–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L671-L706) `AdjustmentEntry.cancel`

---

<a id="e-stk-ledger-227"></a>

### E-STK-LEDGER-227 · Verify the rebuilt balance

`validation` · trigger `called-by:AdjustmentEntry.validate_result` · applies to Stock Reconciliation · confidence high

Read the newest noncancelled voucher entry for the pair by posting instant then creation, treating missing fields as floating zero. Compare with summed row quantities and amounts. Tolerate absolute quantity error through 1e-6 and value error through 0.01 times one more than row count.

**Conditions**

- Either strict excess fails.

**Refused when**

- Report the pair and both resulting and requested quantity and value when a tolerance is exceeded.

**Evidence** [valuation_adjustment.py L630–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L630-L669) `AdjustmentEntry.validate_result`

---

<a id="e-stk-ledger-228"></a>

### E-STK-LEDGER-228 · Reverse adjustments last leg first

`posting` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

After reserved stock validation, select active voucher movements in posting then creation order and reverse the list. Preserve quantities, rates, detail and tracking data, mark cancellation and adjustment and submit the list allowing negative stock only when nonempty. The stock ledger negates each actual quantity and looks up a missing rate ([E-STK-LEDGER-164](/kb/rules/e-stk-ledger-2/#e-stk-ledger-164)). The submission goes through the voucher method, which then reverses the batch quantities ([E-STK-LEDGER-447](/kb/rules/e-stk-ledger-4/#e-stk-ledger-447)) and runs the reserved batch check. Follow with accounting cancellation and future replay. Carry original posting date and time, stock unit and bundle link with the reconciliation company. The controller exempts GL Entry, Stock Ledger Entry, Repost Item Valuation, Serial and Batch Bundle and Item Standard Cost from linked-document cancellation handling. Apply [E-STK-LEDGER-446](/kb/rules/e-stk-ledger-4/#e-stk-ledger-446) before reversal.

**Conditions**

- Only the adjustment cancellation path uses this list.

**Steps**

1. Validate reservations and read active movements in chronological order.
2. Reverse the list and submit cancellation legs with the original references and tracking data when present.
3. Cancel accounting and request forward processing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Undo original issues | Undo original receipts | Original movement inputs passed to cancellation | Reverse posting order. |

**Evidence** [valuation_adjustment.py L671–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L671-L706) `AdjustmentEntry.cancel`; [stock_reconciliation.py L235–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L235-L249) `StockReconciliation.on_cancel`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L290–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L290-L292) `make_sl_entries`

---

<a id="e-stk-ledger-229"></a>

### E-STK-LEDGER-229 · Replace the adjustment total after replay

`calculation` · trigger `called-by:StockReconciliation.recalculate_difference_amount_from_ledger after the ledger is reposted` · applies to Stock Reconciliation · confidence high

Sum value changes on active ledger rows matching the document type and number. Store the result at document difference precision without updating modification time, bypassing ordinary row refresh. An empty aggregate converts to zero.

**Conditions**

- The reconciliation purpose identifies an adjustment.

**Edge cases**

- The per-row current quantity, amount and difference figures are not refreshed for an adjustment.

**Formula**

`difference_amount` = rounded sum of `stock_value_difference`.

**Evidence** [valuation_adjustment.py L708–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L708-L724) `AdjustmentEntry.set_difference_amount_from_ledger`; [stock_reconciliation.py L1448–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1450) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_reconciliation.py L1448–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1450) `StockReconciliation.recalculate_difference_amount_from_ledger`

---

<a id="e-stk-ledger-230"></a>

### E-STK-LEDGER-230 · Require valid difference accounting

`validation` · trigger `validate (account checks), on_submit (cost center)` · applies to Stock Reconciliation · confidence high

For perpetual inventory require an expense account outside the Stock account type. For opening purpose or no prior active company stock entries also disallow a Profit and Loss difference account. Reconciliation accounting generation separately requires cost center. The one-row existence check has no posting-date or document-status filter. Any noncancelled company movement counts.

**Conditions**

- Expense account validation applies under perpetual inventory.
- The additional Profit and Loss restriction applies to opening purpose or when there is no prior active company stock movement.
- Accounting generation separately requires a cost center.

**Refused when**

- Reject a missing expense account and request it.
- Reject a Stock-type difference account.
- For opening conditions refuse Profit and Loss and request an asset or liability account.
- Without cost center halt accounting and request it.

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_reconciliation.py L1338–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1338-L1359) `StockReconciliation.validate_expense_account`; [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`; [stock_reconciliation.py L123–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L123-L132) `StockReconciliation.validate_adjustment_entry`

---

<a id="e-stk-ledger-231"></a>

### E-STK-LEDGER-231 · Offset inventory value changes

`posting` · trigger `called-by:AdjustmentEntry.post` · applies to Stock Reconciliation · confidence medium

On submission under perpetual inventory the general ledger is built from the active ledger entries of the voucher, grouped by voucher detail number, so the priming entries under their suffixed number are included. Every group uses the document `expense_account` and `cost_center`, never row values, and is not an opening entry. For each ledger entry whose warehouse resolves to an inventory account, debit that account by the signed `stock_value_difference` rounded at the debit precision and debit the expense account by the negative of it. The inventory leg carries the inventory account currency. Project comes from the ledger entry, else the document. Remarks are the document remarks or a stock entry default. The legs then pass through the ledger map processing with that precision.

**Conditions**

- The document is submitted and has stock items under perpetual inventory.
- The precision is that of GL Entry `debit_in_account_currency`.

**Refused when**

- Require a cost center when generating reconciliation entries.
- Reject a warehouse that has a company but no inventory account, asking for the warehouse account or the company default.

**Edge cases**

- Outside reposting, cancellation first cancels any exchange gain or loss journal and then reverses only when a GL Entry exists for the voucher.

**Open questions**

- How does the downstream accounting builder convert differing account currencies and merge legs?

**Formula**

Inventory debit = rounded stock_value_difference. Expense debit = minus the same amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | warehouse inventory account (credit when the value change is negative) | document expense account (debit when the value change is negative) | stock_value_difference of each entry, company currency | cancellation reverses the voucher GL entries |

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1017–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1017-L1083) `StockController.get_gl_entries`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `StockController.get_gl_entries`; [stock_controller.py L1241–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1241-L1256) `StockController.get_voucher_details`; [stock_controller.py L1297–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1297-L1322) `StockController.get_stock_ledger_details`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`

---

<a id="e-stk-ledger-232"></a>

### E-STK-LEDGER-232 · Classify report adjustments

`integration` · trigger `called-by:is_adjustment_voucher` · applies to Stock Reconciliation · confidence high

A named Stock Reconciliation qualifies by cached Adjustment Entry purpose. For reporting preload all nondraft adjustment names including cancelled documents and optionally lot changes when requested. A report row requires the adjustment flag, reconciliation type and membership in that name set.

**Conditions**

- Draft adjustments never enter the report set.

**Edge cases**

- A cancelled adjustment stays in the report name set, so rows synced before the cancellation are still netted.

**Evidence** [valuation_adjustment.py L727–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L727-L732) `is_adjustment_voucher`; [valuation_adjustment.py L747–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L747-L756) `AdjustmentNetting.__init__`; [valuation_adjustment.py L758–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L758-L763) `AdjustmentNetting.is_adjustment`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`

---

<a id="e-stk-ledger-233"></a>

### E-STK-LEDGER-233 · Collapse contiguous resets

`report` · trigger `report:Stock Balance, Stock Balance snapshot, and Stock Ageing through net_by_lot` · applies to Stock Reconciliation · confidence high

Read in posting order. Group adjacent recognized adjustment rows by voucher number and selected fields, defaulting to item and warehouse. Copy the first, sum present movement and value change fields and replace present closing quantity, stock value and rate from each later row. Flush at key change and end and emit unrelated rows unchanged.

**Conditions**

- Separated groups with the same key remain separate.

**Formula**

Net movement and change are signed sums.

**Evidence** [valuation_adjustment.py L765–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L765-L799) `AdjustmentNetting.net`; [stock_balance.py L242–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L242-L248) `StockBalanceReport.prepare_item_warehouse_map_for_current_period`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-stk-ledger-234"></a>

### E-STK-LEDGER-234 · Prepare lot-aware reporting

`report` · trigger `report:Stock Ageing` · applies to Stock Reconciliation · confidence high

For groups of 1000 voucher names read children of submitted noncancelled reconciliation bundles and total signed quantities and value differences by voucher, item, warehouse and serial or otherwise batch. Net entries by configured item field and warehouse first. Split recognized groups only when matching lot changes exist. The parent alone carries the status filters. Group by the parent item and warehouse, converting child quantities and changes to floats. The configurable item key defaults to `item_code`.

**Conditions**

- With no changes emit the net row intact.

**Edge cases**

- Lot changes are read only from submitted, noncancelled bundles, so a cancelled adjustment is netted but not split. Stock Ageing passes `name` as the item field.

**Evidence** [valuation_adjustment.py L801–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L801-L815) `AdjustmentNetting.net_by_lot`; [valuation_adjustment.py L818–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L818-L854) `get_adjustment_lot_changes`; [stock_ageing.py L350–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L350-L369) `FIFOSlots._process_stock_ledger_entries`

---

<a id="e-stk-ledger-235"></a>

### E-STK-LEDGER-235 · Preserve age of unchanged lots

`report` · trigger `called-by:split_by_lot` · applies to Stock Reconciliation · confidence high

Emit combined leaving then arriving serial rows with sorted newline-delimited names, followed by individual batches in sorted order. Only changes at least 1e-9 in magnitude qualify. Clear bundle references and set tracking labels on each output. Emit a label-free remainder only if the absolute remaining quantity reaches the same threshold, with remaining value.

**Conditions**

- A value-only residual is omitted.

**Edge cases**

- Every emitted row is a copy of the net row, so each carries the same closing quantity, value and rate. Value changes of lots whose quantity did not change reach the output only when an unlabelled remainder row is emitted.

**Formula**

Remainder = net quantity and value less emitted lot totals.

**Evidence** [valuation_adjustment.py L857–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L857-L891) `split_by_lot`; [valuation_adjustment.py L860–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L860-L868) `split_by_lot.lot_entry`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`

---

<a id="e-stk-ledger-236"></a>

### E-STK-LEDGER-236 · Prevent changes before a reset

`validation` · trigger `validate of every Stock Ledger Entry, including cancellation entries` · applies to Stock Ledger Entry · confidence high

Skip if no submitted adjustment exists. Otherwise find the newest later noncancelled ledger entry of another submitted adjustment dated on or after this posting date for the same item. Require the same warehouse or a matching serial or batch in its bundle children. This applies to postings and cancellations. On cancellation include equal posting instants with later creation than the earliest cancelled movement for the voucher and pair. The single-result query sorts only by posting instant descending. A matching lot can belong to another warehouse.

**Conditions**

- Any matching later reset blocks the operation.

**Refused when**

- Refuse a conflicting post or cancellation with the attempted pair, conflicting voucher and time. Advise posting at or after that instant or cancelling the adjustment first.

**Edge cases**

- The entries of an adjustment are themselves checked, so a later adjustment of the same stock blocks submitting or cancelling an earlier one.

**Evidence** [valuation_adjustment.py L894–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L894-L950) `validate_no_later_adjustment_entry`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [valuation_adjustment.py L953–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L953-L973) `get_later_than`; [valuation_adjustment.py L976–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L976-L994) `get_serial_and_batch_nos`; [stock_ledger_entry.py L105–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L105-L105) `StockLedgerEntry.validate`

---

<a id="e-stk-ledger-237"></a>

### E-STK-LEDGER-237 · Compare reset timing and labels

`integration` · trigger `called-by:get_later_than` · applies to Stock Ledger Entry · confidence high

Combine sorted distinct serial and batch names from bundle children and inline fields. Normal postings consider only strictly later timestamps. Cancellation also includes equal timestamps created after the earliest cancelled ledger row matching voucher type, number, item and warehouse.

**Conditions**

- Creation ordering is used only on cancellation.

**Evidence** [valuation_adjustment.py L953–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L953-L973) `get_later_than`; [valuation_adjustment.py L976–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L976-L994) `get_serial_and_batch_nos`

---

<a id="e-stk-ledger-238"></a>

### E-STK-LEDGER-238 · Find most recent reset by pair

`integration` · trigger `called-by:get_data (report:Stock Valuation Comparison), which passes the report item-warehouse pairs and its To Date filter` · applies to Stock Reconciliation, Stock Ledger Entry · confidence high

The helper `get_adjusted_until` returns, for each item and warehouse, the latest ledger row written by an adjustment-purpose Stock Reconciliation. With no requested pairs it returns an empty map without querying. Otherwise it reads Stock Ledger Entry rows with `voucher_type` Stock Reconciliation and `is_cancelled` 0, joined by `voucher_no` to reconciliations whose `purpose` is `ADJUSTMENT_ENTRY` (Adjustment Entry), for the distinct items of the pairs. It walks the rows by `posting_datetime` ascending and overwrites the entry for each item and warehouse, so the last row survives. Each value holds the item, warehouse, voucher number and `posting_datetime`.

**Conditions**

- At least one item-warehouse pair is requested.
- When `to_date` is given, only ledger rows with `posting_date` on or before it are read, the bound being inclusive; when it is empty no date bound applies.

**Steps**

1. Return an empty map if no pairs are given.
2. Query the qualifying ledger rows for the requested items in ascending `posting_datetime`.
3. Keep the last row seen for each item and warehouse.

**Edge cases**

- The query restricts items only, so the map can also hold warehouses that were not requested; a caller must look up by its own pair.
- The query has no company condition and no document-status condition on the reconciliation header; only cancelled ledger rows are excluded.
- Rows of one item and warehouse with the same `posting_datetime` have no tie-break, so which voucher is reported is left to the database.
- A pair with no qualifying row is absent from the map.

**Evidence** [valuation_adjustment.py L997–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L997-L1025) `get_adjusted_until`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [stock_valuation_comparison.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L62-L63) `get_data`

---

<a id="e-stk-ledger-239"></a>

### E-STK-LEDGER-239 · Order the replay queue

`integration` · trigger `called-by:update_entries_after (holds the entries still to be revalued)` · applies to Stock Ledger Entry · confidence high

Load optional entries into a priority queue. Sort first by parsed posting timestamp, then parsed creation and finally an increasing insertion counter. Removal returns the earliest entry. Peeks expose the first or a requested number of smallest entries without removal.

**Evidence** [stock_ledger.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L101-L104) `RepostQueue.__init__`; [stock_ledger.py L106–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L106-L109) `RepostQueue.extend`; [stock_ledger.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L111-L112) `RepostQueue.popleft`; [stock_ledger.py L114–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L114-L115) `RepostQueue.first`; [stock_ledger.py L117–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L117-L118) `RepostQueue.peek`; [stock_ledger.py L120–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L120-L121) `RepostQueue.__len__`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_tie_breaking`

---

<a id="e-stk-ledger-240"></a>

### E-STK-LEDGER-240 · Protect closed stock periods

`validation` · trigger `called-by:make_sl_entries (every stock voucher submission and cancellation)` · applies to Stock Ledger Entry · confidence high

Resolve the company from the first row or its cached warehouse. With a protected closing check every dated row against its end. Undated rows and companies without a closing pass this guard. The protected closing is the latest submitted Completed unscoped closing through the company’s maximum submitted period end as specified by [E-STK-LEDGER-066](/kb/rules/e-stk-ledger-1/#e-stk-ledger-066).

**Conditions**

- A submitted Period Closing Voucher exists for the company and a matching completed closing is found; otherwise nothing is checked.
- Any row's posting date on or before the closing end date refuses the whole batch; cancellation rows are checked too.
- Only the first row's company (or its warehouse's company) is used.

**Refused when**

- Block the transaction, show the linked closing and cutoff and advise cancelling the period voucher first.

**Porting notes**

- The completed closing lookup is cached for the duration of the request.

**Evidence** [stock_ledger.py L128–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L128-L151) `validate_stock_frozen_by_closing_entry`; [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `<module>`; [stock_closing_entry.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L83-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

**Tests cited** `TestStockClosingEntryDates.test_backdated_entry_before_open_closing_is_reposted`

---

<a id="e-stk-ledger-241"></a>

### E-STK-LEDGER-241 · Coordinate backdated changes

`state` · trigger `called-by:make_sl_entries (every stock voucher submission and cancellation)` · applies to Stock Ledger Entry · confidence high

The company is taken from the first row, or from its warehouse. When no row has a posting date nothing happens. Otherwise the earliest posting date is used. If any submitted Stock Closing Entry of the company in status Queued, In Progress or Completed ends on or after that date, the Company record is locked for update. In every case, submitted Completed closings of the company ending on or after that date are then set to Outdated, skipping rows locked by others.

**Conditions**

- The search for closings applies no warehouse or item scope filter.
- Only the lock depends on a closing being found by the first query.

**Evidence** [stock_ledger.py L154–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L154-L172) `mark_stock_closing_outdated`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_closing_entry.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L66-L75) `has_closing_entry_to_coordinate`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`

**Tests cited** `TestStockClosingEntryDates.test_backdated_entry_outdates_open_closing_for_reports`, `TestStockClosingEntryDates.test_posting_into_an_open_closing_takes_the_company_lock`, `TestStockClosingEntryDates.test_posting_into_a_completed_closing_takes_the_company_lock`

---

<a id="e-stk-ledger-242"></a>

### E-STK-LEDGER-242 · Find the standard cost boundary

`defaulting` · trigger `called-by:validate_standard_cost_posting_date` · applies to Stock Ledger Entry · confidence high

Only Standard Cost with a submitted company and item cost has a boundary. Choose the greatest effective date and use its datetime unless a linked revaluation exists. Then use the reconciliation’s combined posting date and time and retain its creation instant. There is no creation tie-break among equal effective dates and no requirement that the effective date be in the past.

**Conditions**

- Missing cost or another method returns no boundary.

**Edge cases**

- The method is looked up on the item and then the company only when a company is given, so a Standard Cost default set only in Stock Settings produces no boundary.

**Evidence** [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-ledger-243"></a>

### E-STK-LEDGER-243 · Block movements before standard revaluation

`validation` · trigger `called-by:make_sl_entries (every stock voucher submission and cancellation, before cancelled rows are marked)` · applies to Stock Ledger Entry · confidence high

For each row with an item, company and posting date, the latest standard cost boundary of the item in the company is looked up once per batch. Rows without a boundary, and rows of the revaluation voucher itself (voucher number equal to `revaluation_entry`), are allowed. A row whose combined posting date and time is before the boundary is refused. At exactly the boundary instant a new posting is allowed; a cancellation is refused only when the boundary has a creation time and an active ledger entry with the same voucher type, voucher number and detail number was created before it.

**Conditions**

- The item uses Standard Cost and has a submitted Item Standard Cost in the company.

**Refused when**

- Identify item, posting date, latest standard cost and effective date and require posting after revaluation.

**Evidence** [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`

**Tests cited** `TestItemStandardCost.test_entries_before_revaluation_time_and_their_cancellation_blocked`, `TestItemStandardCost.test_cancelling_movement_at_revaluation_time_is_blocked`

---

<a id="e-stk-ledger-244"></a>

### E-STK-LEDGER-244 · Prepare a voucher batch

`state` · trigger `called-by:make_sl_entries, reached from StockController.make_sl_entries (stock vouchers), StockEntry.update_stock_ledger, Adjustment Entry posting and a data patch` · applies to Stock Ledger Entry · confidence high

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

**Porting notes**

- The rate recovery runs after earlier reversal rows of the same batch have been inserted and filters neither cancelled rows nor warehouse, so two legs sharing a detail number can read each other's figures. The input row dictionaries are modified in place.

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

### E-STK-LEDGER-246 · Post one ledger row and refresh its bin

`posting` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

A row is skipped when its quantity is zero or missing and its voucher type is not Stock Reconciliation. Every other row is submitted as a Stock Ledger Entry with its future inventory dimension walk deferred, and the entry's posting instant is rebuilt from date and time; a reconciliation also passes on `previous_qty_after_transaction`. Only for a stock item is the bin then found or created, its `reserved_stock` read, the voucher's entry revalued and later quantities shifted, and the bin updated. The bin update takes the actual quantity from the ledger again when later entries exist or the row is a cancellation, recomputes projected quantity, and for Standard Cost items sets stock value to actual quantity times the standard rate. For a non-stock item the ledger record still exists, but a notice says the item is ignored.

**Conditions**

- The movement is nonzero or the voucher type is Stock Reconciliation.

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

**Evidence** [stock_ledger.py L306–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L306-L335) `make_sl_entries`; [stock_ledger.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L36-L36) `<module>`; [bin.py L266–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L266-L315) `update_qty`

**Tests cited** `TestStockLedgerEntry.test_same_time_entries_keep_bin_value_without_repost`

---
