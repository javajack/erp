---
title: "E-STK-LEDGER: rules 121 to 240"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-121"></a>

### E-STK-LEDGER-121 · Index request lookups

`data-model` · trigger `on_doctype_update` · applies to Repost Item Valuation · confidence high

Add indexes ordered by warehouse then item, and by voucher number then type then processing status.

**Evidence** [repost_item_valuation.py L652–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L652-L654) `on_doctype_update`

---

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

**Porting notes**

- Neither the flag nor the increased ceiling is explicitly restored here.

**Evidence** [repost_item_valuation.py L657–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L657-L672) `repost`; [repost_item_valuation.py L510–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L510-L512) `RepostItemValuation.get_saved_repost_started_at`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`

**Tests cited** `TestRepostItemValuation.test_resumed_repost_keeps_its_first_start_time`, `TestStockClosingEntryDates.test_restarted_repost_outdates_closing_made_while_it_failed`

**Audit** round 1: faithful, then none-needed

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

**Evidence** [repost_item_valuation.py L695–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L695-L748) `repost`; [repost_item_valuation.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L48-L48) `<module>`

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

**Open questions**

- Which account roles and amounts does the external voucher posting routine regenerate?

**Evidence** [repost_item_valuation.py L788–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L788-L824) `repost_gl_entries`; [__init__.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L90) `is_perpetual_inventory_enabled`

**Tests cited** `TestRepostItemValuation.test_gl_repost_progress`, `TestRepostItemValuation.test_resumed_gl_repost_keeps_its_voucher_list`, `TestRepostItemValuation.test_gl_repost_leaves_a_cancelled_voucher_alone`, `TestRepostItemValuation.test_gl_complete_gl_reposting`, `TestRepostItemValuation.test_duplicate_ple_on_repost`

---

<a id="e-stk-ledger-127"></a>

### E-STK-LEDGER-127 · Bound accounting dependencies

`integration` · trigger `called-by:get_reposted_vouchers` · applies to Repost Item Valuation · confidence high

For Transaction collect source document items and warehouses plus voucher repost pairs, otherwise use the request list. Union item and warehouse sets independently. Query future company vouchers from request date and time, supplying a maximum coverage timestamp only for perpetual inventory when the pair list is nonempty and every pair has a boundary. Append affected transactions without local deduplication. The stock controller takes distinct populated item codes and warehouses from item and packed rows, adding source and target warehouses for Stock Entry. Neither table gives two empty lists. Select distinct active voucher identities with both time bounds inclusive when present, sorted by posting instant and creation under update lock.

**Conditions**

- An incomplete boundary set leaves the upper bound unset.

**Evidence** [repost_item_valuation.py L827–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L827-L828) `get_reposted_vouchers`; [repost_item_valuation.py L831–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L831-L859) `_get_directly_dependent_vouchers`; [repost_item_valuation.py L862–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L862-L870) `get_reposted_till`; [utils.py L1919–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1919-L1951) `get_future_stock_vouchers`; [stock_controller.py L1269–1290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1269-L1290) `StockController.get_items_and_warehouses`

**Tests cited** `TestStockLedgerEntry.test_dependent_gl_entry_reposting`

---

<a id="e-stk-ledger-128"></a>

### E-STK-LEDGER-128 · Notify role members

`automation` · trigger `called-by:notify_error_to_stock_managers` · applies to Repost Item Valuation · confidence high

Email all users of the configured role or Stock Manager when blank. Link the request and ask recipients to resolve the problem and restart. The supplied traceback is not included in the mail body. Resolve distinct enabled users by matching role assignment parent to user name, excluding Administrator. Notification requires failure outside tests, a nonrecoverable error and an enabled default outgoing email account.

**Settings**

- Stock Reposting Settings `notify_reposting_error_to_role` selects recipients.

**Refused when**

- A job timeout aborts further work after recording the retry state.
- In tests any exception propagates.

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

**Evidence** [repost_item_valuation.py L987–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L987-L999) `repost_entries`; [hooks.py L557–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L559) `<module>`; [repost_item_valuation.py L1026–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1026-L1045) `get_repost_item_valuation_entries`

---

<a id="e-stk-ledger-133"></a>

### E-STK-LEDGER-133 · Check prerequisites immediately before replay

`state` · trigger `called-by:_execute_reposting_entry` · applies to Repost Item Valuation · confidence high

Reload by name. For accounting-only work with a reference wait unless its status is Completed or Skipped. Run only Queued or In Progress requests and deduplicate similar requests only after a Completed result.

**Conditions**

- An accounting-only request with a reference requires that reference to be Completed or Skipped.
- The reloaded request must be Queued or In Progress. Only completion activates deduplication.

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

**Audit** round 1: incomplete, then corrected

---

<a id="e-stk-ledger-137"></a>

### E-STK-LEDGER-137 · Queue accounting children

`automation` · trigger `called-by:make_reposting_for_accounting_ledgers` · applies to Repost Item Valuation · confidence high

Build a map of submitted Queued accounting-only children for this parent by voucher type and number. For each transaction missing from that initial map, submit an accounting-only request with company, voucher and parent reference ignoring permissions. Collect failures and log them together on the parent after continuing through the list. The builder supplies neither posting date nor time explicitly and relies on document defaults. Its existing-child query has no basis restriction.

**Conditions**

- Only an existing queued child in the initial map suppresses creation.

**Steps**

1. Index pending accounting children of this request by voucher identity.
2. For each input absent from that initial index, try to submit a linked accounting request.
3. Continue after errors and log the collected failures on the parent.

**Edge cases**

- The loop does not extend that map as it submits.

**Evidence** [repost_item_valuation.py L1099–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1099-L1120) `make_reposting_for_accounting_ledgers`; [repost_item_valuation.py L1123–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L1123-L1143) `get_existing_reposting_only_gl_entries`

**Tests cited** `TestRepostItemValuation.test_accounting_ledger_repost_that_cannot_be_queued_is_logged`

---

<a id="e-stk-ledger-138"></a>

### E-STK-LEDGER-138 · Sum live bin values

`calculation` · trigger `called-by:get_stock_value_from_bin` · applies to Bin · confidence high

Join bins to items and omit disabled items, treating null as enabled. Optionally match one item and include warehouse nodes whose left boundary lies within the requested node’s inclusive tree range. Return the raw database aggregate result.

**Conditions**

- Filters apply only when supplied.

**Formula**

Value = sum of matching `stock_value`.

**Evidence** [utils.py L34–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L34-L60) `get_stock_value_from_bin`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-139"></a>

### E-STK-LEDGER-139 · Sum historical movement values

`calculation` · trigger `called-by:get_stock_value_on` · applies to Stock Ledger Entry · confidence high

Default the date to today and sum noncancelled value changes through it inclusive with optional item and company equality. Normalize a supplied warehouse string to a list, deduplicate names and add children for each original group. No warehouse input leaves all eligible. Group expansion includes the group itself and all descendants in left-bound order without permission filtering.

**Conditions**

- Only active rows through the date contribute.

**Formula**

Value = sum of `stock_value_difference` or zero when null.

**Evidence** [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-140"></a>

### E-STK-LEDGER-140 · Enforce company restrictions

`permission` · trigger `called-by:check_company` · applies to Stock Ledger Entry · confidence high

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

`validation` · trigger `called-by:_get_stock_balance` · applies to Stock Ledger Entry · confidence high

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

`integration` · trigger `called-by:_get_stock_balance` · applies to Stock Ledger Entry · confidence high

Return the preceding quantity or zero by default. When valuation is requested include rate with both values zero on a miss. Only when serials are also requested fetch availability at the combined instant with `ignore_warehouse` and `ignore_reserved_stock` enabled. Append newline-separated serials or an empty string for no serials, but null when the ledger entry itself is absent. The serial query still uses active movements for the pair through the instant, ordered by posting then creation. Count each bundled or parsed inline serial positively on receipts and negatively otherwise. Keep positive counts, ignoring stock reservations but excluding outstanding unconsolidated point-of-sale serials net of returns. Lock matching item serial masters by creation then name up to 10000000, without filtering their current warehouse. Dimension filters are not forwarded to this query.

**Conditions**

- Serial output requires both `with_valuation_rate` and `with_serial_no`.

**Evidence** [utils.py L182–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L182-L208) `_get_stock_balance`; [serial_and_batch_bundle.py L3140–3165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3165) `get_available_serial_nos`; [serial_and_batch_bundle.py L3199–3238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3199-L3238) `get_available_serial_nos`; [serial_and_batch_bundle.py L3298–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3298-L3347) `get_serial_nos_based_on_filters`; [serial_and_batch_bundle.py L3389–3390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3389-L3390) `get_serial_nos_based_on_posting_date`; [serial_and_batch_bundle.py L3393–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3393-L3413) `get_in_stock_serial_nos`; [serial_and_batch_bundle.py L3507–3521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3507-L3521) `get_reserved_serial_nos_for_pos`; [serial_and_batch_bundle.py L4293–4363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4293-L4363) `get_stock_ledgers_for_serial_nos`

**Tests cited** `TestStockLedgerEntry.test_negative_qty_with_precision`

---

<a id="e-stk-ledger-144"></a>

### E-STK-LEDGER-144 · Query current quantity

`calculation` · trigger `api:erpnext.stock.utils.get_latest_stock_qty` · applies to Bin · confidence high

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

`calculation` · trigger `called-by:get_latest_stock_qty_for_items` · applies to Bin · confidence high

An empty warehouse mapping returns an empty result before permission checks. Otherwise require Item read and group requested bin quantities by item separately per requested warehouse. Match a leaf exactly or use inclusive nested bounds for groups. Key results by item and requested warehouse, omitting missing groups.

**Conditions**

- The input mapping is nonempty.

**Refused when**

- Deny a nonempty request lacking Item read.

**Formula**

Total per key = sum of `actual_qty`.

**Evidence** [utils.py L248–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L248-L267) `get_latest_stock_qty_for_items`; [utils.py L270–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L270-L277) `get_bin_warehouse_condition`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-146"></a>

### E-STK-LEDGER-146 · Build bin lookup maps

`integration` · trigger `called-by:get_latest_stock_balance` · applies to Bin · confidence high

The full value lookup stores the first floating stock value per warehouse then item. The quantity lookup collects distinct items and warehouses from complete input pairs and returns actual, projected and reserved stock for their cross-product keyed by item then warehouse. No complete pairs gives an empty map.

**Conditions**

- Only complete input pairs seed the quantity lookup.

**Evidence** [utils.py L280–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L280-L289) `get_latest_stock_balance`; [utils.py L292–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L292-L309) `get_bin_qty_map`

---

<a id="e-stk-ledger-147"></a>

### E-STK-LEDGER-147 · Resolve a bin safely

`state` · trigger `called-by:get_bin` · applies to Bin · confidence high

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

`state` · trigger `called-by:lock_bins` · applies to Bin · confidence high

For nonempty pairs read existing names by sorted tuple membership, then lock matching rows for update in name order. Skip an empty match. Only MariaDB gets a statement-local lock wait override.

**Conditions**

- The second query requires existing bin names.

**Settings**

- Site `bin_lock_wait_timeout` is converted to an integer and defaults to 600 if falsy.

**Evidence** [utils.py L331–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L348) `lock_bins`; [utils.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L351-L356) `get_bin_lock_wait_clause`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-149"></a>

### E-STK-LEDGER-149 · Authorize rate lookup

`permission` · trigger `api:erpnext.stock.utils.get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Parse the incoming arguments. Require Item select on the named document when the mapping supplies an item and otherwise require type-level select. Read item and warehouse only from mappings. Both missing-rate errors and fallback pricing default on.

**Conditions**

- A named item triggers a document-specific check.

**Refused when**

- Deny callers lacking the applicable select permission.

**Evidence** [utils.py L376–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L376-L388) `get_incoming_rate`; [utils.py L375–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L375-L388) `<module>`

---

<a id="e-stk-ledger-150"></a>

### E-STK-LEDGER-150 · Constrain rate context

`permission` · trigger `api:erpnext.stock.utils.get_incoming_rate` · applies to Stock Ledger Entry · confidence high

For a warehouse, collect only current user Warehouse permissions with a document and without an application scope. Enforce a nonempty result. Check both a mapping’s supplied company and a supplied warehouse’s cached company before forwarding error and fallback flags to the rate calculator. Missing companies and empty allowed sets pass. Reject either company outside a nonempty set of current-user Company permissions applying globally or to Item. Both rate options default on.

**Conditions**

- Only unscoped Warehouse grants with a document restrict the warehouse check. Company grants can be unscoped or scoped to Item. Empty applicable sets impose no restriction.

**Refused when**

- Deny a warehouse outside the nonempty unscoped set.
- Raise a permission denial identifying that company.
- Deny callers lacking the applicable select permission.

**Evidence** [utils.py L390–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L390-L412) `get_incoming_rate`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`; [company_restriction.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L70) `get_allowed_companies`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [utils.py L375–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L375-L388) `<module>`

---

<a id="e-stk-ledger-151"></a>

### E-STK-LEDGER-151 · Prioritize standard rates

`defaulting` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Decode string inputs and derive a missing posting timestamp when a date exists. Read tracking flags and method. Standard Cost selects the company item standard rate for the posting date before any tracked valuation. A serialized item with serial-wise pricing disabled skips both serial and batch branches. Use the latest submitted company cost effective through the posting date or today, breaking ties by newest creation. A missing cost reaches general valuation under [E-STK-LEDGER-154](/kb/rules/e-stk-ledger-2/#e-stk-ledger-154). Zero is retained.

**Conditions**

- Standard Cost bypasses batch pricing regardless of other switches.

**Settings**

- Item `use_serial_no_wise_valuation` controls tracked pricing for serialized items.

**Evidence** [utils.py L415–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L452) `_get_incoming_rate`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [utils.py L511–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L540) `_get_incoming_rate`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`

---

<a id="e-stk-ledger-152"></a>

### E-STK-LEDGER-152 · Decide batch pooling

`validation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

Use the named batch alone unless a bundle replaces the list with its child batches. A nonempty list with any matching Batch marked for batchwise valuation overrides global pooling. Standard Cost always skips batch valuation.

**Conditions**

- The global skip requires no qualifying batch.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` suppresses batch pricing unless a Batch has `use_batchwise_valuation` enabled.

**Evidence** [utils.py L444–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L444-L447) `_get_incoming_rate`; [utils.py L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L543-L554) `has_batchwise_valued_batch`

**Tests cited** `TestStockLedgerEntry.test_batchwise_item_valuation_fifo`, `TestStockLedgerEntry.test_batchwise_item_valuation_moving_average`

---

<a id="e-stk-ledger-153"></a>

### E-STK-LEDGER-153 · Dispatch tracked incoming rates

`integration` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

When tracked valuation is permitted, copy requested quantity to movement quantity. Prefer serialized bundle pricing, then batch-tracked bundle pricing if batch valuation is allowed. Without a bundle prefer nonblank legacy serial text parsed into serials, then a supplied batch mapped to the arguments when batch valuation is allowed. Return the selected provider’s incoming rate immediately.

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

`calculation` · trigger `called-by:_get_incoming_rate` · applies to Stock Ledger Entry · confidence high

For ordinary pricing outside Standard Cost after the tracking paths, clear the serial filter on a copy. Take one latest active entry through the posting instant by descending instant then creation, excluding a supplied ledger reference but allowing other equal-time siblings. For FIFO or LIFO decode the stored queue, treating absent or falsy queue data as empty. With lots, average the queue for nonnegative quantities or just the withdrawn units for negative quantities under [E-STK-LEDGER-157](/kb/rules/e-stk-ledger-2/#e-stk-ledger-157). Moving Average uses the recorded rate. Only a null result, including missing Standard Cost, reaches general valuation passing the pair, voucher type and number or name, zero choice, company currency, company, fallback and error flags, timestamp and creation, without batch or bundle. Return a float.

**Conditions**

- No tracked branch returned. Zero is retained without fallback.

**Formula**

Ordinary rate = queue rate or preceding moving average rate with a null-only fallback.

**Evidence** [utils.py L511–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L540) `_get_incoming_rate`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2895) `get_stock_ledger_entries`; [stock_ledger.py L2897–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2940) `get_stock_ledger_entries`; [utils.py L600–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L600-L602) `get_fifo_rate`; [utils.py L605–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L605-L607) `get_lifo_rate`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [valuation.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L120) `FIFOValuation.remove_stock`; [valuation.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L230) `LIFOValuation.remove_stock`; [utils.py L441–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L441-L452) `_get_incoming_rate`

**Tests cited** `TestStockLedgerEntry.test_rate_with_no_earlier_stock_ignores_later_entries`, `TestStockLedgerEntry.test_undated_rate_lookup_reads_the_latest_entry`

---

<a id="e-stk-ledger-155"></a>

### E-STK-LEDGER-155 · Average serial purchase prices

`calculation` · trigger `called-by:get_avg_purchase_rate` · applies to Stock Ledger Entry · confidence high

Validate the serial input and take the database average of purchase rates for matching serial names. Convert the aggregate to a float. Use [E-STK-LEDGER-158](/kb/rules/e-stk-ledger-2/#e-stk-ledger-158) without a count check. A null mean converts to zero.

**Conditions**

- Only matching names enter the aggregate.

**Refused when**

- When a parsed serial number occurs again, refuse the list and identify the first duplicate.

**Formula**

Mean = sum of non-null purchase rates / count of non-null purchase rates.

**Evidence** [utils.py L557–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L557-L568) `get_avg_purchase_rate`; [utils.py L624–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L636) `get_valid_serial_nos`

---

<a id="e-stk-ledger-156"></a>

### E-STK-LEDGER-156 · Resolve valuation policy

`defaulting` · trigger `called-by:get_valuation_method` · applies to Stock Ledger Entry · confidence high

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

`calculation` · trigger `called-by:get_fifo_rate` · applies to Stock Ledger Entry · confidence high

Use LIFO only for that method and FIFO otherwise. For nonnegative quantities average all lots. For negative quantities withdraw the absolute demand and average only the removed lots. A zero total quantity yields zero. Convert quantity to float before choosing the branch. The withdrawal uses default zero outgoing rate without a generator or purchase-return preference. Apply the independent near-zero tests of [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054) before division.

**Conditions**

- The sign selects the averaging population.

**Porting notes**

- The withdrawal operates on the supplied queue.

**Formula**

Rate = total value / total quantity when nonzero.

**Evidence** [utils.py L600–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L600-L602) `get_fifo_rate`; [utils.py L605–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L605-L607) `get_lifo_rate`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [valuation.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L120) `FIFOValuation.remove_stock`; [valuation.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L230) `LIFOValuation.remove_stock`

---

<a id="e-stk-ledger-158"></a>

### E-STK-LEDGER-158 · Parse unique serials

`validation` · trigger `called-by:get_valid_serial_nos` · applies to Stock Ledger Entry · confidence high

Trim the whole text, treat commas as line separators, skip initially empty parts and trim each remaining part. Preserve order. Compare count with absolute quantity only when a nonzero quantity was supplied.

**Conditions**

- Duplicate detection follows individual trimming.

**Refused when**

- When a parsed serial number occurs again, refuse the list and identify the first duplicate.
- When a nonzero quantity was supplied and the count differs from its absolute value, refuse the list and report the required count and item.

**Edge cases**

- A whitespace-only internal part can become an empty serial after the initial emptiness check.

**Evidence** [utils.py L624–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L641) `get_valid_serial_nos`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-159"></a>

### E-STK-LEDGER-159 · Match warehouse company

`validation` · trigger `called-by:validate_warehouse_company` · applies to Stock Ledger Entry · confidence high

Read the cached warehouse company. A blank owner passes, as does an owner equal to the transaction company.

**Conditions**

- A nonblank owner differs from the supplied company.

**Refused when**

- If the nonblank owner differs, identify the warehouse and the supplied transaction company and reject the mismatch.

**Evidence** [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

---

<a id="e-stk-ledger-160"></a>

### E-STK-LEDGER-160 · Require a leaf warehouse

`validation` · trigger `called-by:is_group_warehouse` · applies to Stock Ledger Entry · confidence high

Read the warehouse group flag with caching. A non-group passes. For a group include the item in the diagnostic only when available.

**Conditions**

- The warehouse is a group.

**Refused when**

- A group warehouse is refused with a request to use a leaf instead.

**Evidence** [utils.py L653–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L653-L666) `is_group_warehouse`

---

<a id="e-stk-ledger-161"></a>

### E-STK-LEDGER-161 · Reject disabled warehouses

`validation` · trigger `called-by:validate_disabled_warehouse` · applies to Stock Ledger Entry · confidence high

The cached disabled flag controls eligibility. A falsy flag permits use of the warehouse.

**Conditions**

- The warehouse is disabled.

**Refused when**

- When the disabled flag is set, refuse the warehouse and link its record.

**Evidence** [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`

---

<a id="e-stk-ledger-162"></a>

### E-STK-LEDGER-162 · Convert report units by row

`report` · trigger `called-by:update_included_uom_in_report` · applies to Stock Ledger Entry · confidence high

With both unit and factors, inspect the first row to distinguish mapping and positional rows. After each convertible column insert a per-unit column with a scrubbed unit suffix, Currency for rates and Float otherwise. Use the factor by row index, inserting positional results immediately and deferring mapping assignments until iteration ends. A falsy factor yields null.

**Conditions**

- Missing unit or factors leaves the report untouched.

**Edge cases**

- A nonempty result is assumed.

**Formula**

Converted rate = float value × factor. Other converted value = float value / factor.

**Evidence** [utils.py L678–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L678-L724) `update_included_uom_in_report`

---

<a id="e-stk-ledger-163"></a>

### E-STK-LEDGER-163 · Convert report units by item

`report` · trigger `called-by:add_additional_uom_columns` · applies to Stock Ledger Entry · confidence high

When both unit and factors exist, visit columns backwards and copy each mapping marked as rate or quantity immediately after itself with an `_alt` suffix. Label rates per unit and quantities with the unit. Populate each row by item factor and set null when missing or zero. Convert source values to floats before multiplication or division. Neither branch explicitly rounds.

**Conditions**

- Other column types are unchanged.

**Formula**

Converted rate = original × factor. Converted quantity = original / factor.

**Evidence** [utils.py L727–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L727-L758) `add_additional_uom_columns`

---

<a id="e-stk-ledger-164"></a>

### E-STK-LEDGER-164 · Recover a cancellation rate

`calculation` · trigger `called-by:get_incoming_outgoing_rate_for_cancel` · applies to Stock Ledger Entry · confidence high

Take the newest creation matching item, voucher type, number and detail without filtering warehouse or cancellation. Missing history or zero movement gives zero.

**Conditions**

- The division requires nonzero `actual_qty`.

**Formula**

Rate = absolute value of (`stock_value_difference` / `actual_qty`) for nonzero movement, otherwise zero.

**Evidence** [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`

**Tests cited** `TestBin.test_cancelling_transfer_restores_bin_stock_value`, `TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-165"></a>

### E-STK-LEDGER-165 · Warn report users

`integration` · trigger `called-by:is_reposting_item_valuation_in_progress` · applies to Stock Ledger Entry · confidence high

When any submitted request is Queued or In Progress show a nonblocking warning that reported valuations may be inaccurate. Otherwise show nothing.

**Conditions**

- A warning requires at least one submitted request in Queued or In Progress. No company or posting date restriction applies.

**Edge cases**

- This alert leaves the report available.

**Evidence** [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`

---

<a id="e-stk-ledger-166"></a>

### E-STK-LEDGER-166 · Prevent freezing pending dates

`validation` · trigger `called-by:check_pending_reposting` · applies to Stock Ledger Entry · confidence high

Check submitted Queued and In Progress requests dated on or before the supplied day, optionally restricted by company. Return the existence boolean when throwing is disabled or none exist.

**Conditions**

- The refusal requires pending work and `throw_error`, enabled by default.

**Refused when**

- Block freezing, advise retry after processing and provide an action to view matching requests.

**Evidence** [utils.py L786–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L786-L814) `check_pending_reposting`

**Tests cited** `TestRepostItemValuation.test_stock_freeze_validation`, `TestStockClosingEntryDates.test_closing_balance_waits_for_pending_reposts`, `TestStockClosingEntryDates.test_queued_closing_waits_for_reposts_added_after_queueing`

---

<a id="e-stk-ledger-167"></a>

### E-STK-LEDGER-167 · Authorize and cache scans

`permission` · trigger `api:erpnext.stock.utils.scan_barcode` · applies to Stock Ledger Entry · confidence high

Require Item select before scanning. Default null context to an empty mapping. Cache by scan text for 120 seconds and refresh item information on both insertion and a truthy hit. Require document select for any resolved item before returning it, including cache hits.

**Conditions**

- A result without an item skips the row check.

**Steps**

1. Require Item selection permission before inspecting the cache.
2. Resolve a cache miss and refresh item context on successful hits or insertions.
3. Check selection rights for the resulting item before returning it.

**Refused when**

- Deny missing Item select at type level or for the resolved document.

**Evidence** [utils.py L818–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L818-L845) `scan_barcode`; [utils.py L823–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L823-L827) `scan_barcode.authorised`; [utils.py L829–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L829-L831) `scan_barcode.set_cache`; [utils.py L833–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L833-L839) `scan_barcode.get_cache`

---

<a id="e-stk-ledger-168"></a>

### E-STK-LEDGER-168 · Resolve scan text

`integration` · trigger `api:erpnext.stock.utils.scan_barcode` · applies to Stock Ledger Entry · confidence high

Require Item select before looking up the scan-text cache. On a miss try exact barcode with parent item and unit, serial name with item and batch, batch name with item, then enabled warehouse by name. Refuse batch scans of serialized items. Cache successful lookups for 120 seconds before enrichment. On both fresh and cached item hits, add available tracking flags and a contextual warehouse under [E-STK-LEDGER-405](/kb/rules/e-stk-ledger-4/#e-stk-ledger-405) when available, then require select on that Item. Return an empty mapping on a miss.

**Conditions**

- Each lookup requires all preceding lookups to miss.
- Only a cache miss reaches the database lookups. Only item results require document select. A default warehouse requires context and a truthy selection.

**Refused when**

- Deny missing Item select at type level or for the resolved document.
- Reject a batch on a serialized item and request a serial scan instead.

**Evidence** [utils.py L847–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L847-L893) `scan_barcode`; [utils.py L818–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L818-L845) `scan_barcode`; [utils.py L823–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L823-L827) `scan_barcode.authorised`; [utils.py L829–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L829-L831) `scan_barcode.set_cache`; [utils.py L833–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L833-L839) `scan_barcode.get_cache`; [utils.py L896–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L896-L916) `_update_item_info`; [get_item_details.py L835–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L835-L862) `get_item_warehouse_`; [get_item_details.py L865–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L865-L878) `get_accessible_warehouse`

**Audit** round 1: incomplete, then corrected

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

`calculation` · trigger `called-by:get_combine_datetime` · applies to Stock Ledger Entry · confidence high

Parse date and time strings independently. For duration-valued time add it to the minimum datetime and take just the clock part. Combine the resulting date and clock without supplying missing values.

**Conditions**

- Duration conversion discards the resulting day component.

**Formula**

Posting instant = supplied date combined with normalized time.

**Evidence** [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

---

<a id="e-stk-ledger-171"></a>

### E-STK-LEDGER-171 · Select default stock unit

`defaulting` · trigger `called-by:get_default_stock_uom` · applies to Stock Ledger Entry · confidence high

Return the configured stock unit if present. Otherwise try Nos, its system-language translation and its user-language translation in that order, removing duplicates. Return the first existing unit or null and cache per request.

**Conditions**

- Only an absent configured unit activates lookup.

**Settings**

- Stock Settings `stock_uom` overrides translated defaults.

**Evidence** [utils.py L935–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L935-L954) `get_default_stock_uom`; [utils.py L934–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L934-L934) `<module>`

---

<a id="e-stk-ledger-172"></a>

### E-STK-LEDGER-172 · Use ledger field precision

`defaulting` · trigger `called-by:get_stock_value_precision` · applies to Stock Ledger Entry · confidence high

Resolve stock value precision from the `stock_value` field metadata of Stock Ledger Entry through the framework field precision resolver. This call provides neither a document nor a currency. Apply [E-STK-LEDGER-425](/kb/rules/e-stk-ledger-4/#e-stk-ledger-425) for precedence.

**Evidence** [utils.py L957–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L957-L958) `get_stock_value_precision`

---

<a id="e-stk-ledger-173"></a>

### E-STK-LEDGER-173 · Replay average receipts

`calculation` · trigger `called-by:MovingAveragePool.__init__` · applies to Stock Ledger Entry · confidence high

Initialize pool quantity and rate at zero. A receipt taking nonpositive stock to zero or above replaces the rate. Otherwise use a weighted average for positive resulting stock. For a remaining shortage retain a truthy old rate or adopt the receipt rate. Always update quantity.

**Conditions**

- The weighted branch follows the crossing test.

**Formula**

New quantity = old quantity + received. Weighted rate = (old quantity × old rate + received × incoming rate) / new quantity.

**Evidence** [expected_valuation.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L145-L147) `MovingAveragePool.__init__`; [expected_valuation.py L150–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L150-L151) `MovingAveragePool.value`; [expected_valuation.py L153–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L153-L165) `MovingAveragePool.receive`

---

<a id="e-stk-ledger-174"></a>

### E-STK-LEDGER-174 · Replay average issues

`calculation` · trigger `called-by:MovingAveragePool.issue` · applies to Stock Ledger Entry · confidence high

Subtract the issued quantity and return its value at the unchanged pool rate, ignoring preferred rate. Setting a balance replaces quantity and rate. Clearing zeroes only quantity and retains the rate for fallback.

**Conditions**

- An issue uses the current pool rate regardless of any preferred rate.

**Formula**

Issued value = issued quantity × pool rate.

**Evidence** [expected_valuation.py L167–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L167-L170) `MovingAveragePool.issue`; [expected_valuation.py L172–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L172-L174) `MovingAveragePool.set_balance`; [expected_valuation.py L176–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L176-L177) `MovingAveragePool.clear`; [expected_valuation.py L180–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L180-L181) `MovingAveragePool.last_rate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-175"></a>

### E-STK-LEDGER-175 · Represent replay layers

`data-model` · trigger `called-by:QueuePool.__init__` · applies to Stock Ledger Entry · confidence high

Start with no layers, zero last rate and oldest-first consumption unless newest-first was requested. Setting a balance replaces all layers with one and remembers a truthy rate. Clearing removes layers only. Sum quantities and add quantity-rate products sequentially from zero for value.

**Porting notes**

- Floating summation order can change currency rounding.

**Evidence** [expected_valuation.py L187–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L187-L190) `QueuePool.__init__`; [expected_valuation.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L193-L194) `QueuePool.qty`; [expected_valuation.py L197–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L197-L199) `QueuePool.value`; [expected_valuation.py L254–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L254-L256) `QueuePool.set_balance`; [expected_valuation.py L258–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L258-L259) `QueuePool.clear`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-176"></a>

### E-STK-LEDGER-176 · Replay layered receipts

`state` · trigger `called-by:QueuePool.receive` · applies to Stock Ledger Entry · confidence high

Remember a truthy incoming rate. Net a receipt against a nonpositive tail, switching its rate only when the new balance is positive. Otherwise merge an exactly equal tail rate or append a new layer when different or empty.

**Conditions**

- The nonpositive tail rule precedes equality.

**Evidence** [expected_valuation.py L201–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L201-L211) `QueuePool.receive`

---

<a id="e-stk-ledger-177"></a>

### E-STK-LEDGER-177 · Pick a replay layer

`integration` · trigger `called-by:QueuePool.get_layer_to_consume` · applies to Stock Ledger Entry · confidence high

Search in consumption order for exact equality when a preferred rate is non-null. If absent or unmatched choose the newest layer for last-in-first-out and oldest otherwise.

**Conditions**

- Zero is a searchable preferred rate.

**Evidence** [expected_valuation.py L242–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L242-L252) `QueuePool.get_layer_to_consume`

---

<a id="e-stk-ledger-178"></a>

### E-STK-LEDGER-178 · Replay layered withdrawals

`calculation` · trigger `called-by:QueuePool.issue` · applies to Stock Ledger Entry · confidence high

While demand is positive, seed an empty list with zero units at a non-null preferred rate or the remembered rate. Remember a truthy selected rate. Reduce a larger layer by demand or remove the whole layer and subtract its quantity from demand. If exhausted with demand remaining, append a negative layer at the truthy preferred rate or the last removed rate and stop.

**Conditions**

- No demand means no iteration.

**Formula**

Issued value = layer value before withdrawal − layer value after withdrawal.

**Evidence** [expected_valuation.py L213–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L213-L240) `QueuePool.issue`

---

<a id="e-stk-ledger-179"></a>

### E-STK-LEDGER-179 · Combine expected holdings

`calculation` · trigger `called-by:ItemWarehouseStock.__post_init__` · applies to Stock Ledger Entry · confidence high

Preserve a supplied pool or create a queue for FIFO or LIFO and a moving average pool otherwise. Track batch quantities and values plus one receipt rate per held or prematurely issued serial. The pool pricing explanation distinguishes FIFO, LIFO and moving average.

**Conditions**

- Only LIFO selects newest first.

**Formula**

Quantity = pool + batch quantities + held serial count − short serial count. Value = pool value + batch values + held rates − short rates.

**Evidence** [expected_valuation.py L272–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L272-L285) `<module>`; [expected_valuation.py L287–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L287-L292) `ItemWarehouseStock.__post_init__`; [expected_valuation.py L295–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L295-L301) `ItemWarehouseStock.qty`; [expected_valuation.py L304–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L304-L310) `ItemWarehouseStock.value`; [expected_valuation.py L313–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L313-L314) `ItemWarehouseStock.pool_basis`

---

<a id="e-stk-ledger-180"></a>

### E-STK-LEDGER-180 · Estimate an unpriced issue

`calculation` · trigger `called-by:ItemWarehouseStock.get_rate_to_fall_back_on` · applies to Stock Ledger Entry · confidence high

Use the warehouse-wide average only with strictly positive quantity and value. Otherwise use the first truthy last valuation or pool rate, then the current ledger movement rate. A zero movement has zero ledger rate.

**Conditions**

- Both quantity and value must be positive for the average.

**Formula**

Average = value / quantity. Ledger rate = absolute value of (`stock_value_difference` / `actual_qty`) for nonzero movement.

**Evidence** [expected_valuation.py L316–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L316-L322) `ItemWarehouseStock.get_rate_to_fall_back_on`; [expected_valuation.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L575-L579) `get_ledger_rate`

---

<a id="e-stk-ledger-181"></a>

### E-STK-LEDGER-181 · Prime an empty replay pool

`state` · trigger `called-by:ItemWarehouseStock.receive_into_pool` · applies to Stock Ledger Entry · confidence high

Pass receipts straight into the pool. Before an issue, if quantity is not positive and the pool has no remembered rate, receive zero units at the preferred rate or fallback rate. Then issue the requested units with the preferred rate.

**Conditions**

- A positive balance or remembered rate skips priming.

**Evidence** [expected_valuation.py L324–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L324-L325) `ItemWarehouseStock.receive_into_pool`; [expected_valuation.py L327–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L327-L331) `ItemWarehouseStock.issue_from_pool`

---

<a id="e-stk-ledger-182"></a>

### E-STK-LEDGER-182 · Replay batch lots

`calculation` · trigger `called-by:ItemWarehouseStock.receive_into_batch` · applies to Stock Ledger Entry · confidence high

Create missing lots at zero. Receipts add units and their incoming value. Issues use the batch average when initial quantity is positive, otherwise the warehouse fallback. Subtract units and their value, delete the whole lot when absolute remaining quantity is below 1e-9 and return whether stock was initially positive.

**Conditions**

- Exactly the tolerance retains the lot.

**Formula**

Average = lot value / quantity or zero without quantity. Value movement = signed quantity × selected rate.

**Evidence** [expected_valuation.py L333–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L333-L336) `ItemWarehouseStock.receive_into_batch`; [expected_valuation.py L338–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L338-L351) `ItemWarehouseStock.issue_from_batch`; [expected_valuation.py L268–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L268-L269) `BatchLot.average_rate`; [expected_valuation.py L262–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L262-L265) `<module>`

---

<a id="e-stk-ledger-183"></a>

### E-STK-LEDGER-183 · Replay serial ownership

`state` · trigger `called-by:ItemWarehouseStock.receive_serial` · applies to Stock Ledger Entry · confidence high

A receipt first cancels a prior short serial without recording a new holding. Otherwise store its receipt rate by serial. An issue removes an existing holding and reports success. If missing, store a short serial at fallback rate and report failure.

**Conditions**

- A short serial and a held serial are tracked separately.

**Evidence** [expected_valuation.py L353–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L353-L359) `ItemWarehouseStock.receive_serial`; [expected_valuation.py L361–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L361-L372) `ItemWarehouseStock.issue_serial`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-184"></a>

### E-STK-LEDGER-184 · Distinguish reset from write-off

`state` · trigger `called-by:ItemWarehouseStock.clear` · applies to Stock Ledger Entry · confidence high

Full reset reconstructs the pool, clears batch and both serial maps and zeroes carried value. Residual write-off instead clears the pool and keeps only batches with absolute quantity at least 1e-9, leaving the serial maps untouched. Neither operation explicitly clears the last warehouse valuation rate or the current ledger fallback rate.

**Conditions**

- The residual path does not recreate the pool.

**Evidence** [expected_valuation.py L377–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L377-L384) `ItemWarehouseStock.clear`; [expected_valuation.py L386–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L386-L389) `ItemWarehouseStock.write_off_leftover_value`; [expected_valuation.py L272–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L272-L292) `ItemWarehouseStock`

---

<a id="e-stk-ledger-185"></a>

### E-STK-LEDGER-185 · Stream expected ledgers

`integration` · trigger `called-by:get_expected_valuation` · applies to Stock Ledger Entry · confidence high

Create one settings snapshot, read pairs in groups of 100 and prepare shared data per group. Visit requested pairs in input order, skipping pairs without entries. Use the first entry’s company and apply entries sequentially to the supplied stock or a fresh stock instance. The single-pair interface materializes the results or returns an empty list.

**Conditions**

- Only pairs with entries produce streams.

**Steps**

1. Take one settings snapshot and preload common details for each group of pairs.
2. Visit the requested pairs in order, omitting those without history.
3. Replay their entries sequentially and yield the results.

**Evidence** [expected_valuation.py L392–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L392-L405) `get_expected_valuation`; [expected_valuation.py L408–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L408-L427) `iterate_expected_valuations`; [expected_valuation.py L464–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L464-L471) `replay_ledger`; [expected_valuation.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L93-L93) `<module>`

---

<a id="e-stk-ledger-186"></a>

### E-STK-LEDGER-186 · Reconstruct holdings at an instant

`integration` · trigger `called-by:iterate_expected_stock_at` · applies to Stock Ledger Entry · confidence high

Read groups of 100 pairs through the cutoff date and bulk prepare details before filtering by time. Retain entries at or before the precise instant whose voucher number differs from the exclusion. Skip empty pairs. Replay the remainder fully from fresh stock and yield the pair, stock, last retained entry and details using the first retained company.

**Conditions**

- Exclusion compares number alone.

**Steps**

1. Read histories through the cutoff day and preload details by group.
2. Apply the inclusive instant and voucher-number exclusion.
3. Replay each remaining nonempty history with fresh holdings and return the final state with its last entry.

**Evidence** [expected_valuation.py L430–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L430-L461) `iterate_expected_stock_at`; [expected_valuation.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L93-L93) `<module>`

---

<a id="e-stk-ledger-187"></a>

### E-STK-LEDGER-187 · Classify expected movements

`state` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

Dispatch recognized adjustment vouchers first and Standard Cost second. Otherwise snapshot carried and raw value and record the entry’s ledger rate. A balance reconciliation resets pool quantity and rate. A zero adjustment is a write-off. Positive movements receive stock and negative movements issue it. Other zero movements use the incoming basis without changing lots. Only Stock Reconciliation with a recognized adjustment purpose takes the first branch. Ledger rate is absolute value change per unit or zero for zero movement. The balance test and source rates follow [E-STK-LEDGER-437](/kb/rules/e-stk-ledger-4/#e-stk-ledger-437) and [E-STK-LEDGER-439](/kb/rules/e-stk-ledger-4/#e-stk-ledger-439). Record incoming basis for receipts and ordered unique issue bases under [E-STK-LEDGER-440](/kb/rules/e-stk-ledger-4/#e-stk-ledger-440).

**Conditions**

- All other counts move lots.

**Evidence** [expected_valuation.py L474–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L497) `value_ledger_entry`; [expected_valuation.py L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L374-L375) `ItemWarehouseStock.set_reconciled_balance`; [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`; [expected_valuation.py L745–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L745-L760) `ValuationDetails.is_reconciled_balance`; [expected_valuation.py L762–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L762-L767) `ValuationDetails.is_specific_serial_batch_count`; [expected_valuation.py L769–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L769-L778) `ValuationDetails.get_reconciled_balance`; [expected_valuation.py L582–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L582-L591) `receive_stock`; [expected_valuation.py L594–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L594-L615) `issue_stock`; [expected_valuation.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L575-L579) `get_ledger_rate`

---

<a id="e-stk-ledger-188"></a>

### E-STK-LEDGER-188 · Round expected balances

`calculation` · trigger `called-by:value_ledger_entry` · applies to Stock Ledger Entry · confidence high

When absolute quantity is below tolerance, mark a write-off if the unrounded new carry reaches value tolerance in magnitude, clear leftovers and zero the carry. Otherwise round the full raw value for balance reconciliations and whole-value entries. For other entries round previous carry plus raw change. Use currency precision each time. After full valuation refresh a moving average pool’s rate only if its nonzero quantity equals total stock. A whole-value entry is pooled Moving Average. Residual clearing preserves serial maps and batches of magnitude at least 1e-9 units. For pooled FIFO or LIFO with nonzero pool units equal to total units use raw pool value per unit. Otherwise divide carry by nonzero total units or retain the previous rate at zero. Return units, carry, carry change, rate and basis.

**Conditions**

- Adjustment vouchers and Standard Cost have already returned. Quantity below tolerance in magnitude selects clearing, and value at or above tolerance in magnitude adds the write-off basis unless already present.
- Outside clearing use full value for reconciliation resets or pooled Moving Average, otherwise use incremental value.

**Steps**

1. Inspect the absolute remaining units against quantity tolerance and clear any immaterial holdings.
2. For material quantities round either the full value or the prior carry plus raw change.
3. After full valuation synchronize the moving average rate when the pool alone holds the entire nonzero balance.

**Formula**

Incremental carry = rounded(previous carry + (raw value after − raw value before)). Refreshed average = rounded carry / pool quantity.

**Evidence** [expected_valuation.py L499–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L499-L512) `value_ledger_entry`; [expected_valuation.py L568–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L568-L572) `carry_moving_average_rate_from_rounded_value`; [expected_valuation.py L474–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L474-L497) `value_ledger_entry`; [expected_valuation.py L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L374-L375) `ItemWarehouseStock.set_reconciled_balance`; [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`; [expected_valuation.py L745–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L745-L760) `ValuationDetails.is_reconciled_balance`; [expected_valuation.py L762–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L762-L767) `ValuationDetails.is_specific_serial_batch_count`; [expected_valuation.py L769–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L769-L778) `ValuationDetails.get_reconciled_balance`; [expected_valuation.py L582–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L582-L591) `receive_stock`; [expected_valuation.py L594–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L594-L615) `issue_stock`; [expected_valuation.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L575-L579) `get_ledger_rate`; [expected_valuation.py L377–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L377-L384) `ItemWarehouseStock.clear`; [expected_valuation.py L386–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L386-L389) `ItemWarehouseStock.write_off_leftover_value`; [expected_valuation.py L272–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L272-L292) `ItemWarehouseStock`; [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`; [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`; [expected_valuation.py L657–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L665) `ValuationSettings.__init__`; [expected_valuation.py L1092–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1092-L1095) `get_inventory_dimension_fields`

---

<a id="e-stk-ledger-189"></a>

### E-STK-LEDGER-189 · Accept adjustment count-outs

`state` · trigger `called-by:value_adjustment_entry` · applies to Stock Ledger Entry · confidence high

For adjustment entries before the last in their group, adopt recorded stock value as carry and return the recorded balance quantity, change, value and rate as reset figures. At the last entry calculate its opening carry from recorded value less change and clear expected holdings. The group is voucher, item and warehouse. On earlier rows convert each output to float and leave the lot maps untouched.

**Conditions**

- Only the last entry rebuilds holdings.

**Evidence** [expected_valuation.py L515–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L515-L530) `value_adjustment_entry`; [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`

---

<a id="e-stk-ledger-190"></a>

### E-STK-LEDGER-190 · Replay adjustment counts

`calculation` · trigger `called-by:value_adjustment_entry` · applies to Stock Ledger Entry · confidence high

Use each row’s valuation rate. For serial rows receive one unit per parsed serial into the pool for Standard Cost or all-pooled items and into serial holdings otherwise. Without serials use a separately valued batch outside Standard Cost or receive nonzero quantities into the pool. Round after each row to currency precision and refresh the moving average carry rate at the end. Use voucher, item and warehouse rows in detail index order. With no rows the cleared balance remains. Synchronize only a nonzero moving average pool holding the entire quantity. Return the adjusted basis using queue eligibility and the opening carry from [E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189).

**Conditions**

- A serial row takes precedence over batch handling.

**Formula**

Standard carry = rounded total value. Other carry = rounded(prior carry + change in raw value).

**Evidence** [expected_valuation.py L532–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L532-L547) `value_adjustment_entry`; [expected_valuation.py L550–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L550-L565) `count_in_adjustment_row`; [expected_valuation.py L515–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L515-L530) `value_adjustment_entry`; [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`; [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`; [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`; [expected_valuation.py L568–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L568-L572) `carry_moving_average_rate_from_rounded_value`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-stk-ledger-191"></a>

### E-STK-LEDGER-191 · Explain expected lot pricing

`state` · trigger `called-by:receive_stock` · applies to Stock Ledger Entry · confidence high

Route movements to serial first, then separately priced batch, then pool. Receipts use incoming pricing. For issues report serial receipt or batch average only when on hand and otherwise fallback. For pool issues use any non-null purchase return preference, otherwise report the pool basis for positive prior stock and fallback for other balances. Join distinct issue explanations in encounter order.

**Conditions**

- A purchase return preference overrides the ordinary pool explanation.

**Evidence** [expected_valuation.py L582–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L582-L591) `receive_stock`; [expected_valuation.py L594–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L594-L615) `issue_stock`

---

<a id="e-stk-ledger-192"></a>

### E-STK-LEDGER-192 · Replay standard cost

`calculation` · trigger `called-by:value_at_standard_cost` · applies to Stock Ledger Entry · confidence high

Use the rate effective on the posting date. Take a reconciled balance only when there is no bundle. Otherwise add signed movement to prior pool quantity. Reset pool quantity and rate and round total value to currency precision. Use the latest submitted item and company cost through posting, newest creation on date ties or zero if missing. Return standard basis and change from prior carry, retaining the previous rate at zero total units.

**Conditions**

- Bundled count entries move stock incrementally.

**Formula**

Carry = rounded(stock value at effective standard rate).

**Evidence** [expected_valuation.py L618–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L618-L631) `value_at_standard_cost`; [expected_valuation.py L846–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L846-L854) `ValuationDetails.get_standard_rate`; [expected_valuation.py L1072–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1072-L1089) `get_standard_rates`; [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`

---

<a id="e-stk-ledger-193"></a>

### E-STK-LEDGER-193 · Publish expected movement figures

`calculation` · trigger `called-by:make_expected_values` · applies to Stock Ledger Entry · confidence high

If queue rating applies and nonzero pool quantity equals total quantity, use raw pool value per unit. Otherwise for nonzero total quantity use rounded carry per unit. Zero quantity retains the prior rate. Return balance quantity, value change, carry, rate and pricing basis.

**Conditions**

- The raw quotient requires pure queue holdings.

**Formula**

Value change = new carry − previous carry.

**Evidence** [expected_valuation.py L634–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L634-L651) `make_expected_values`

---

<a id="e-stk-ledger-194"></a>

### E-STK-LEDGER-194 · Set replay tolerances

`defaulting` · trigger `called-by:ValuationSettings.__init__` · applies to Stock Ledger Entry · confidence high

Read integer quantity precision with fallback 3, ledger currency precision, configured dimension field names and the integer batch pooling switch once for the settings object.

**Conditions**

- The quantity precision defaults to 3 when no usable setting is returned.

**Settings**

- System Settings `float_precision` controls quantity tolerance and Stock Settings `do_not_use_batchwise_valuation` supplies the pooling choice.

**Formula**

Quantity and value tolerances each equal 1 / 10 raised to the corresponding precision.

**Evidence** [expected_valuation.py L657–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L657-L665) `ValuationSettings.__init__`; [expected_valuation.py L1092–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1092-L1095) `get_inventory_dimension_fields`

---

<a id="e-stk-ledger-195"></a>

### E-STK-LEDGER-195 · Preload replay context

`integration` · trigger `called-by:LedgerData.__init__` · applies to Stock Ledger Entry · confidence high

Flatten the pair histories and obtain bundle rows, direct and child batch names and valuation flags. Load counted balances, adjustment vouchers, rows and final entries, item and company methods and return rates. Fetch standard rates only for entries resolving to Standard Cost.

**Conditions**

- Missing batch identifiers do not enter the batch set.

**Evidence** [expected_valuation.py L673–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L673-L696) `LedgerData.__init__`; [expected_valuation.py L698–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L698-L703) `LedgerData.get_batches`

---

<a id="e-stk-ledger-196"></a>

### E-STK-LEDGER-196 · Resolve expected valuation method

`defaulting` · trigger `called-by:LedgerData.get_valuation_method` · applies to Stock Ledger Entry · confidence high

Load item methods and tracking choices for requested names, returning an empty map for no names. Load all company methods. Resolve the first truthy method from item, company and global settings, defaulting to FIFO.

**Conditions**

- Each fallback requires all preceding choices to be falsy.

**Settings**

- Item, Company and Stock Settings `valuation_method` are consulted in order.

**Evidence** [expected_valuation.py L705–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L705-L711) `LedgerData.get_valuation_method`; [expected_valuation.py L981–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L981-L998) `get_item_settings`; [expected_valuation.py L1001–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1001-L1002) `get_company_valuation_methods`

---

<a id="e-stk-ledger-197"></a>

### E-STK-LEDGER-197 · Decide replay lot eligibility

`validation` · trigger `called-by:ValuationDetails.__init__` · applies to Stock Ledger Entry · confidence high

For serial-tracked items with individual serial pricing off, pool everything. Disable batch valuation also for Moving Average with the global batch disable option. Otherwise price a batch separately only if in the loaded enabled set. Carry settings precision, tolerances and dimensions into the pair.

**Conditions**

- A batch needs both eligibility and membership.

**Settings**

- Item `use_serial_no_wise_valuation` and the `do_not_use_batchwise_valuation` setting affect lot eligibility.

**Evidence** [expected_valuation.py L717–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L717-L735) `ValuationDetails.__init__`; [expected_valuation.py L737–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L737-L738) `ValuationDetails.is_valued_batch_wise`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-198"></a>

### E-STK-LEDGER-198 · Identify absolute counts

`validation` · trigger `called-by:ValuationDetails.is_reconciled_balance` · applies to Stock Ledger Entry · confidence high

Only Stock Reconciliation without adjustment flag, direct batch or populated dimension can set a balance. For all-pooled items without batch tracking reject only a specific count identified by a bundle and an available detail with `reconcile_all_serial_batch` off. Otherwise require both bundle and inline serial to be absent.

**Conditions**

- All other counts move lots.

**Evidence** [expected_valuation.py L745–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L745-L760) `ValuationDetails.is_reconciled_balance`; [expected_valuation.py L762–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L762-L767) `ValuationDetails.is_specific_serial_batch_count`

---

<a id="e-stk-ledger-199"></a>

### E-STK-LEDGER-199 · Choose counted quantity and rate

`defaulting` · trigger `called-by:ValuationDetails.get_reconciled_balance` · applies to Stock Ledger Entry · confidence high

Use detail quantity and valuation rate if found. For negative movement with bundle or serial use the detail’s current valuation rate instead. Without detail use the ledger balance quantity and valuation rate. Convert both results to floats.

**Conditions**

- The current rate override requires tracked outward movement.

**Evidence** [expected_valuation.py L769–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L769-L778) `ValuationDetails.get_reconciled_balance`

---

<a id="e-stk-ledger-200"></a>

### E-STK-LEDGER-200 · Select whole or queue valuation

`validation` · trigger `called-by:ValuationDetails.is_valued_as_a_whole` · applies to Stock Ledger Entry · confidence high

All-pooled items qualify as pooled unconditionally. Other entries require no bundle, no serial and no separately valued direct batch. Pooled Moving Average entries use whole-value recomputation and pooled FIFO or LIFO entries use queue rates.

**Conditions**

- Other entries use neither flag.

**Evidence** [expected_valuation.py L780–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L780-L784) `ValuationDetails.is_valued_as_a_whole`; [expected_valuation.py L786–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L786-L788) `ValuationDetails.is_rated_by_queue`; [expected_valuation.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L790-L799) `ValuationDetails.is_valued_in_pool`

---

<a id="e-stk-ledger-201"></a>

### E-STK-LEDGER-201 · Expand replay lots

`integration` · trigger `called-by:ValuationDetails.get_lot_movements` · applies to Stock Ledger Entry · confidence high

For all-pooled items emit one movement at absolute quantity and incoming rate, overriding the rate from available reconciliation detail for Stock Reconciliation. Otherwise use each available bundle child’s absolute quantity, rate, batch and serial. Without usable children emit one unit per inline serial at incoming rate or one absolute movement with the direct batch. For inline text split commas and newlines, trim entries and discard blanks. A list is accepted as supplied.

**Conditions**

- The first applicable representation wins.

**Evidence** [expected_valuation.py L801–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L801-L832) `ValuationDetails.get_lot_movements`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-stk-ledger-202"></a>

### E-STK-LEDGER-202 · Locate purchase returns

`integration` · trigger `called-by:ValuationDetails.get_purchase_return_rate` · applies to Stock Ledger Entry · confidence high

Only FIFO or LIFO outside all-pooled serial mode uses a return preference. For Purchase Receipt, Purchase Invoice and Subcontracting Receipt collect negative entries whose voucher is a return with an original reference. Resolve each linked detail’s original row through the type-specific return field. Absent mappings yield no preference. The original-row fields are `purchase_receipt_item`, `purchase_invoice_item` and `subcontracting_receipt_item` respectively. Without a row link try the voucher-level match of [E-STK-LEDGER-203](/kb/rules/e-stk-ledger-2/#e-stk-ledger-203).

**Conditions**

- Other types and methods receive no preferred rate.

**Evidence** [expected_valuation.py L834–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L834-L844) `ValuationDetails.get_purchase_return_rate`; [expected_valuation.py L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L89-L89) `<module>`; [expected_valuation.py L1005–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1005-L1044) `get_purchase_return_rates`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [expected_valuation.py L1046–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1046-L1069) `get_purchase_return_rates`

---

<a id="e-stk-ledger-203"></a>

### E-STK-LEDGER-203 · Match original receipt cost

`integration` · trigger `called-by:get_purchase_return_rates` · applies to Stock Ledger Entry · confidence high

Read noncancelled positive entries of the original voucher type and numbers in ascending posting then creation order. Keep the first floating incoming rate by original number, item and warehouse and separately by that key plus detail. If a returned detail is known use only its exact match. Otherwise use the broader match. Save non-null results by return ledger name.

**Conditions**

- A failed exact detail match has no broader fallback.

**Evidence** [expected_valuation.py L1046–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1046-L1069) `get_purchase_return_rates`

---

<a id="e-stk-ledger-204"></a>

### E-STK-LEDGER-204 · Select historical standard rate

`defaulting` · trigger `called-by:ValuationDetails.get_standard_rate` · applies to Stock Ledger Entry · confidence high

Collect submitted standard costs for the given items by item and company sorted by effective date then creation ascending. Use the last rate effective on or before posting and stop at the first future date. Missing history means zero.

**Conditions**

- Equal effective dates favor the later creation.

**Evidence** [expected_valuation.py L846–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L846-L854) `ValuationDetails.get_standard_rate`; [expected_valuation.py L1072–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L1072-L1089) `get_standard_rates`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-205"></a>

### E-STK-LEDGER-205 · Read exact pair histories

`integration` · trigger `called-by:get_ledger_entries` · applies to Stock Ledger Entry · confidence high

Select the ledger fields for identity, dates, voucher, quantities, rates, values, tracking and adjustment plus configured dimensions. Require noncancellation and an exact requested pair. Apply an inclusive posting date ceiling if supplied. Group in item, warehouse, posting timestamp and creation order.

**Conditions**

- Document status is unrestricted.

**Evidence** [expected_valuation.py L857–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L857-L885) `get_ledger_entries`; [expected_valuation.py L95–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L95-L118) `<module>`

---

<a id="e-stk-ledger-206"></a>

### E-STK-LEDGER-206 · Read batch valuation evidence

`integration` · trigger `called-by:get_bundle_rows` · applies to Stock Ledger Entry · confidence high

Read bundle children in groups of 1000 parents, ordered by parent and row index with serial, batch, quantity and incoming rate. Also read batch names in groups of 1000, retaining only those with `use_batchwise_valuation` equal to 1.

**Conditions**

- Only flagged batch names enter the valuation set.

**Evidence** [expected_valuation.py L888–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L888-L900) `get_bundle_rows`; [expected_valuation.py L903–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L903-L915) `get_batch_wise_valued_batches`

---

<a id="e-stk-ledger-207"></a>

### E-STK-LEDGER-207 · Index adjustment boundaries

`integration` · trigger `called-by:get_adjustment_vouchers` · applies to Stock Ledger Entry · confidence high

Among referenced Stock Reconciliation documents find those with purpose Adjustment Entry. Read headers and their detail rows in groups of 1000, grouping rows by parent, item and warehouse in row order. Retain the last encountered ledger name per such combination as the reset endpoint.

**Conditions**

- A matching number with another voucher type does not qualify.

**Evidence** [expected_valuation.py L918–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L918-L933) `get_adjustment_vouchers`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [expected_valuation.py L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L740-L743) `ValuationDetails.is_adjustment_voucher`; [expected_valuation.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L936-L948) `get_adjustment_rows`; [expected_valuation.py L951–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L951-L959) `get_adjustment_last_entries`

---

<a id="e-stk-ledger-208"></a>

### E-STK-LEDGER-208 · Index reconciliation details

`integration` · trigger `called-by:get_reconciled_balances` · applies to Stock Ledger Entry · confidence high

For Stock Reconciliation entries with detail links read distinct referenced rows in groups of 1000. Index the quantity, valuation rate, current valuation rate and full-count switch by detail name.

**Conditions**

- Entries without a link supply no row.

**Evidence** [expected_valuation.py L962–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L962-L978) `get_reconciled_balances`

---

<a id="e-stk-ledger-209"></a>

### E-STK-LEDGER-209 · Plan only material discrepancies

`calculation` · trigger `called-by:get_adjustment_plans` · applies to Stock Reconciliation · confidence high

For each replayed pair store its last recorded quantity and value. If both absolute deviations from expected quantity and carried value are strictly below their tolerances record an already-correct reason. Otherwise build rows. Pairs without history are omitted. Use [E-STK-LEDGER-186](/kb/rules/e-stk-ledger-2/#e-stk-ledger-186) for the inclusive cutoff and voucher exclusion and [E-STK-LEDGER-194](/kb/rules/e-stk-ledger-2/#e-stk-ledger-194) for tolerances. Both recorded values are float-converted.

**Conditions**

- Equality to either tolerance requires planning.

**Formula**

Plan quantity = sum of row quantities. Plan value = sum of row quantity × valuation rate.

**Evidence** [valuation_adjustment.py L104–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L104-L131) `get_adjustment_plans`; [valuation_adjustment.py L87–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L87-L88) `AdjustmentPlan.qty`; [valuation_adjustment.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L91-L92) `AdjustmentPlan.value`

---

<a id="e-stk-ledger-210"></a>

### E-STK-LEDGER-210 · Exclude impossible counts

`validation` · trigger `called-by:set_adjustment_rows` · applies to Stock Reconciliation · confidence high

Record an exclusion reason for any short serial or batch quantity strictly below negative quantity tolerance. Build one standard layer at the date’s effective rate, existing queue layers in order or one average layer. Drop layers below tolerance in magnitude. A remaining negative layer gives a negative-stock exclusion reason. A batch exactly at negative tolerance neither blocks nor produces a positive batch row. A negative pool layer at that magnitude blocks.

**Conditions**

- Excluded plans produce no count rows.

**Evidence** [valuation_adjustment.py L134–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L134-L145) `set_adjustment_rows`; [valuation_adjustment.py L170–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L170-L183) `get_pool_layers`; [valuation_adjustment.py L146–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L146-L167) `set_adjustment_rows`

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

**Evidence** [valuation_adjustment.py L186–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L186-L206) `get_pooled_lots`; [valuation_adjustment.py L209–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L209-L215) `values_serial_nos_in_pool`; [valuation_adjustment.py L247–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L247-L287) `get_ledger_lots`; [serial_batch_bundle.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L40-L40) `<module>`; [valuation_adjustment.py L289–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L289-L304) `get_ledger_lots`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-213"></a>

### E-STK-LEDGER-213 · Allocate pooled labels

`calculation` · trigger `called-by:spread_over_layers` · applies to Stock Reconciliation · confidence high

For each layer while at least tolerance remains, consume the first available label by the lesser remaining quantity, reducing both balances and discarding labels below tolerance. Emit a batch row per allocation or gather serial names into one row per layer priced at its rate with count as quantity. Emit any layer remainder at least tolerance without a label.

**Conditions**

- Allocation stops when labels run out or the layer drops below tolerance.

**Formula**

Allocation = min(layer remainder, label remainder).

**Evidence** [valuation_adjustment.py L218–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L218-L244) `spread_over_layers`

**Audit** round 1: faithful, then none-needed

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

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-216"></a>

### E-STK-LEDGER-216 · Draft a comparison adjustment

`defaulting` · trigger `called-by:make_adjustment_entry` · applies to Stock Reconciliation · confidence high

Plan the pairs at the combined posting instant. Create a Stock Reconciliation with Adjustment Entry purpose, comparison origin, fixed posting time and supplied company. Prefer supplied expense account then company stock adjustment account then a non-group company Stock Adjustment account. Default missing cost center from company. Append only plans without reasons, permitting zero valuation for falsy rates and enabling inline tracking for batch or newline-joined serials. Insert only if rows exist and return document and all plans.

**Conditions**

- An empty eligible set leaves an unsaved document.

**Steps**

1. Generate a plan at the combined date and time and prepare a comparison adjustment with company defaults.
2. Append eligible rows, including the tracking representation and any zero-rate allowance.
3. Insert only if rows were produced and return the document together with the plans.

**Settings**

- Company `stock_adjustment_account` and `cost_center` supply defaults.

**Evidence** [valuation_adjustment.py L307–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L307-L341) `make_adjustment_entry`; [valuation_adjustment.py L344–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L344-L347) `get_stock_adjustment_account`; [valuation_adjustment.py L350–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L350-L360) `make_item_row`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`

---

<a id="e-stk-ledger-217"></a>

### E-STK-LEDGER-217 · Cache plans excluding self

`integration` · trigger `called-by:AdjustmentEntry.__init__` · applies to Stock Reconciliation · confidence high

Combine document date and time and group rows by item and warehouse preserving order. When the document plan flag is null, plan those pairs excluding the document number. Reuse the stored result on subsequent calls including an empty mapping.

**Conditions**

- Only null triggers computation.

**Evidence** [valuation_adjustment.py L366–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L366-L368) `AdjustmentEntry.__init__`; [valuation_adjustment.py L370–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L370-L375) `AdjustmentEntry.get_rows_by_item_warehouse`; [valuation_adjustment.py L377–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L377-L385) `AdjustmentEntry.get_plans`

---

<a id="e-stk-ledger-218"></a>

### E-STK-LEDGER-218 · Restrict adjustment origin

`permission` · trigger `validate` · applies to Stock Reconciliation · confidence high

The adjustment purpose takes a separate validation path requiring the comparison origin flag. Default absent expense account and cost center from the company, validate time and account, verify plans and check reserved stock only on submission. For submission enforce [E-STK-LEDGER-446](/kb/rules/e-stk-ledger-4/#e-stk-ledger-446) after plan validation. Expense account checks follow [E-STK-LEDGER-230](/kb/rules/e-stk-ledger-2/#e-stk-ledger-230).

**Conditions**

- The document uses the adjustment purpose.

**Refused when**

- Reject a missing origin flag as manual use and direct users to normal reconciliation or opening purposes.

**Evidence** [valuation_adjustment.py L436–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L436-L446) `AdjustmentEntry.validate_made_from_report`; [stock_reconciliation.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L80-L83) `StockReconciliation.validate`; [stock_reconciliation.py L118–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L118-L135) `StockReconciliation.validate_adjustment_entry`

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

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Build keys from batch or null, sorted parsed serials and quantity rounded to 6 places. Sort supplied and planned rows by key then rate. Require equal lengths, identical keys and rates equal at the first supplied row’s valuation precision. Only matching groups have row amounts set. Convert supplied quantities and rates to floats before sorting. Split comma or newline serial text, trimming and dropping blanks. Use the rounding method of [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422) for precision comparisons.

**Conditions**

- Every row must match after sorting.

**Steps**

1. Build comparable keys using batch, sorted serial numbers and rounded quantity.
2. Sort both groups by key and then rate and compare length, keys and precision-adjusted rates.
3. Assign amounts only after the group matches.

**Refused when**

- When the row counts, keys or precision-adjusted rates differ, refuse the proposed count and instruct the user to regenerate it from Stock Valuation Comparison.

**Porting notes**

- Sorting mixed null and textual batch identifiers depends on runtime comparability.

**Evidence** [valuation_adjustment.py L403–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L403-L430) `AdjustmentEntry.validate`; [valuation_adjustment.py L70–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L70-L71) `AdjustmentRow.key`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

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

**Audit** round 1: faithful, then none-needed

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

**Evidence** [valuation_adjustment.py L474–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L474-L501) `AdjustmentEntry.reset`; [valuation_adjustment.py L524–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L524-L531) `AdjustmentEntry.get_lots_on_hand`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`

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

**Formula**

Priming quantity = target − recorded quantity.

**Evidence** [valuation_adjustment.py L533–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L533-L566) `AdjustmentEntry.get_lots_to_prime`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`

---

<a id="e-stk-ledger-225"></a>

### E-STK-LEDGER-225 · Count out then restore

`posting` · trigger `called-by:AdjustmentEntry.reset` · applies to Stock Reconciliation · confidence high

First offset unlabelled shortages at or below −1e-9 with a zero-rate receipt. Issue all positive on-hand lots together if present. Then issue unlabelled balances at least 1e-9. Finally post each nonzero row at its valuation rate, mapping each parsed serial to one or otherwise the batch to row quantity. Unlabelled rows use no lot map.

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

---

<a id="e-stk-ledger-226"></a>

### E-STK-LEDGER-226 · Post each reset leg separately

`posting` · trigger `called-by:AdjustmentEntry.post_entry` · applies to Stock Reconciliation · confidence high

Mark each movement active and adjustment-related with voucher date, time, company, item stock unit and row identifier plus any suffix. Set incoming rate only for positive quantities. With lots create an unsubmitted inward or outward bundle for the signed quantity and floating rate using serial keys for serial items or batch mapping otherwise. Persist the bundle on count-in rows only without touching modification time. Post each leg individually allowing negative stock.

**Conditions**

- Set the incoming rate only for a receipt.
- Create a bundle only with a lot map and choose its direction by the sign of the movement.
- Write the bundle back to the detail only on count-in.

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

After reserved stock validation, select active voucher movements in posting then creation order and reverse the list. Preserve quantities, rates, detail and tracking data, mark cancellation and adjustment and submit the list allowing negative stock only when nonempty. Follow with accounting cancellation and future replay. Carry original posting date and time, stock unit and bundle link with the reconciliation company. The controller exempts GL Entry, Stock Ledger Entry, Repost Item Valuation, Serial and Batch Bundle and Item Standard Cost from linked-document cancellation handling. Apply [E-STK-LEDGER-446](/kb/rules/e-stk-ledger-4/#e-stk-ledger-446) before reversal.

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

**Evidence** [valuation_adjustment.py L671–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L671-L706) `AdjustmentEntry.cancel`; [stock_reconciliation.py L235–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L235-L249) `StockReconciliation.on_cancel`

---

<a id="e-stk-ledger-229"></a>

### E-STK-LEDGER-229 · Replace the adjustment total after replay

`calculation` · trigger `called-by:AdjustmentEntry.set_difference_amount_from_ledger` · applies to Stock Reconciliation · confidence high

Sum value changes on active ledger rows matching the document type and number. Store the result at document difference precision without updating modification time, bypassing ordinary row refresh. An empty aggregate converts to zero.

**Conditions**

- The reconciliation purpose identifies an adjustment.

**Formula**

`difference_amount` = rounded sum of `stock_value_difference`.

**Evidence** [valuation_adjustment.py L708–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L708-L724) `AdjustmentEntry.set_difference_amount_from_ledger`; [stock_reconciliation.py L1448–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1448-L1450) `StockReconciliation.recalculate_difference_amount_from_ledger`

---

<a id="e-stk-ledger-230"></a>

### E-STK-LEDGER-230 · Require valid difference accounting

`validation` · trigger `called-by:AdjustmentEntry.post` · applies to Stock Reconciliation · confidence high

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

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_reconciliation.py L1338–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1338-L1359) `StockReconciliation.validate_expense_account`; [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`

---

<a id="e-stk-ledger-231"></a>

### E-STK-LEDGER-231 · Offset inventory value changes

`posting` · trigger `called-by:AdjustmentEntry.post` · applies to Stock Reconciliation · confidence medium

For submitted stock under perpetual inventory the controller resolves inventory accounts and obtains voucher details using reconciliation expense and cost center defaults. For each mapped ledger movement debit inventory by its signed value change rounded at debit precision and debit the offset by the negative amount. Use target inventory when a target warehouse exists, otherwise row expense. Pass inventory account currency on the inventory leg and prefer ledger project, then row, then voucher. Cancellation checks existing accounting entries and requests reversal by voucher. Use active movements grouped by voucher detail, matching voucher type and number. The precision comes from the cached GL Entry `debit_in_account_currency` precision. Both legs use the row cost center, voucher remarks or the stock posting default and the row opening flag then voucher opening flag then No. Outside reposting, cancellation also invokes exchange gain or loss journal cancellation before checking for any voucher GL row.

**Conditions**

- Accounting generation requires submission and an inventory map requirement, provisional accounting or fixed asset rows.

**Refused when**

- Require a cost center when generating reconciliation entries.
- Reject an unmapped company warehouse and request warehouse or default inventory configuration.

**Open questions**

- How does the downstream accounting builder convert differing account currencies and merge legs?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for gains, difference account for losses | Difference account for gains, inventory for losses | Signed rounded stock value change with inventory account currency supplied | Reverse existing voucher entries. |

**Evidence** [valuation_adjustment.py L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L464-L472) `AdjustmentEntry.post`; [stock_reconciliation.py L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L157) `StockReconciliation.on_submit`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1011–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1083) `StockController.get_gl_entries`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `StockController.get_gl_entries`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [stock_reconciliation.py L244–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L249) `StockReconciliation.on_cancel`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`

---

<a id="e-stk-ledger-232"></a>

### E-STK-LEDGER-232 · Classify report adjustments

`integration` · trigger `called-by:is_adjustment_voucher` · applies to Stock Reconciliation · confidence high

A named Stock Reconciliation qualifies by cached Adjustment Entry purpose. For reporting preload all nondraft adjustment names including cancelled documents and optionally lot changes when requested. A report row requires the adjustment flag, reconciliation type and membership in that name set.

**Conditions**

- Draft adjustments never enter the report set.

**Evidence** [valuation_adjustment.py L727–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L727-L732) `is_adjustment_voucher`; [valuation_adjustment.py L747–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L747-L756) `AdjustmentNetting.__init__`; [valuation_adjustment.py L758–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L758-L763) `AdjustmentNetting.is_adjustment`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`

---

<a id="e-stk-ledger-233"></a>

### E-STK-LEDGER-233 · Collapse contiguous resets

`report` · trigger `called-by:AdjustmentNetting.net` · applies to Stock Reconciliation · confidence high

Read in posting order. Group adjacent recognized adjustment rows by voucher number and selected fields, defaulting to item and warehouse. Copy the first, sum present movement and value change fields and replace present closing quantity, stock value and rate from each later row. Flush at key change and end and emit unrelated rows unchanged.

**Conditions**

- Separated groups with the same key remain separate.

**Formula**

Net movement and change are signed sums.

**Evidence** [valuation_adjustment.py L765–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L765-L799) `AdjustmentNetting.net`

**Audit** round 1: faithful, then none-needed

---

<a id="e-stk-ledger-234"></a>

### E-STK-LEDGER-234 · Prepare lot-aware reporting

`report` · trigger `called-by:AdjustmentNetting.net_by_lot` · applies to Stock Reconciliation · confidence high

For groups of 1000 voucher names read children of submitted noncancelled reconciliation bundles and total signed quantities and value differences by voucher, item, warehouse and serial or otherwise batch. Net entries by configured item field and warehouse first. Split recognized groups only when matching lot changes exist. The parent alone carries the status filters. Group by the parent item and warehouse, converting child quantities and changes to floats. The configurable item key defaults to `item_code`.

**Conditions**

- With no changes emit the net row intact.

**Evidence** [valuation_adjustment.py L801–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L801-L815) `AdjustmentNetting.net_by_lot`; [valuation_adjustment.py L818–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L818-L854) `get_adjustment_lot_changes`

---

<a id="e-stk-ledger-235"></a>

### E-STK-LEDGER-235 · Preserve age of unchanged lots

`report` · trigger `called-by:split_by_lot` · applies to Stock Reconciliation · confidence high

Emit combined leaving then arriving serial rows with sorted newline-delimited names, followed by individual batches in sorted order. Only changes at least 1e-9 in magnitude qualify. Clear bundle references and set tracking labels on each output. Emit a label-free remainder only if the absolute remaining quantity reaches the same threshold, with remaining value.

**Conditions**

- A value-only residual is omitted.

**Formula**

Remainder = net quantity and value less emitted lot totals.

**Evidence** [valuation_adjustment.py L857–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L857-L891) `split_by_lot`; [valuation_adjustment.py L860–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L860-L868) `split_by_lot.lot_entry`; [valuation_adjustment.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L48-L48) `<module>`

---

<a id="e-stk-ledger-236"></a>

### E-STK-LEDGER-236 · Prevent changes before a reset

`validation` · trigger `called-by:validate_no_later_adjustment_entry` · applies to Stock Ledger Entry · confidence high

Skip if no submitted adjustment exists. Otherwise find the newest later noncancelled ledger entry of another submitted adjustment dated on or after this posting date for the same item. Require the same warehouse or a matching serial or batch in its bundle children. This applies to postings and cancellations. On cancellation include equal posting instants with later creation than the earliest cancelled movement for the voucher and pair. The single-result query sorts only by posting instant descending. A matching lot can belong to another warehouse.

**Conditions**

- Any matching later reset blocks the operation.

**Refused when**

- Refuse a conflicting post or cancellation with the attempted pair, conflicting voucher and time. Advise posting at or after that instant or cancelling the adjustment first.

**Evidence** [valuation_adjustment.py L894–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L894-L950) `validate_no_later_adjustment_entry`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [valuation_adjustment.py L953–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L953-L973) `get_later_than`; [valuation_adjustment.py L976–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L976-L994) `get_serial_and_batch_nos`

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

`integration` · trigger `called-by:get_adjusted_until` · applies to Stock Reconciliation · confidence high

With no requested pairs return an empty map. Otherwise select noncancelled reconciliation ledger rows joined to adjustment-purpose headers for the requested items, optionally through an inclusive date. Walk by timestamp ascending and overwrite each item and warehouse key so its last row survives.

**Conditions**

- The query restricts items only and can return other warehouses.

**Edge cases**

- There is no header submission predicate or creation tie-break.

**Evidence** [valuation_adjustment.py L997–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L997-L1025) `get_adjusted_until`

---

<a id="e-stk-ledger-239"></a>

### E-STK-LEDGER-239 · Order the replay queue

`integration` · trigger `called-by:RepostQueue.__init__` · applies to Stock Ledger Entry · confidence high

Load optional entries into a priority queue. Sort first by parsed posting timestamp, then parsed creation and finally an increasing insertion counter. Removal returns the earliest entry. Peeks expose the first or a requested number of smallest entries without removal.

**Evidence** [stock_ledger.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L101-L104) `RepostQueue.__init__`; [stock_ledger.py L106–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L106-L109) `RepostQueue.extend`; [stock_ledger.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L111-L112) `RepostQueue.popleft`; [stock_ledger.py L114–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L114-L115) `RepostQueue.first`; [stock_ledger.py L117–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L117-L118) `RepostQueue.peek`; [stock_ledger.py L120–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L120-L121) `RepostQueue.__len__`

**Tests cited** `TestRepostItemValuation.test_repost_covers_every_entry_once_across_batches`, `TestStockLedgerEntry.test_tie_breaking`

---

<a id="e-stk-ledger-240"></a>

### E-STK-LEDGER-240 · Protect closed stock periods

`validation` · trigger `called-by:validate_stock_frozen_by_closing_entry` · applies to Stock Ledger Entry · confidence high

Resolve the company from the first row or its cached warehouse. With a protected closing check every dated row against its end. Undated rows and companies without a closing pass this guard. The protected closing is the latest submitted Completed unscoped closing through the company’s maximum submitted period end as specified by [E-STK-LEDGER-066](/kb/rules/e-stk-ledger-1/#e-stk-ledger-066).

**Conditions**

- Any supplied posting date on or before the closing end conflicts.

**Refused when**

- Block the transaction, show the linked closing and cutoff and advise cancelling the period voucher first.

**Evidence** [stock_ledger.py L128–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L128-L151) `validate_stock_frozen_by_closing_entry`; [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `<module>`; [stock_closing_entry.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L83-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

**Tests cited** `TestStockClosingEntryDates.test_backdated_entry_before_open_closing_is_reposted`

---
