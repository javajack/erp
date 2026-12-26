---
title: "E-ACC-STRUCT: rules 241 to 360"
description: "Rule catalogue for Accounts, periods, cost centres, dimensions, closing and reposting, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Accounts, periods, cost centres, dimensions, closing and reposting](/kb/accounting/e-acc-struct/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-struct-241"></a>

### E-ACC-STRUCT-241 · Queue a deduplicated repost

`automation` · trigger `called-by:start_repost` · applies to Repost Accounting Ledger · confidence high

Warn on an inactive scheduler but continue. Persist Queued and the framework job reference derived from `repost_accounting_ledger`, double colon and document name. Enqueue repost after commit on the long queue with deduplication by this identifier and timeout 1500 seconds. Execute immediately without worker commits in tests and give transaction ownership to the worker otherwise. Notify the user.

**Conditions**

- Enqueue repost after commit on the long queue with deduplication by this identifier and timeout 1500 seconds.
- Execute immediately without worker commits in tests and give transaction ownership to the worker otherwise.

**Steps**

1. Warn on an inactive scheduler but continue.
2. Persist Queued and the framework job reference derived from `repost_accounting_ledger`, double colon and document name.
3. Enqueue repost after commit on the long queue with deduplication by this identifier and timeout 1500 seconds.
4. Execute immediately without worker commits in tests and give transaction ownership to the worker otherwise.
5. Notify the user.

**Evidence** [repost_accounting_ledger.py L229–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L229-L239) `RepostAccountingLedger.start_repost`; [repost_accounting_ledger.py L242–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L242-L244) `_repost_job_id`; [repost_accounting_ledger.py L247–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L247-L264) `_enqueue_repost`

**Tests cited** `TestRepostAccountingLedger.test_09_status_lifecycle`, `TestRepostAccountingLedger.test_11_repost_job_is_tied_to_the_document`

---

<a id="e-acc-struct-242"></a>

### E-ACC-STRUCT-242 · Acquire all pending vouchers

`automation` · trigger `called-by:repost` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

Set `through_repost_accounting_ledger` and reload the request. Recheck preconditions before selecting pending rows. Exclude Reposted and Skipped from locking and execution, even on retry. Load and lock every remaining voucher in row order and retain by type and key. Set In Progress with the caller's commit choice only after all locks succeed.

**Conditions**

- Recheck preconditions before selecting pending rows.
- Set In Progress with the caller's commit choice only after all locks succeed.

**Steps**

1. Set `through_repost_accounting_ledger` and reload the request.
2. Recheck preconditions before selecting pending rows.
3. Exclude Reposted and Skipped from locking and execution, even on retry.
4. Load and lock every remaining voucher in row order and retain by type and key.
5. Set In Progress with the caller's commit choice only after all locks succeed.

**Refused when**

- If any load or lock fails, release previously acquired locks and propagate the failure.

**Porting notes**

- File locks require shared site storage across workers and can survive abrupt termination until expiration.

**Evidence** [repost_accounting_ledger.py L267–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L267-L284) `_lock_vouchers`; [repost_accounting_ledger.py L287–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L287-L308) `repost`; [repost_accounting_ledger.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L17-L17) `<module>`

**Tests cited** `TestRepostAccountingLedger.test_12_voucher_failures_are_isolated_and_retried`, `TestRepostAccountingLedger.test_14_period_closed_after_the_repost_was_started`, `TestRepostAccountingLedger.test_16_concurrent_repost_is_blocked_by_voucher_lock`

---

<a id="e-acc-struct-243"></a>

### E-ACC-STRUCT-243 · Isolate each voucher

`state` · trigger `called-by:repost` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

Publish progress before each pending voucher and establish a savepoint. For status 2 set Skipped with blank traceback and continue. Otherwise optionally purge prior rows then dispatch rebuilding. On exception roll back to the savepoint, store Failed with traceback and continue. On success store Reposted and clear traceback. Commit each outcome including skips only if the caller requested commits.

**Conditions**

- Publish progress before each pending voucher and establish a savepoint.
- Commit each outcome including skips only if the caller requested commits.

**Steps**

1. Publish progress before each pending voucher and establish a savepoint.
2. For status 2 set Skipped with blank traceback and continue.
3. Otherwise optionally purge prior rows then dispatch rebuilding.
4. On exception roll back to the savepoint, store Failed with traceback and continue.
5. On success store Reposted and clear traceback.
6. Commit each outcome including skips only if the caller requested commits.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` requests purging before rebuilding.

**Edge cases**

- Otherwise optionally purge prior rows then dispatch rebuilding.

**Formula**

Progress percent equals one-based pending position times 100 divided by pending count.

**Evidence** [repost_accounting_ledger.py L310–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L310-L340) `repost`

**Tests cited** `TestRepostAccountingLedger.test_12_voucher_failures_are_isolated_and_retried`, `TestRepostAccountingLedger.test_15_failed_repost_skips_cancelled_voucher`

---

<a id="e-acc-struct-244"></a>

### E-ACC-STRUCT-244 · Purge all voucher ledger history

`posting` · trigger `called-by:repost` · applies to Repost Accounting Ledger · confidence high

When `delete_cancelled_entries` is enabled, directly delete all matching general, payment and advance payment ledger entries by voucher type and key before dispatch. Even active rows match because there is no cancellation filter. With the flag off leave history for the reversal branch.

**Conditions**

- When `delete_cancelled_entries` is enabled, directly delete all matching general, payment and advance payment ledger entries by voucher type and key before dispatch.

**Steps**

1. When `delete_cancelled_entries` is enabled, directly delete all matching general, payment and advance payment ledger entries by voucher type and key before dispatch.
2. Even active rows match because there is no cancellation filter.
3. With the flag off leave history for the reversal branch.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` chooses deletion over cancellation.

**Edge cases**

- Even active rows match because there is no cancellation filter.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | All existing debit rows | All existing credit rows | Entire voucher in every currency | Physical deletion leaves no reversal rows. |
| payment | All voucher payment debits | All voucher payment credits | Includes advance rows | Physical deletion precedes rebuilding. |

**Evidence** [repost_accounting_ledger.py L327–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L327-L331) `repost`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L1878–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1878-L1880) `_delete_gl_entries`; [utils.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1883-L1888) `_delete_accounting_ledger_entries`

**Tests cited** `TestRepostAccountingLedger.test_03_deletion_flag_and_preview_function`, `TestRepostAccountingLedger.test_05_without_deletion_flag`

---

<a id="e-acc-struct-245"></a>

### E-ACC-STRUCT-245 · Finalize and log a run

`state` · trigger `called-by:repost` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

For an outer failure roll back the open transaction if owned, write a referenced error log and store the traceback and derived status, committing when requested, then propagate the exception. On ordinary completion set derived status with notification and clear `error_log` even if individual rows failed. Always release acquired voucher locks and commit when requested.

**Conditions**

- For an outer failure roll back the open transaction if owned, write a referenced error log and store the traceback and derived status, committing when requested, then propagate the exception.
- On ordinary completion set derived status with notification and clear `error_log` even if individual rows failed.
- Always release acquired voucher locks and commit when requested.

**Steps**

1. For an outer failure roll back the open transaction if owned, write a referenced error log and store the traceback and derived status, committing when requested, then propagate the exception.
2. On ordinary completion set derived status with notification and clear `error_log` even if individual rows failed.
3. Always release acquired voucher locks and commit when requested.

**Refused when**

- An outer processing exception stops the batch and is rethrown after recording the run failure.

**Evidence** [repost_accounting_ledger.py L342–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L342-L354) `repost`; [repost_accounting_ledger.py L369–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L369-L386) `_record_repost_failure`

**Tests cited** `TestRepostAccountingLedger.test_12_voucher_failures_are_isolated_and_retried`, `TestRepostAccountingLedger.test_13_status_of_a_run_that_could_not_finish`

---

<a id="e-acc-struct-246"></a>

### E-ACC-STRUCT-246 · Count finished vouchers

`calculation` · trigger `called-by:_derive_status` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

Count both Reposted and Skipped as handled across the full document. If every row is handled return Completed, including for an empty list. Otherwise return Failed for none or Partially Reposted for a positive subset.

**Conditions**

- If every row is handled return Completed, including for an empty list.

**Steps**

1. Count both Reposted and Skipped as handled across the full document.
2. If every row is handled return Completed, including for an empty list.
3. Otherwise return Failed for none or Partially Reposted for a positive subset.

**Edge cases**

- Otherwise return Failed for none or Partially Reposted for a positive subset.

**Formula**

Handled count equals reposted count plus skipped count.

**Evidence** [repost_accounting_ledger.py L357–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L357-L366) `_derive_status`; [repost_accounting_ledger.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L17-L17) `<module>`

**Tests cited** `TestRepostAccountingLedger.test_09_status_lifecycle`, `TestRepostAccountingLedger.test_12_voucher_failures_are_isolated_and_retried`, `TestRepostAccountingLedger.test_13_status_of_a_run_that_could_not_finish`, `TestRepostAccountingLedger.test_15_failed_repost_skips_cancelled_voucher`

---

<a id="e-acc-struct-247"></a>

### E-ACC-STRUCT-247 · Rebuild invoice ledgers

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

For sales and purchase invoices without deletion set in-memory status to 2 and invoke `make_gl_entries_on_cancel` with `from_repost` true. In both modes set status to 1 and force refresh the against income account for sales or expense account for purchases. Call the invoice's `make_gl_entries` without arguments.

**Conditions**

- For sales and purchase invoices without deletion set in-memory status to 2 and invoke `make_gl_entries_on_cancel` with `from_repost` true.
- Call the invoice's `make_gl_entries` without arguments.

**Steps**

1. For sales and purchase invoices without deletion set in-memory status to 2 and invoke `make_gl_entries_on_cancel` with `from_repost` true.
2. In both modes set status to 1 and force refresh the against income account for sales or expense account for purchases.
3. Call the invoice's `make_gl_entries` without arguments.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` suppresses the cancellation call.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Invoice controller debit accounts | Invoice controller credit accounts | The original invoice supplies posting amounts and currencies | Use the invoice cancellation handler unless already purged. |

**Evidence** [repost_accounting_ledger.py L389–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L389-L392) `_repost_vouchers`; [repost_accounting_ledger.py L403–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L403-L413) `_repost_invoices`

**Tests cited** `TestRepostAccountingLedger.test_03_deletion_flag_and_preview_function`, `TestRepostAccountingLedger.test_05_without_deletion_flag`

---

<a id="e-acc-struct-248"></a>

### E-ACC-STRUCT-248 · Rebuild receipt ledgers

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

For Purchase Receipt unless deletion was requested set in-memory status to 2 and call `make_gl_entries_on_cancel` with `from_repost` true. Set status to 1 in either case and invoke `make_gl_entries` with `from_repost` true.

**Conditions**

- For Purchase Receipt unless deletion was requested set in-memory status to 2 and call `make_gl_entries_on_cancel` with `from_repost` true.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` suppresses receipt reversal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Receipt controller debit accounts | Receipt controller credit accounts | Receipt controller calculates inventory postings | Cancel existing accounting entries unless purged. |

**Evidence** [repost_accounting_ledger.py L393–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L393-L395) `_repost_vouchers`; [repost_accounting_ledger.py L416–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L416-L422) `_repost_purchase_receipt`

**Tests cited** `TestRepostAccountingLedger.test_06_repost_purchase_receipt`

---

<a id="e-acc-struct-249"></a>

### E-ACC-STRUCT-249 · Rebuild payment and journal postings

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

For Payment Entry and Journal Entry call `make_gl_entries` with cancel set to 1 unless deletion was requested. Always follow with the same method without arguments. No document status assignment occurs in this branch.

**Conditions**

- For Payment Entry and Journal Entry call `make_gl_entries` with cancel set to 1 unless deletion was requested.
- Always follow with the same method without arguments.

**Steps**

1. For Payment Entry and Journal Entry call `make_gl_entries` with cancel set to 1 unless deletion was requested.
2. Always follow with the same method without arguments.
3. No document status assignment occurs in this branch.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` suppresses the cancellation call.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Source voucher debit accounts | Source voucher credit accounts | The original voucher supplies all amounts and currencies | Call the voucher in cancellation mode unless purged. |

**Evidence** [repost_accounting_ledger.py L396–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L396-L398) `_repost_vouchers`; [repost_accounting_ledger.py L425–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L425-L428) `_repost_pe_je`

**Tests cited** `TestRepostAccountingLedger.test_17_journal_entry_repost`, `TestRepostAccountingLedger.test_01_basic_functions`

---

<a id="e-acc-struct-250"></a>

### E-ACC-STRUCT-250 · Handle application extensions

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

For remaining types require membership in `repost_allowed_doctypes` and a callable `make_gl_entries`. Otherwise dispatch does nothing. Unless deletion was requested, inspect positional argument names and call with cancel set to 1 if supported or invoke general ledger reversal by voucher type and key otherwise. Then call the method with no arguments.

**Conditions**

- For remaining types require membership in `repost_allowed_doctypes` and a callable `make_gl_entries`.
- Unless deletion was requested, inspect positional argument names and call with cancel set to 1 if supported or invoke general ledger reversal by voucher type and key otherwise.

**Steps**

1. For remaining types require membership in `repost_allowed_doctypes` and a callable `make_gl_entries`.
2. Otherwise dispatch does nothing.
3. Unless deletion was requested, inspect positional argument names and call with cancel set to 1 if supported or invoke general ledger reversal by voucher type and key otherwise.
4. Then call the method with no arguments.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` skips reversal.

**Edge cases**

- Otherwise dispatch does nothing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Extension debit accounts | Extension credit accounts | Extension defines the posting map | Cancel through the extension when supported, otherwise reverse the voucher. |

**Evidence** [repost_accounting_ledger.py L399–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L399-L400) `_repost_vouchers`; [repost_accounting_ledger.py L431–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L431-L440) `_repost_allowed_hook_doctypes`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`

**Tests cited** `TestRepostAccountingLedger.test_18_hook_allowed_doctype_repost`

---

<a id="e-acc-struct-251"></a>

### E-ACC-STRUCT-251 · Search authorized repost types

`permission` · trigger `api:erpnext.accounts.doctype.repost_accounting_ledger.repost_accounting_ledger.get_repost_allowed_types` · applies to Repost Accounting Ledger · confidence high

Sanitize search parameters and require permission on Repost Accounting Ledger. If text is present, update the supplied filters with a contains pattern on `document_type`. Return distinct matching Repost Allowed Types as lists or an empty list. Pagination and the search field argument are unused.

**Conditions**

- Sanitize search parameters and require permission on Repost Accounting Ledger.
- If text is present, update the supplied filters with a contains pattern on `document_type`.

**Steps**

1. Sanitize search parameters and require permission on Repost Accounting Ledger.
2. If text is present, update the supplied filters with a contains pattern on `document_type`.
3. Return distinct matching Repost Allowed Types as lists or an empty list.
4. Pagination and the search field argument are unused.

**Refused when**

- Without repost document access the user cannot query this list.

**Evidence** [repost_accounting_ledger.py L518–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L518-L536) `get_repost_allowed_types`

---

<a id="e-acc-struct-252"></a>

### E-ACC-STRUCT-252 · Offer preview and restart controls

`state` · trigger `client` · applies to Repost Accounting Ledger · confidence high

Query configured types and, only with company selected, restrict numbers to submitted company documents. Offer restart for submitted requests except Completed and Cancelled, reloading after the call. All noncancelled forms offer a landscape preview when content is returned. Nonempty list statuses use exact filters and yellow for Queued, blue for In Progress, orange for Partially Reposted, green for Completed, red for Failed and gray otherwise.

**Conditions**

- Query configured types and, only with company selected, restrict numbers to submitted company documents.
- Offer restart for submitted requests except Completed and Cancelled, reloading after the call.
- All noncancelled forms offer a landscape preview when content is returned.

**Steps**

1. Query configured types and, only with company selected, restrict numbers to submitted company documents.
2. Offer restart for submitted requests except Completed and Cancelled, reloading after the call.
3. All noncancelled forms offer a landscape preview when content is returned.
4. Nonempty list statuses use exact filters and yellow for Queued, blue for In Progress, orange for Partially Reposted, green for Completed, red for Failed and gray otherwise.

**Evidence** [repost_accounting_ledger.js L4–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.js#L4-L71) `<module>`; [repost_accounting_ledger_list.js L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger_list.js#L1-L20) `<module>`

---

<a id="e-acc-struct-253"></a>

### E-ACC-STRUCT-253 · Select payment repost sources

`defaulting` · trigger `before_validate` · applies to Repost Payment Ledger, Repost Payment Ledger Items · confidence high

Initialize an empty working list. Unless `add_manually` is enabled replace `repost_vouchers` with a deep copy of submitted company vouchers posted on or after `posting_date`. Query only a supplied `voucher_type` or, when absent, Sales Invoice, Purchase Invoice, Payment Entry then Journal Entry. Collect type and key without sorting within a type. Manual mode retains the existing table.

**Conditions**

- Unless `add_manually` is enabled replace `repost_vouchers` with a deep copy of submitted company vouchers posted on or after `posting_date`.
- Query only a supplied `voucher_type` or, when absent, Sales Invoice, Purchase Invoice, Payment Entry then Journal Entry.
- Collect type and key without sorting within a type.

**Steps**

1. Initialize an empty working list.
2. Unless `add_manually` is enabled replace `repost_vouchers` with a deep copy of submitted company vouchers posted on or after `posting_date`.
3. Query only a supplied `voucher_type` or, when absent, Sales Invoice, Purchase Invoice, Payment Entry then Journal Entry.
4. Collect type and key without sorting within a type.
5. Manual mode retains the existing table.

**Evidence** [repost_payment_ledger.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L79-L81) `RepostPaymentLedger.__init__`; [repost_payment_ledger.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L83-L85) `RepostPaymentLedger.before_validate`; [repost_payment_ledger.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L87-L91) `RepostPaymentLedger.load_vouchers_based_on_filters`; [repost_payment_ledger.py L93–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L93-L111) `RepostPaymentLedger.get_vouchers`; [repost_payment_ledger.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L13-L13) `<module>`

---

<a id="e-acc-struct-254"></a>

### E-ACC-STRUCT-254 · Queue payment repost drafts

`state` · trigger `before_validate` · applies to Repost Payment Ledger · confidence high

After loading vouchers set `repost_status` to Queued for document status 0. Other document statuses preserve their current value.

**Conditions**

- After loading vouchers set `repost_status` to Queued for document status 0.

**Evidence** [repost_payment_ledger.py L113–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L113-L115) `RepostPaymentLedger.set_status`; [repost_payment_ledger.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L83-L85) `RepostPaymentLedger.before_validate`

---

<a id="e-acc-struct-255"></a>

### E-ACC-STRUCT-255 · Dispatch payment rebuilding

`automation` · trigger `api:erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger.execute_repost_payment_ledger` · applies to Repost Payment Ledger · confidence high

On submission invoke `execute_repost_payment_ledger` and announce background work. This POST endpoint requires submit permission and enqueues `start_payment_ledger_repost` asynchronously with a job name formed from `payment_ledger_repost_` and the request key. The dispatcher itself does not check processing status.

**Conditions**

- This POST endpoint requires submit permission and enqueues `start_payment_ledger_repost` asynchronously with a job name formed from `payment_ledger_repost_` and the request key.

**Steps**

1. On submission invoke `execute_repost_payment_ledger` and announce background work.
2. This POST endpoint requires submit permission and enqueues `start_payment_ledger_repost` asynchronously with a job name formed from `payment_ledger_repost_` and the request key.
3. The dispatcher itself does not check processing status.

**Refused when**

- A caller without submit permission cannot queue the request.

**Porting notes**

- No explicit deduplication or after-commit option is supplied.

**Evidence** [repost_payment_ledger.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L122-L135) `execute_repost_payment_ledger`; [repost_payment_ledger.py L117–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L117-L119) `RepostPaymentLedger.on_submit`

---

<a id="e-acc-struct-256"></a>

### E-ACC-STRUCT-256 · Run eligible payment requests

`permission` · trigger `api:erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger.start_payment_ledger_repost` · applies to Repost Payment Ledger, Repost Payment Ledger Items · confidence high

With no key return immediately. Otherwise load the request and check submit permission. Process only submitted requests whose `repost_status` is Queued or Failed. In table order load each source and call `build_gl_map` for Payment Entry or Journal Entry and `get_gl_entries` otherwise. Pass type, key and map to payment replacement. This loop does not recheck source submission.

**Conditions**

- Process only submitted requests whose `repost_status` is Queued or Failed.

**Steps**

1. With no key return immediately.
2. Otherwise load the request and check submit permission.
3. Process only submitted requests whose `repost_status` is Queued or Failed.
4. In table order load each source and call `build_gl_map` for Payment Entry or Journal Entry and `get_gl_entries` otherwise.
5. Pass type, key and map to payment replacement.
6. This loop does not recheck source submission.

**Refused when**

- A caller without submit permission cannot run the worker.

**Edge cases**

- With no key return immediately.
- Otherwise load the request and check submit permission.

**Evidence** [repost_payment_ledger.py L23–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L23-L41) `start_payment_ledger_repost`

---

<a id="e-acc-struct-257"></a>

### E-ACC-STRUCT-257 · Replace payment rows only

`posting` · trigger `called-by:start_payment_ledger_repost` · applies to Repost Payment Ledger · confidence high

Require a truthy voucher type, key and ledger map. Otherwise leave existing records intact. Directly delete every payment and advance payment row for that type and key. Generate new entries in noncancellation mode and submit each ignoring permissions with advance adjustment and repost flags off and outstanding updates enabled.

**Conditions**

- Require a truthy voucher type, key and ledger map.

**Steps**

1. Require a truthy voucher type, key and ledger map.
2. Otherwise leave existing records intact.
3. Directly delete every payment and advance payment row for that type and key.
4. Generate new entries in noncancellation mode and submit each ignoring permissions with advance adjustment and repost flags off and outstanding updates enabled.

**Edge cases**

- Otherwise leave existing records intact.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable and payable debit movements | Receivable and payable credit movements | Recompute using the original general ledger map | Existing records are deleted without cancellation rows. |

**Evidence** [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`

---

<a id="e-acc-struct-258"></a>

### E-ACC-STRUCT-258 · Derive signed payment amounts

`calculation` · trigger `called-by:repost_ple_for_voucher` · applies to Repost Payment Ledger · confidence high

Use only Receivable and Payable accounts belonging to companies in the supplied map. Calculate company and account amounts independently with no extra rounding. For each missing against type or number fall back independently to the source type or key. Copy company, posting and due dates, party and type, account and currency, project, centre, book, source detail and remarks plus dimension values. Set delinked from cancellation mode, which is off for replacement.

**Conditions**

- Use only Receivable and Payable accounts belonging to companies in the supplied map.

**Steps**

1. Use only Receivable and Payable accounts belonging to companies in the supplied map.
2. Calculate company and account amounts independently with no extra rounding.
3. For each missing against type or number fall back independently to the source type or key.
4. Copy company, posting and due dates, party and type, account and currency, project, centre, book, source detail and remarks plus dimension values.
5. Set delinked from cancellation mode, which is off for replacement.

**Formula**

Receivable equals debit less credit and Payable equals credit less debit in each currency. Cancellation negates both.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable increases and payable decreases | Receivable decreases and payable increases | Signed company and account amounts | Cancellation negates the amounts. |

**Evidence** [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L2163–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2235) `get_payment_ledger_entries`

---

<a id="e-acc-struct-259"></a>

### E-ACC-STRUCT-259 · Create an advance before its payment

`posting` · trigger `called-by:repost_ple_for_voucher` · applies to Repost Payment Ledger · confidence high

If `advance_voucher_no` is present, prepend an advance row referencing the advance type and key, with company, source type, number, detail, account currency and signed account amount. Choose Submit when both resolved against fields match the source, otherwise Adjustment. Only Employee Advance supplies company amount and transaction exchange rate, each assigned if nonnull. Without an advance append only the payment row.

**Conditions**

- If `advance_voucher_no` is present, prepend an advance row referencing the advance type and key, with company, source type, number, detail, account currency and signed account amount.
- Choose Submit when both resolved against fields match the source, otherwise Adjustment.
- Only Employee Advance supplies company amount and transaction exchange rate, each assigned if nonnull.
- Without an advance append only the payment row.

**Steps**

1. If `advance_voucher_no` is present, prepend an advance row referencing the advance type and key, with company, source type, number, detail, account currency and signed account amount.
2. Choose Submit when both resolved against fields match the source, otherwise Adjustment.
3. Only Employee Advance supplies company amount and transaction exchange rate, each assigned if nonnull.
4. Without an advance append only the payment row.

**Edge cases**

- Without an advance append only the payment row.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Advance debit movement | Advance credit movement | Signed account amount and optional employee advance base amount | The advance delink flag follows cancellation mode. |

**Evidence** [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L2237–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2237-L2258) `get_payment_ledger_entries`; [utils.py L2261–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2261-L2287) `get_advance_ledger_entry`

---

<a id="e-acc-struct-260"></a>

### E-ACC-STRUCT-260 · Finish or roll back payment reposting

`state` · trigger `called-by:start_payment_ledger_repost` · applies to Repost Payment Ledger · confidence high

For a submitted Queued or Failed request clear `repost_error_log` and mark Completed after the full loop, including an empty loop. On any exception roll back the transaction, store a contextual traceback if available and mark Failed without rethrowing. No intermediate running status or per-voucher commit is written.

**Conditions**

- For a submitted Queued or Failed request clear `repost_error_log` and mark Completed after the full loop, including an empty loop.
- On any exception roll back the transaction, store a contextual traceback if available and mark Failed without rethrowing.

**Steps**

1. For a submitted Queued or Failed request clear `repost_error_log` and mark Completed after the full loop, including an empty loop.
2. On any exception roll back the transaction, store a contextual traceback if available and mark Failed without rethrowing.
3. No intermediate running status or per-voucher commit is written.

**Porting notes**

- Contextual tracebacks can include sensitive local values.

**Evidence** [repost_payment_ledger.py L31–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L31-L53) `start_payment_ledger_repost`

---

<a id="e-acc-struct-261"></a>

### E-ACC-STRUCT-261 · Select and retry payment work

`state` · trigger `client` · applies to Repost Payment Ledger · confidence high

Limit header and row types to purchase and sales invoices, payment and journal entries. If company is set restrict number choices to submitted company records. On drafts allow table editing only in manual mode and explicitly refresh the writable grid then. Only submitted Queued or Failed forms offer background dispatch and immediate notification. List colours follow `repost_status` with orange, green and red for Queued, Completed and Failed respectively, but the filter targets status.

**Conditions**

- If company is set restrict number choices to submitted company records.
- On drafts allow table editing only in manual mode and explicitly refresh the writable grid then.
- Only submitted Queued or Failed forms offer background dispatch and immediate notification.

**Steps**

1. Limit header and row types to purchase and sales invoices, payment and journal entries.
2. If company is set restrict number choices to submitted company records.
3. On drafts allow table editing only in manual mode and explicitly refresh the writable grid then.
4. Only submitted Queued or Failed forms offer background dispatch and immediate notification.
5. List colours follow `repost_status` with orange, green and red for Queued, Completed and Failed respectively, but the filter targets status.

**Evidence** [repost_payment_ledger.js L4–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.js#L4-L68) `<module>`; [repost_payment_ledger_list.js L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger_list.js#L1-L12) `<module>`

---

<a id="e-acc-struct-262"></a>

### E-ACC-STRUCT-262 · Find unbalanced vouchers

`report` · trigger `report:Voucher-wise Balance` · applies to Ledger Health · confidence high

Validate date order when both bounds exist and require a company with select access permitted by any applicable Company restrictions. Filter uncancelled company ledger entries by optional exact voucher type and inclusive posting date bounds. Group by voucher type and number. Return those keys and sums of company debit and credit only when unequal, without a tolerance.

**Conditions**

- Validate date order when both bounds exist and require a company with select access permitted by any applicable Company restrictions.
- Return those keys and sums of company debit and credit only when unequal, without a tolerance.

**Steps**

1. Validate date order when both bounds exist and require a company with select access permitted by any applicable Company restrictions.
2. Filter uncancelled company ledger entries by optional exact voucher type and inclusive posting date bounds.
3. Group by voucher type and number.
4. Return those keys and sums of company debit and credit only when unequal, without a tolerance.

**Refused when**

- An inverted date range requires correcting date order.
- Missing company prompts selection.
- Insufficient company access denies report visibility.

**Formula**

Mismatch means the sum of debit differs from the sum of credit.

**Evidence** [ledger_health.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L18-L18) `<module>`; [utils.py L2832–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2832-L2836) `run_ledger_health_checks`; [voucher_wise_balance.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L12-L21) `execute`; [voucher_wise_balance.py L24–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L24-L54) `get_columns`; [voucher_wise_balance.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L57-L71) `get_data`; [voucher_wise_balance.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.py#L74-L82) `apply_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`

**Tests cited** `TestLedgerHealth.test_debit_credit_mismatch`

---

<a id="e-acc-struct-263"></a>

### E-ACC-STRUCT-263 · Calculate comparable party balances

`report` · trigger `report:General and Payment Ledger Comparison` · applies to Ledger Health · confidence high

Use company Receivable and Payable accounts unless an account list replaces them, classifying each selected nonreceivable as payable. Filter both ledgers by company, selected accounts and optional voucher number, inclusive period bounds, party type and party. Use uncancelled general rows and linked payment rows. Group each by company, account, voucher type and key, party type and party, against type and key. For blank or null general against fields substitute the corresponding voucher field independently.

**Conditions**

- Use company Receivable and Payable accounts unless an account list replaces them, classifying each selected nonreceivable as payable.

**Steps**

1. Use company Receivable and Payable accounts unless an account list replaces them, classifying each selected nonreceivable as payable.
2. Filter both ledgers by company, selected accounts and optional voucher number, inclusive period bounds, party type and party.
3. Use uncancelled general rows and linked payment rows.
4. Group each by company, account, voucher type and key, party type and party, against type and key.
5. For blank or null general against fields substitute the corresponding voucher field independently.

**Refused when**

- With both dates present, a start after the end is rejected.

**Formula**

In each currency general balance is summed debit less summed credit for receivables and the reverse for payables. Payment balance sums amount and `amount_in_account_currency` independently.

**Evidence** [ledger_health.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L19-L19) `<module>`; [utils.py L2838–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2838-L2844) `run_ledger_health_checks`; [general_and_payment_ledger_comparison.py L25–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L25-L46) `General_Payment_Ledger_Comparison.get_accounts`; [general_and_payment_ledger_comparison.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L48-L59) `General_Payment_Ledger_Comparison.generate_filters`; [general_and_payment_ledger_comparison.py L61–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L61-L127) `General_Payment_Ledger_Comparison.get_gle`; [general_and_payment_ledger_comparison.py L130–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L130-L182) `General_Payment_Ledger_Comparison.get_ple`; [general_and_payment_ledger_comparison.py L419–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L419-L427) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestLedgerHealth.test_gl_and_pl_mismatch`, `TestLedgerHealth.test_gl_and_pl_mismatch_in_account_currency`

---

<a id="e-acc-struct-264"></a>

### E-ACC-STRUCT-264 · Detect ledger differences after reconciliation

`report` · trigger `report:General and Payment Ledger Comparison` · applies to Ledger Health · confidence high

When a payment key is absent in general balances but the same first six components with the source voucher as its own against reference exist there, fold it into that self-reference. Retain the first amounts and round subsequent pairwise additions to 9 places. Compare complete tuples by set difference in both directions, keyed by the first eight components. Missing general sides default to zero and absent payment sides remain unset. Retain only readable party types and visible party names. Return keys and both ledger balances in company and account currency with account currency looked up for display.

**Conditions**

- When a payment key is absent in general balances but the same first six components with the source voucher as its own against reference exist there, fold it into that self-reference.
- Retain only readable party types and visible party names.

**Steps**

1. When a payment key is absent in general balances but the same first six components with the source voucher as its own against reference exist there, fold it into that self-reference.
2. Retain the first amounts and round subsequent pairwise additions to 9 places.
3. Compare complete tuples by set difference in both directions, keyed by the first eight components.
4. Missing general sides default to zero and absent payment sides remain unset.
5. Retain only readable party types and visible party names.
6. Return keys and both ledger balances in company and account currency with account currency looked up for display.

**Formula**

A row differs when either amount or the key differs after allocation folding.

**Evidence** [ledger_health.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L19-L19) `<module>`; [general_and_payment_ledger_comparison.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L12-L12) `<module>`; [general_and_payment_ledger_comparison.py L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L184-L208) `General_Payment_Ledger_Comparison.compare`; [general_and_payment_ledger_comparison.py L210–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L210-L227) `General_Payment_Ledger_Comparison.fold_reconciled_allocations`; [general_and_payment_ledger_comparison.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L229-L233) `General_Payment_Ledger_Comparison.remove_restricted_parties`; [general_and_payment_ledger_comparison.py L235–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L235-L246) `General_Payment_Ledger_Comparison.get_permitted_parties`; [general_and_payment_ledger_comparison.py L248–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L248-L258) `General_Payment_Ledger_Comparison.get_account_currencies`; [general_and_payment_ledger_comparison.py L260–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L260-L282) `General_Payment_Ledger_Comparison.generate_data`; [general_and_payment_ledger_comparison.py L284–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L284-L404) `General_Payment_Ledger_Comparison.get_columns`

**Tests cited** `TestLedgerHealth.test_gl_and_pl_mismatch`, `TestLedgerHealth.test_gl_and_pl_mismatch_in_account_currency`

---

<a id="e-acc-struct-265"></a>

### E-ACC-STRUCT-265 · Inherit parent company restrictions

`permission` · trigger `permission` · applies to Process Period Closing Voucher · confidence high

When allowed companies are restricted, exclude processes whose `parent_pcv` links to a voucher with a populated company outside the permitted set. Apply the rule to list queries and individual access. On write, submit or cancel of a named existing process also check the stored link. Empty links, missing companies and unrestricted lists pass this check.

**Conditions**

- When allowed companies are restricted, exclude processes whose `parent_pcv` links to a voucher with a populated company outside the permitted set.

**Steps**

1. When allowed companies are restricted, exclude processes whose `parent_pcv` links to a voucher with a populated company outside the permitted set.
2. Apply the rule to list queries and individual access.
3. On write, submit or cancel of a named existing process also check the stored link.
4. Empty links, missing companies and unrestricted lists pass this check.

**Refused when**

- An out-of-scope linked company denies access even when the proposed link would be permitted.

**Evidence** [process_period_closing_voucher.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L37-L37) `<module>`; [hooks.py L365–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L365-L365) `<module>`; [hooks.py L386–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L386-L386) `<module>`; [linked_company_permission.py L41–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L41-L47) `<module>`; [linked_company_permission.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L60) `get_permission_query_conditions`; [linked_company_permission.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L75) `has_permission`; [linked_company_permission.py L78–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L78-L92) `get_linked_documents`; [linked_company_permission.py L95–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L95-L97) `is_other_company`; [linked_company_permission.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L100-L110) `get_link_criterion`

---

<a id="e-acc-struct-266"></a>

### E-ACC-STRUCT-266 · Carry journal book references

`integration` · trigger `on_submit` · applies to Finance Book · confidence high

A submitted Journal Entry with a finance book must carry that book key on every associated general ledger row in the tested scenario. Dashboard navigation uses `finance_book` on journal entries and asset value adjustments and `default_finance_book` on assets and companies.

**Conditions**

- A submitted Journal Entry with a finance book must carry that book key on every associated general ledger row in the tested scenario.

**Evidence** [finance_book.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.py#L17-L17) `<module>`; [finance_book_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book_dashboard.py#L4-L13) `get_data`; [test_finance_book.py L12–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/test_finance_book.py#L12-L31) `TestFinanceBook.test_finance_book`

**Tests cited** `TestFinanceBook.test_finance_book`

---

<a id="e-acc-struct-267"></a>

### E-ACC-STRUCT-267 · Account identity and lifecycle

`data-model` · trigger `metadata` · applies to Account · confidence high

The Account definition describes a nested tree. It has no submission flag. The definition enables copying, import, change tracking. The default sort uses `creation` in ascending order.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L1–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L1-L35) `<module>`; [account.json L208–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L208-L219) `<module>`; [account.json L318–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L318-L324) `<module>`

---

<a id="e-acc-struct-268"></a>

### E-ACC-STRUCT-268 · Account · account_name, account_number, is_group, company

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `account_name` is a required Data field. The field `account_name` is excluded from copies. `account_number` is an optional Data field. `is_group` is an optional Check field and defaults to `0`. `company` is a required Link field linked to `Company`. The field `company` is set only once, configured to remember the last choice. Fetch `company` from `parent_account.company` only when empty.

**Conditions**

- `account_name` is a required Data field.
- `company` is a required Link field linked to `Company`.
- The field `company` is set only once, configured to remember the last choice.
- Fetch `company` from `parent_account.company` only when empty.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L46–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L46-L84) `<module>`

**Tests cited** `TestAccount.test_company_of_account_cannot_be_changed`

---

<a id="e-acc-struct-269"></a>

### E-ACC-STRUCT-269 · Account · root_type, report_type, account_currency, parent_account

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `root_type` is an optional Select field with choices in this order — blank, `Asset`, `Liability`, `Income`, `Expense`, `Equity`. The field `root_type` is read-only. `report_type` is an optional Select field with choices in this order — blank, `Balance Sheet`, `Profit and Loss`. The field `report_type` is read-only. `account_currency` is an optional Link field linked to `Currency`. Show `account_currency` when the group flag is zero. `parent_account` is a required Link field linked to `Account`. The field `parent_account` is indexed for search, exempt from user permission filtering.

**Conditions**

- Show `account_currency` when the group flag is zero.
- `parent_account` is a required Link field linked to `Account`.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L85–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L85-L125) `<module>`

---

<a id="e-acc-struct-270"></a>

### E-ACC-STRUCT-270 · Account · account_type, tax_rate, freeze_account, balance_must_be

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `account_type` is an optional Select field with choices in this order — blank, `Accumulated Depreciation`, `Asset Received But Not Billed`, `Bank`, `Cash`, `Chargeable`, `Capital Work in Progress`, `Cost of Goods Sold`, `Current Asset`, `Current Liability`, `Depreciation`, `Direct Expense`, `Direct Income`, `Equity`, `Expense Account`, `Expenses Included In Asset Valuation`, `Expenses Included In Valuation`, `Fixed Asset`, `Income Account`, `Indirect Expense`, `Indirect Income`, `Liability`, `Payable`, `Receivable`, `Round Off`, `Round Off for Opening`, `Stock`, `Stock Adjustment`, `Stock Received But Not Billed`, `Service Received But Not Billed`, `Tax`, `Temporary`. The field `account_type` is indexed for search. `tax_rate` is an optional Float field. `freeze_account` is an optional Select field with choices in this order — `No`, `Yes`. `balance_must_be` is an optional Select field with choices in this order — blank, `Debit`, `Credit`.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L126–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L126-L161) `<module>`

---

<a id="e-acc-struct-271"></a>

### E-ACC-STRUCT-271 · Account · lft, rgt, old_parent, include_in_gross

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `lft` is an optional Int field. The field `lft` is read-only, hidden, excluded from printing, indexed for search. `rgt` is an optional Int field. The field `rgt` is read-only, hidden, excluded from printing, indexed for search. `old_parent` is an optional Data field. The field `old_parent` is read-only, hidden, excluded from printing. `include_in_gross` is an optional Check field and defaults to `0`. Show `include_in_gross` when the report is Profit and Loss and the record is a ledger.

**Conditions**

- Show `include_in_gross` when the report is Profit and Loss and the record is a ledger.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L162–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L162-L194) `<module>`

---

<a id="e-acc-struct-272"></a>

### E-ACC-STRUCT-272 · Account · disabled, account_category

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `disabled` is an optional Check field and defaults to `0`. `account_category` is an optional Link field linked to `Account Category`.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L195-L207) `<module>`

---

<a id="e-acc-struct-273"></a>

### E-ACC-STRUCT-273 · Account role grants

`permission` · trigger `permission` · applies to Account · confidence high

For Account the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, import, print, read, report, share, write to Accounts User, Accounts Manager. The definition grants email, print, read, report to Auditor, Sales User, Purchase User. The definition grants select to HR User, HR Manager, Delivery Manager, Delivery User, Maintenance Manager, Maintenance User, Manufacturing Manager, Manufacturing User, Purchase Master Manager, Quality Manager, Sales Master Manager, Stock Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L219–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L219-L324) `<module>`

---

<a id="e-acc-struct-274"></a>

### E-ACC-STRUCT-274 · Account Category identity and lifecycle

`data-model` · trigger `metadata` · applies to Account Category · confidence high

The Account Category definition describes a standalone document. It has no submission flag. The declared naming field is `account_category_name`. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [account_category.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L13-L25) `<module>`; [account_category.json L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L1-L15) `<module>`; [account_category.json L42–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L42-L58) `<module>`; [account_category.json L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L87-L93) `<module>`

---

<a id="e-acc-struct-275"></a>

### E-ACC-STRUCT-275 · Account Category · account_category_name, description, root_type

`data-model` · trigger `metadata` · applies to Account Category · confidence high

On Account Category, `account_category_name` is a required Data field. The field `account_category_name` is unique. `description` is an optional Small Text field. `root_type` is an optional Select field with choices in this order — blank, `Asset`, `Liability`, `Income`, `Expense`, `Equity`.

**Conditions**

- `account_category_name` is a required Data field.

**Evidence** [account_category.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L13-L25) `<module>`; [account_category.json L16–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L16-L41) `<module>`

---

<a id="e-acc-struct-276"></a>

### E-ACC-STRUCT-276 · Account Category role grants

`permission` · trigger `permission` · applies to Account Category · confidence high

For Account Category the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to Accounts User, Accounts Manager. The definition grants read to Auditor.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [account_category.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L13-L25) `<module>`; [account_category.json L58–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L58-L93) `<module>`

---

<a id="e-acc-struct-277"></a>

### E-ACC-STRUCT-277 · Account Closing Balance identity and lifecycle

`data-model` · trigger `metadata` · applies to Account Closing Balance · confidence high

The Account Closing Balance definition describes a standalone document. It has no submission flag. The default sort uses `creation` in descending order.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L1–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L1-L26) `<module>`; [account_closing_balance.json L149–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L149-L158) `<module>`; [account_closing_balance.json L180–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L180-L186) `<module>`

---

<a id="e-acc-struct-278"></a>

### E-ACC-STRUCT-278 · Account Closing Balance · closing_date, account, cost_center, debit

`data-model` · trigger `metadata` · applies to Account Closing Balance · confidence high

On Account Closing Balance, `closing_date` is an optional Date field. The field `closing_date` is indexed for search. `account` is an optional Link field linked to `Account`. The field `account` is indexed for search. `cost_center` is an optional Link field linked to `Cost Center`. `debit` is an optional Currency field using the linked company’s `default_currency`.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L27–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L27-L66) `<module>`

---

<a id="e-acc-struct-279"></a>

### E-ACC-STRUCT-279 · Account Closing Balance · credit, account_currency, debit_in_account_currency, credit_in_account_currency

`data-model` · trigger `metadata` · applies to Account Closing Balance · confidence high

On Account Closing Balance, `credit` is an optional Currency field using the linked company’s `default_currency`. `account_currency` is an optional Link field linked to `Currency`. `debit_in_account_currency` is an optional Currency field using `account_currency`. `credit_in_account_currency` is an optional Currency field using `account_currency`.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L67–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L67-L92) `<module>`

---

<a id="e-acc-struct-280"></a>

### E-ACC-STRUCT-280 · Account Closing Balance · project, company, finance_book, period_closing_voucher

`data-model` · trigger `metadata` · applies to Account Closing Balance · confidence high

On Account Closing Balance, `project` is an optional Link field linked to `Project`. `company` is an optional Link field linked to `Company`. The field `company` is indexed for search. `finance_book` is an optional Link field linked to `Finance Book`. `period_closing_voucher` is an optional Link field linked to `Period Closing Voucher`. The field `period_closing_voucher` is indexed for search.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L93–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L93-L124) `<module>`

---

<a id="e-acc-struct-281"></a>

### E-ACC-STRUCT-281 · Account Closing Balance · is_period_closing_voucher_entry, debit_in_reporting_currency, credit_in_reporting_currency, reporting_currency_exchange_rate

`data-model` · trigger `metadata` · applies to Account Closing Balance · confidence high

On Account Closing Balance, `is_period_closing_voucher_entry` is an optional Check field and defaults to `0`. `debit_in_reporting_currency` is an optional Currency field using the linked company’s `reporting_currency`. `credit_in_reporting_currency` is an optional Currency field using the linked company’s `reporting_currency`. `reporting_currency_exchange_rate` is an optional Float field with precision 9.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L125–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L125-L148) `<module>`

---

<a id="e-acc-struct-282"></a>

### E-ACC-STRUCT-282 · Account Closing Balance role grants

`permission` · trigger `permission` · applies to Account Closing Balance · confidence high

For Account Closing Balance the following grants apply at the base permission level unless otherwise specified. The definition grants email, export, print, read, report to Accounts User, Accounts Manager. The definition grants export, read, report to Auditor.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L158–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L158-L186) `<module>`

---

<a id="e-acc-struct-283"></a>

### E-ACC-STRUCT-283 · Accounting Dimension identity and lifecycle

`data-model` · trigger `metadata` · applies to Accounting Dimension · confidence high

The Accounting Dimension definition describes a standalone document. It has no submission flag. The declared naming field is `label`. The definition enables change tracking. The default sort uses `creation` in ascending order.

**Evidence** [accounting_dimension.py L21–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L21-L39) `<module>`; [accounting_dimension.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.json#L1-L16) `<module>`; [accounting_dimension.json L53–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.json#L53-L61) `<module>`; [accounting_dimension.json L94–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.json#L94-L100) `<module>`

---

<a id="e-acc-struct-284"></a>

### E-ACC-STRUCT-284 · Accounting Dimension · label, fieldname, document_type, disabled

`data-model` · trigger `metadata` · applies to Accounting Dimension · confidence high

On Accounting Dimension, `label` is an optional Data field. The field `label` is unique. `fieldname` is an optional Data field. The field `fieldname` is hidden. `document_type` is a required Link field linked to `DocType`. The field `document_type` is indexed for search. Lock `document_type` when the document is no longer local. `disabled` is an optional Check field and defaults to `0`. The field `disabled` is read-only, hidden.

**Conditions**

- `document_type` is a required Link field linked to `DocType`.
- Lock `document_type` when the document is no longer local.

**Evidence** [accounting_dimension.py L21–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L21-L39) `<module>`; [accounting_dimension.json L17–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.json#L17-L46) `<module>`

---

<a id="e-acc-struct-285"></a>

### E-ACC-STRUCT-285 · Accounting Dimension · dimension_defaults

`data-model` · trigger `metadata` · applies to Accounting Dimension · confidence high

On Accounting Dimension, `dimension_defaults` is an optional Table field linked to `Accounting Dimension Detail`.

**Evidence** [accounting_dimension.py L21–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L21-L39) `<module>`; [accounting_dimension.json L47–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.json#L47-L52) `<module>`

---

<a id="e-acc-struct-286"></a>

### E-ACC-STRUCT-286 · Accounting Dimension role grants

`permission` · trigger `permission` · applies to Accounting Dimension · confidence high

For Accounting Dimension the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to System Manager, Accounts Manager. The definition grants email, export, print, read, report, share to Accounts User.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [accounting_dimension.py L21–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L21-L39) `<module>`; [accounting_dimension.json L61–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.json#L61-L100) `<module>`

---

<a id="e-acc-struct-287"></a>

### E-ACC-STRUCT-287 · Accounting Dimension Detail identity and lifecycle

`data-model` · trigger `metadata` · applies to Accounting Dimension Detail · confidence high

The Accounting Dimension Detail definition describes a child table. It has no submission flag. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [accounting_dimension_detail.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.py#L9-L28) `<module>`; [accounting_dimension_detail.json L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.json#L1-L17) `<module>`; [accounting_dimension_detail.json L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.json#L75-L83) `<module>`; [accounting_dimension_detail.json L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.json#L83-L88) `<module>`

---

<a id="e-acc-struct-288"></a>

### E-ACC-STRUCT-288 · Accounting Dimension Detail · company, reference_document, default_dimension, mandatory_for_bs

`data-model` · trigger `metadata` · applies to Accounting Dimension Detail · confidence high

On Accounting Dimension Detail, `company` is an optional Link field linked to `Company`. `reference_document` is an optional Link field linked to `DocType`. The field `reference_document` is read-only, hidden. `default_dimension` is an optional Dynamic Link field whose target type comes from `reference_document`. `mandatory_for_bs` is an optional Check field and defaults to `0`.

**Evidence** [accounting_dimension_detail.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.py#L9-L28) `<module>`; [accounting_dimension_detail.json L18–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.json#L18-L49) `<module>`

---

<a id="e-acc-struct-289"></a>

### E-ACC-STRUCT-289 · Accounting Dimension Detail · mandatory_for_pl, automatically_post_balancing_accounting_entry, offsetting_account

`data-model` · trigger `metadata` · applies to Accounting Dimension Detail · confidence high

On Accounting Dimension Detail, `mandatory_for_pl` is an optional Check field and defaults to `0`. `automatically_post_balancing_accounting_entry` is an optional Check field and defaults to `0`. `offsetting_account` is an optional Link field linked to `Account`. Require `offsetting_account` when automatic balancing is selected.

**Conditions**

- Require `offsetting_account` when automatic balancing is selected.

**Evidence** [accounting_dimension_detail.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.py#L9-L28) `<module>`; [accounting_dimension_detail.json L50–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.json#L50-L70) `<module>`

---

<a id="e-acc-struct-290"></a>

### E-ACC-STRUCT-290 · Accounting Dimension Detail child permissions

`permission` · trigger `permission` · applies to Accounting Dimension Detail · confidence high

The Accounting Dimension Detail child definition lists no independent role grants. Its permission table is empty.

**Evidence** [accounting_dimension_detail.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.py#L9-L28) `<module>`; [accounting_dimension_detail.json L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.json#L83-L88) `<module>`

---

<a id="e-acc-struct-291"></a>

### E-ACC-STRUCT-291 · Accounting Dimension Filter identity and lifecycle

`data-model` · trigger `metadata` · applies to Accounting Dimension Filter · confidence high

The Accounting Dimension Filter definition describes a standalone document. It has no submission flag. The naming pattern is `{accounting_dimension}-{#####}`. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L1–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L1-L24) `<module>`; [accounting_dimension_filter.json L103–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L103-L113) `<module>`; [accounting_dimension_filter.json L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L148-L154) `<module>`

---

<a id="e-acc-struct-292"></a>

### E-ACC-STRUCT-292 · Accounting Dimension Filter · accounting_dimension, allow_or_restrict, accounts, dimensions

`data-model` · trigger `metadata` · applies to Accounting Dimension Filter · confidence high

On Accounting Dimension Filter, `accounting_dimension` is a required Select field with choices in this order — blank, `Cost Center`, `Project`. `allow_or_restrict` is a required Select field with choices in this order — `Allow`, `Restrict`. Show `allow_or_restrict` when value restriction is selected. `accounts` is a required Table field linked to `Applicable On Account`. `dimensions` is an optional Table field linked to `Allowed Dimension`. Show `dimensions` when both a dimension and value restriction are selected. Require `dimensions` when value restriction is selected.

**Conditions**

- `accounting_dimension` is a required Select field with choices in this order — blank, `Cost Center`, `Project`.
- `allow_or_restrict` is a required Select field with choices in this order — `Allow`, `Restrict`.
- Show `allow_or_restrict` when value restriction is selected.
- `accounts` is a required Table field linked to `Applicable On Account`.
- Show `dimensions` when both a dimension and value restriction are selected.
- Require `dimensions` when value restriction is selected.

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L25–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L25-L68) `<module>`

---

<a id="e-acc-struct-293"></a>

### E-ACC-STRUCT-293 · Accounting Dimension Filter · disabled, company, dimension_filter_help, apply_restriction_on_values

`data-model` · trigger `metadata` · applies to Accounting Dimension Filter · confidence high

On Accounting Dimension Filter, `disabled` is an optional Check field and defaults to `0`. `company` is a required Link field linked to `Company`. `dimension_filter_help` is an optional HTML field. `apply_restriction_on_values` is an optional Check field and defaults to `1`.

**Conditions**

- `company` is a required Link field linked to `Company`.

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L69–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L69-L96) `<module>`

---

<a id="e-acc-struct-294"></a>

### E-ACC-STRUCT-294 · Accounting Dimension Filter · fieldname

`data-model` · trigger `metadata` · applies to Accounting Dimension Filter · confidence high

On Accounting Dimension Filter, `fieldname` is an optional Data field. The field `fieldname` is hidden.

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L97-L102) `<module>`

---

<a id="e-acc-struct-295"></a>

### E-ACC-STRUCT-295 · Accounting Dimension Filter role grants

`permission` · trigger `permission` · applies to Accounting Dimension Filter · confidence high

For Accounting Dimension Filter the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to System Manager, Accounts Manager. The definition grants email, export, print, read, report, share to Accounts User.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L113–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L113-L154) `<module>`

---

<a id="e-acc-struct-296"></a>

### E-ACC-STRUCT-296 · Accounting Period identity and lifecycle

`data-model` · trigger `metadata` · applies to Accounting Period · confidence high

The Accounting Period definition describes a standalone document. It has no submission flag. The declared naming field is `period_name`. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [accounting_period.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L19-L37) `<module>`; [accounting_period.json L1–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L1-L21) `<module>`; [accounting_period.json L81–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L81-L90) `<module>`; [accounting_period.json L127–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L127-L133) `<module>`

---

<a id="e-acc-struct-297"></a>

### E-ACC-STRUCT-297 · Accounting Period · period_name, start_date, end_date, company

`data-model` · trigger `metadata` · applies to Accounting Period · confidence high

On Accounting Period, `period_name` is a required Data field. The field `period_name` is unique. `start_date` is a required Date field. `end_date` is a required Date field. `company` is a required Link field linked to `Company`.

**Conditions**

- `period_name` is a required Data field.
- `start_date` is a required Date field.
- `end_date` is a required Date field.
- `company` is a required Link field linked to `Company`.

**Evidence** [accounting_period.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L19-L37) `<module>`; [accounting_period.json L22–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L22-L54) `<module>`

---

<a id="e-acc-struct-298"></a>

### E-ACC-STRUCT-298 · Accounting Period · disabled, closed_documents, exempted_role

`data-model` · trigger `metadata` · applies to Accounting Period · confidence high

On Accounting Period, `disabled` is an optional Check field and defaults to `0`. `closed_documents` is a required Table field linked to `Closed Document`. `exempted_role` is an optional Link field linked to `Role`. Limit `exempted_role` to enabled roles.

**Conditions**

- `closed_documents` is a required Table field linked to `Closed Document`.
- Limit `exempted_role` to enabled roles.

**Evidence** [accounting_period.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L19-L37) `<module>`; [accounting_period.json L55–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L55-L80) `<module>`

---

<a id="e-acc-struct-299"></a>

### E-ACC-STRUCT-299 · Accounting Period role grants

`permission` · trigger `permission` · applies to Accounting Period · confidence high

For Accounting Period the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to System Manager, Accounts Manager, Accounts User.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [accounting_period.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L19-L37) `<module>`; [accounting_period.json L90–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L90-L133) `<module>`

---

<a id="e-acc-struct-300"></a>

### E-ACC-STRUCT-300 · Accounts Settings identity and lifecycle

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The Accounts Settings definition describes a singleton. It has no submission flag. The definition enables change tracking. The default sort uses `creation` in ascending order.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L1–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L1-L123) `<module>`; [accounts_settings.json L795–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L795-L807) `<module>`; [accounts_settings.json L830–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L830-L836) `<module>`

---

<a id="e-acc-struct-301"></a>

### E-ACC-STRUCT-301 · Accounts Settings · determine_address_tax_category_from, credit_controller, check_supplier_invoice_uniqueness, make_payment_via_journal_entry

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `determine_address_tax_category_from` is an optional Select field with choices in this order — `Billing Address`, `Shipping Address` and defaults to `Billing Address`. `credit_controller` is an optional Link field linked to `Role`. `check_supplier_invoice_uniqueness` is an optional Check field and defaults to `0`. `make_payment_via_journal_entry` is an optional Check field and defaults to `0`. The field `make_payment_via_journal_entry` is hidden.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L124–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L152) `<module>`

---

<a id="e-acc-struct-302"></a>

### E-ACC-STRUCT-302 · Accounts Settings · unlink_payment_on_cancellation_of_invoice, unlink_advance_payment_on_cancelation_of_order, book_asset_depreciation_entry_automatically, add_taxes_from_item_tax_template

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `unlink_payment_on_cancellation_of_invoice` is an optional Check field and defaults to `1`. `unlink_advance_payment_on_cancelation_of_order` is an optional Check field and defaults to `1`. `book_asset_depreciation_entry_automatically` is an optional Check field and defaults to `1`. `add_taxes_from_item_tax_template` is an optional Check field and defaults to `1`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L153–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L153-L178) `<module>`

---

<a id="e-acc-struct-303"></a>

### E-ACC-STRUCT-303 · Accounts Settings · show_inclusive_tax_in_print, show_payment_schedule_in_print, allow_stale, stale_days

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `show_inclusive_tax_in_print` is an optional Check field and defaults to `0`. `show_payment_schedule_in_print` is an optional Check field and defaults to `0`. `allow_stale` is an optional Check field and defaults to `1`. `stale_days` is an optional Int field and defaults to `1`. Show `stale_days` when stale rates are disallowed.

**Conditions**

- Show `stale_days` when stale rates are disallowed.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L184–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L184-L216) `<module>`

---

<a id="e-acc-struct-304"></a>

### E-ACC-STRUCT-304 · Accounts Settings · automatically_fetch_payment_terms, over_billing_allowance, automatically_process_deferred_accounting_entry, book_deferred_entries_via_journal_entry

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `automatically_fetch_payment_terms` is an optional Check field and defaults to `0`. `over_billing_allowance` is an optional Currency field. The field `over_billing_allowance` is restricted to nonnegative values. `automatically_process_deferred_accounting_entry` is an optional Check field and defaults to `1`. `book_deferred_entries_via_journal_entry` is an optional Check field and defaults to `0`.

**Conditions**

- The field `over_billing_allowance` is restricted to nonnegative values.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L217–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L252) `<module>`

---

<a id="e-acc-struct-305"></a>

### E-ACC-STRUCT-305 · Accounts Settings · submit_journal_entries, book_deferred_entries_based_on, delete_linked_ledger_entries, role_allowed_to_over_bill

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `submit_journal_entries` is an optional Check field and defaults to `0`. Show `submit_journal_entries` when deferred entries use journals. `book_deferred_entries_based_on` is an optional Select field with choices in this order — `Days`, `Months` and defaults to `Days`. `delete_linked_ledger_entries` is an optional Check field and defaults to `0`. `role_allowed_to_over_bill` is an optional Link field linked to `Role`. Show `role_allowed_to_over_bill` when the overbilling allowance is positive.

**Conditions**

- Show `submit_journal_entries` when deferred entries use journals.
- Show `role_allowed_to_over_bill` when the overbilling allowance is positive.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L253–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L253-L282) `<module>`

---

<a id="e-acc-struct-306"></a>

### E-ACC-STRUCT-306 · Accounts Settings · enable_overdue_billing_threshold, role_allowed_to_bypass_overdue_billing, enable_common_party_accounting, allow_multi_currency_invoices_against_single_party_account

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `enable_overdue_billing_threshold` is an optional Check field and defaults to `0`. `role_allowed_to_bypass_overdue_billing` is an optional Link field linked to `Role`. Show `role_allowed_to_bypass_overdue_billing` when the overdue threshold is enabled. `enable_common_party_accounting` is an optional Check field and defaults to `0`. `allow_multi_currency_invoices_against_single_party_account` is an optional Check field and defaults to `0`.

**Conditions**

- Show `role_allowed_to_bypass_overdue_billing` when the overdue threshold is enabled.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L283–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L283-L379) `<module>`

---

<a id="e-acc-struct-307"></a>

### E-ACC-STRUCT-307 · Accounts Settings · show_balance_in_coa, book_tax_discount_loss, merge_similar_account_heads, auto_reconcile_payments

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `show_balance_in_coa` is an optional Check field and defaults to `1`. `book_tax_discount_loss` is an optional Check field and defaults to `0`. `merge_similar_account_heads` is an optional Check field and defaults to `0`. `auto_reconcile_payments` is an optional Check field and defaults to `0`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L385–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L385-L420) `<module>`

---

<a id="e-acc-struct-308"></a>

### E-ACC-STRUCT-308 · Accounts Settings · show_taxes_as_table_in_print, enable_party_matching, enable_fuzzy_matching, ignore_account_closing_balance

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `show_taxes_as_table_in_print` is an optional Check field and defaults to `0`. `enable_party_matching` is an optional Check field and defaults to `0`. `enable_fuzzy_matching` is an optional Check field and defaults to `0`. Show `enable_fuzzy_matching` when `enable_party_matching` is populated or enabled. `ignore_account_closing_balance` is an optional Check field and defaults to `0`.

**Conditions**

- Show `enable_fuzzy_matching` when `enable_party_matching` is populated or enabled.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L421–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L421-L448) `<module>`

---

<a id="e-acc-struct-309"></a>

### E-ACC-STRUCT-309 · Accounts Settings · round_row_wise_tax, general_ledger_remarks_length, receivable_payable_remarks_length, enable_immutable_ledger

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `round_row_wise_tax` is an optional Check field and defaults to `0`. `general_ledger_remarks_length` is an optional Int field and defaults to `0`. `receivable_payable_remarks_length` is an optional Int field and defaults to `0`. `enable_immutable_ledger` is an optional Check field and defaults to `0`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L449–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L449-L490) `<module>`

---

<a id="e-acc-struct-310"></a>

### E-ACC-STRUCT-310 · Accounts Settings · calculate_depr_using_total_days, create_pr_in_draft_status, auto_reconciliation_job_trigger, reconciliation_queue_size

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `calculate_depr_using_total_days` is an optional Check field and defaults to `0`. `create_pr_in_draft_status` is an optional Check field and defaults to `1`. `auto_reconciliation_job_trigger` is an optional Int field and defaults to `15`. `reconciliation_queue_size` is an optional Int field and defaults to `5`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L495–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L495-L530) `<module>`

---

<a id="e-acc-struct-311"></a>

### E-ACC-STRUCT-311 · Accounts Settings · ignore_is_opening_check_for_reporting, exchange_gain_loss_posting_date, receivable_payable_fetch_method, maintain_same_internal_transaction_rate

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `ignore_is_opening_check_for_reporting` is an optional Check field and defaults to `0`. `exchange_gain_loss_posting_date` is an optional Select field with choices in this order — `Invoice`, `Payment`, `Reconciliation Date` and defaults to `Payment`. `receivable_payable_fetch_method` is an optional Select field with choices in this order — `Buffered Cursor`, `UnBuffered Cursor` and defaults to `Buffered Cursor`. `maintain_same_internal_transaction_rate` is an optional Check field and defaults to `0`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L531–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L531-L568) `<module>`

---

<a id="e-acc-struct-312"></a>

### E-ACC-STRUCT-312 · Accounts Settings · maintain_same_rate_action, role_to_override_stop_action, confirm_before_resetting_posting_date, allow_pegged_currencies_exchange_rates

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `maintain_same_rate_action` is an optional Select field with choices in this order — `Stop`, `Warn` and defaults to `Stop`. Show `maintain_same_rate_action` when `maintain_same_internal_transaction_rate` is populated or enabled. Require `maintain_same_rate_action` when `maintain_same_internal_transaction_rate` is populated or enabled. `role_to_override_stop_action` is an optional Link field linked to `Role`. Show `role_to_override_stop_action` when internal rate matching is enabled and the action is Stop. `confirm_before_resetting_posting_date` is an optional Check field and defaults to `1`. `allow_pegged_currencies_exchange_rates` is an optional Check field and defaults to `0`.

**Conditions**

- Show `maintain_same_rate_action` when `maintain_same_internal_transaction_rate` is populated or enabled.
- Require `maintain_same_rate_action` when `maintain_same_internal_transaction_rate` is populated or enabled.
- Show `role_to_override_stop_action` when internal rate matching is enabled and the action is Stop.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L569–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L569-L608) `<module>`

---

<a id="e-acc-struct-313"></a>

### E-ACC-STRUCT-313 · Accounts Settings · add_taxes_from_taxes_and_charges_template, fetch_valuation_rate_for_internal_transaction, use_legacy_budget_controller, use_legacy_controller_for_pcv

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `add_taxes_from_taxes_and_charges_template` is an optional Check field and defaults to `0`. `fetch_valuation_rate_for_internal_transaction` is an optional Check field and defaults to `0`. `use_legacy_budget_controller` is an optional Check field and defaults to `0`. `use_legacy_controller_for_pcv` is an optional Check field and defaults to `1`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L609–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L609-L638) `<module>`

---

<a id="e-acc-struct-314"></a>

### E-ACC-STRUCT-314 · Accounts Settings · pcv_job_timeout, role_to_notify_on_depreciation_failure, default_ageing_range, enable_discounts_and_margin

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `pcv_job_timeout` is an optional Int field and defaults to `3600`. Show `pcv_job_timeout` when the legacy period closing controller is disabled. `role_to_notify_on_depreciation_failure` is an optional Link field linked to `Role`. `default_ageing_range` is an optional Data field and defaults to `30, 60, 90, 120`. `enable_discounts_and_margin` is an optional Check field and defaults to `0`.

**Conditions**

- Show `pcv_job_timeout` when the legacy period closing controller is disabled.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L639–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L639-L695) `<module>`

---

<a id="e-acc-struct-315"></a>

### E-ACC-STRUCT-315 · Accounts Settings · enable_loyalty_point_program, enable_accounting_dimensions, enable_subscription, fetch_payment_schedule_in_payment_request

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `enable_loyalty_point_program` is an optional Check field and defaults to `0`. `enable_accounting_dimensions` is an optional Check field and defaults to `0`. `enable_subscription` is an optional Check field and defaults to `1`. `fetch_payment_schedule_in_payment_request` is an optional Check field and defaults to `1`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L706–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L706-L736) `<module>`

---

<a id="e-acc-struct-316"></a>

### E-ACC-STRUCT-316 · Accounts Settings · transfer_match_days, automatically_run_rules_on_unreconciled_transactions, repost_allowed_types, transaction_naming_html

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `transfer_match_days` is an optional Int field and defaults to `3`. The field `transfer_match_days` is restricted to nonnegative values. `automatically_run_rules_on_unreconciled_transactions` is an optional Check field and defaults to `1`. `repost_allowed_types` is an optional Table field linked to `Repost Allowed Types`. `transaction_naming_html` is an optional HTML field.

**Conditions**

- The field `transfer_match_days` is restricted to nonnegative values.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L737–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L737-L771) `<module>`

---

<a id="e-acc-struct-317"></a>

### E-ACC-STRUCT-317 · Accounts Settings · book_stock_expense_gl_entries, disable_include_dimensions

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `book_stock_expense_gl_entries` is an optional Check field and defaults to `0`. `disable_include_dimensions` is an optional Check field and defaults to `0`.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L782–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L794) `<module>`

---

<a id="e-acc-struct-318"></a>

### E-ACC-STRUCT-318 · Accounts Settings role grants

`permission` · trigger `permission` · applies to Accounts Settings · confidence high

For Accounts Settings the following grants apply at the base permission level unless otherwise specified. The definition grants create, email, print, read, share, write to Accounts Manager. The definition grants read to Sales User, Purchase User, Accounts User.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L807–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L807-L836) `<module>`

---

<a id="e-acc-struct-319"></a>

### E-ACC-STRUCT-319 · Allowed Dimension identity and lifecycle

`data-model` · trigger `metadata` · applies to Allowed Dimension · confidence high

The Allowed Dimension definition describes a child table. It has no submission flag. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [allowed_dimension.py L9–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.py#L9-L23) `<module>`; [allowed_dimension.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.json#L1-L11) `<module>`; [allowed_dimension.json L25–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.json#L25-L34) `<module>`; [allowed_dimension.json L34–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.json#L34-L40) `<module>`

---

<a id="e-acc-struct-320"></a>

### E-ACC-STRUCT-320 · Allowed Dimension · accounting_dimension, dimension_value

`data-model` · trigger `metadata` · applies to Allowed Dimension · confidence high

On Allowed Dimension, `accounting_dimension` is an optional Link field linked to `DocType`. The field `accounting_dimension` is read-only. `dimension_value` is an optional Dynamic Link field whose target type comes from `accounting_dimension`.

**Evidence** [allowed_dimension.py L9–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.py#L9-L23) `<module>`; [allowed_dimension.json L12–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.json#L12-L24) `<module>`

---

<a id="e-acc-struct-321"></a>

### E-ACC-STRUCT-321 · Allowed Dimension child permissions

`permission` · trigger `permission` · applies to Allowed Dimension · confidence high

The Allowed Dimension child definition lists no independent role grants. Its permission table is empty.

**Evidence** [allowed_dimension.py L9–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.py#L9-L23) `<module>`; [allowed_dimension.json L34–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_dimension/allowed_dimension.json#L34-L40) `<module>`

---

<a id="e-acc-struct-322"></a>

### E-ACC-STRUCT-322 · Chart of Accounts Importer identity and lifecycle

`data-model` · trigger `metadata` · applies to Chart of Accounts Importer · confidence high

The Chart of Accounts Importer definition describes a singleton. It has no submission flag. The definition enables copying, read-only presentation. The default sort uses `creation` in descending order.

**Evidence** [chart_of_accounts_importer.py L26–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L26-L37) `<module>`; [chart_of_accounts_importer.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L1-L18) `<module>`; [chart_of_accounts_importer.json L49–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L49-L60) `<module>`; [chart_of_accounts_importer.json L68–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L68-L74) `<module>`

---

<a id="e-acc-struct-323"></a>

### E-ACC-STRUCT-323 · Chart of Accounts Importer · company, import_file, chart_tree, download_template

`data-model` · trigger `metadata` · applies to Chart of Accounts Importer · confidence high

On Chart of Accounts Importer, `company` is an optional Link field linked to `Company`. `import_file` is an optional Attach field. Show `import_file` when `company` is populated or enabled. `chart_tree` is an optional HTML field. `download_template` is an optional Button field. Show `download_template` when `company` is populated or enabled.

**Conditions**

- Show `import_file` when `company` is populated or enabled.
- Show `download_template` when `company` is populated or enabled.

**Evidence** [chart_of_accounts_importer.py L26–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L26-L37) `<module>`; [chart_of_accounts_importer.json L19–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L19-L48) `<module>`

---

<a id="e-acc-struct-324"></a>

### E-ACC-STRUCT-324 · Chart of Accounts Importer role grants

`permission` · trigger `permission` · applies to Chart of Accounts Importer · confidence high

For Chart of Accounts Importer the following grants apply at the base permission level unless otherwise specified. The definition grants create, read, share, write to Accounts Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [chart_of_accounts_importer.py L26–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L26-L37) `<module>`; [chart_of_accounts_importer.json L60–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L60-L74) `<module>`

---

<a id="e-acc-struct-325"></a>

### E-ACC-STRUCT-325 · Closed Document identity and lifecycle

`data-model` · trigger `metadata` · applies to Closed Document · confidence high

The Closed Document definition describes a child table. It has no submission flag. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [closed_document.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.py#L8-L22) `<module>`; [closed_document.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.json#L1-L11) `<module>`; [closed_document.json L27–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.json#L27-L35) `<module>`; [closed_document.json L35–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.json#L35-L41) `<module>`

---

<a id="e-acc-struct-326"></a>

### E-ACC-STRUCT-326 · Closed Document · document_type, closed

`data-model` · trigger `metadata` · applies to Closed Document · confidence high

On Closed Document, `document_type` is a required Link field linked to `DocType`. `closed` is an optional Check field and defaults to `0`.

**Conditions**

- `document_type` is a required Link field linked to `DocType`.

**Evidence** [closed_document.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.py#L8-L22) `<module>`; [closed_document.json L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.json#L12-L26) `<module>`

---

<a id="e-acc-struct-327"></a>

### E-ACC-STRUCT-327 · Closed Document child permissions

`permission` · trigger `permission` · applies to Closed Document · confidence high

The Closed Document child definition lists no independent role grants. Its permission table is empty.

**Evidence** [closed_document.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.py#L8-L22) `<module>`; [closed_document.json L35–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/closed_document/closed_document.json#L35-L41) `<module>`

---

<a id="e-acc-struct-328"></a>

### E-ACC-STRUCT-328 · Cost Center identity and lifecycle

`data-model` · trigger `metadata` · applies to Cost Center · confidence high

The Cost Center definition describes a nested tree. It has no submission flag. The definition enables copying, import. The default sort uses `creation` in ascending order.

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L1-L25) `<module>`; [cost_center.json L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L127-L138) `<module>`; [cost_center.json L237–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L237-L243) `<module>`

---

<a id="e-acc-struct-329"></a>

### E-ACC-STRUCT-329 · Cost Center · cost_center_name, cost_center_number, parent_cost_center, company

`data-model` · trigger `metadata` · applies to Cost Center · confidence high

On Cost Center, `cost_center_name` is a required Data field. The field `cost_center_name` is excluded from copies. `cost_center_number` is an optional Data field. Lock `cost_center_number` when the document is no longer local. `parent_cost_center` is a required Link field linked to `Cost Center`. The field `parent_cost_center` is exempt from user permission filtering. `company` is a required Link field linked to `Company`. The field `company` is configured to remember the last choice.

**Conditions**

- `cost_center_name` is a required Data field.
- Lock `cost_center_number` when the document is no longer local.
- `parent_cost_center` is a required Link field linked to `Cost Center`.
- `company` is a required Link field linked to `Company`.

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L30–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L30-L71) `<module>`

---

<a id="e-acc-struct-330"></a>

### E-ACC-STRUCT-330 · Cost Center · is_group, lft, rgt, old_parent

`data-model` · trigger `metadata` · applies to Cost Center · confidence high

On Cost Center, `is_group` is an optional Check field and defaults to `0`. `lft` is an optional Int field. The field `lft` is hidden, excluded from copies, excluded from printing, excluded from reports, indexed for search. `rgt` is an optional Int field. The field `rgt` is hidden, excluded from copies, excluded from printing, excluded from reports, indexed for search. `old_parent` is an optional Link field linked to `Cost Center`. The field `old_parent` is hidden, excluded from copies, excluded from printing, excluded from reports, exempt from user permission filtering.

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L77–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L77-L120) `<module>`

---

<a id="e-acc-struct-331"></a>

### E-ACC-STRUCT-331 · Cost Center · disabled

`data-model` · trigger `metadata` · applies to Cost Center · confidence high

On Cost Center, `disabled` is an optional Check field and defaults to `0`.

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L121–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L121-L126) `<module>`

---

<a id="e-acc-struct-332"></a>

### E-ACC-STRUCT-332 · Cost Center role grants

`permission` · trigger `permission` · applies to Cost Center · confidence high

For Cost Center the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, print, read, report, share, write to Accounts Manager. The definition grants export, read, report to Auditor. The definition grants email, print, read, report to Accounts User. The definition grants read to Sales User, Purchase User. The definition grants email, export, print, report, select, share to Employee. The definition grants select to HR User, HR Manager, Delivery Manager, Delivery User, Maintenance Manager, Maintenance User, Manufacturing Manager, Manufacturing User, Projects Manager, Projects User, Purchase Master Manager, Quality Manager, Sales Master Manager, Stock Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L138–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L138-L243) `<module>`

---

<a id="e-acc-struct-333"></a>

### E-ACC-STRUCT-333 · Cost Center Allocation identity and lifecycle

`data-model` · trigger `metadata` · applies to Cost Center Allocation · confidence high

The Cost Center Allocation definition describes a standalone document. It supports submission. The naming pattern is `CC-ALLOC-.#####`. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [cost_center_allocation.py L36–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L36-L54) `<module>`; [cost_center_allocation.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L1-L20) `<module>`; [cost_center_allocation.json L69–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L69-L80) `<module>`; [cost_center_allocation.json L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L124-L130) `<module>`

---

<a id="e-acc-struct-334"></a>

### E-ACC-STRUCT-334 · Cost Center Allocation · main_cost_center, valid_from, company, allocation_percentages

`data-model` · trigger `metadata` · applies to Cost Center Allocation · confidence high

On Cost Center Allocation, `main_cost_center` is a required Link field linked to `Cost Center`. `valid_from` is a required Date field and defaults to `Today`. `company` is a required Link field linked to `Company`. Fetch `company` from `main_cost_center.company`. `allocation_percentages` is a required Table field linked to `Cost Center Allocation Percentage`.

**Conditions**

- `main_cost_center` is a required Link field linked to `Cost Center`.
- `valid_from` is a required Date field and defaults to `Today`.
- `company` is a required Link field linked to `Company`.
- `allocation_percentages` is a required Table field linked to `Cost Center Allocation Percentage`.

**Evidence** [cost_center_allocation.py L36–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L36-L54) `<module>`; [cost_center_allocation.json L21–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L21-L59) `<module>`

---

<a id="e-acc-struct-335"></a>

### E-ACC-STRUCT-335 · Cost Center Allocation · amended_from

`data-model` · trigger `metadata` · applies to Cost Center Allocation · confidence high

On Cost Center Allocation, `amended_from` is an optional Link field linked to `Cost Center Allocation`. The field `amended_from` is read-only, excluded from copies, excluded from printing.

**Evidence** [cost_center_allocation.py L36–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L36-L54) `<module>`; [cost_center_allocation.json L60–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L60-L68) `<module>`

---

<a id="e-acc-struct-336"></a>

### E-ACC-STRUCT-336 · Cost Center Allocation role grants

`permission` · trigger `permission` · applies to Cost Center Allocation · confidence high

For Cost Center Allocation the following grants apply at the base permission level unless otherwise specified. The definition grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write to System Manager, Accounts Manager, Accounts User.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [cost_center_allocation.py L36–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L36-L54) `<module>`; [cost_center_allocation.json L80–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L80-L130) `<module>`

---

<a id="e-acc-struct-337"></a>

### E-ACC-STRUCT-337 · Cost Center Allocation Percentage identity and lifecycle

`data-model` · trigger `metadata` · applies to Cost Center Allocation Percentage · confidence high

The Cost Center Allocation Percentage definition describes a child table. It has no submission flag. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [cost_center_allocation_percentage.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.py#L8-L22) `<module>`; [cost_center_allocation_percentage.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.json#L1-L12) `<module>`; [cost_center_allocation_percentage.json L28–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.json#L28-L37) `<module>`; [cost_center_allocation_percentage.json L37–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.json#L37-L41) `<module>`

---

<a id="e-acc-struct-338"></a>

### E-ACC-STRUCT-338 · Cost Center Allocation Percentage · cost_center, percentage

`data-model` · trigger `metadata` · applies to Cost Center Allocation Percentage · confidence high

On Cost Center Allocation Percentage, `cost_center` is a required Link field linked to `Cost Center`. `percentage` is a required Percent field.

**Conditions**

- `cost_center` is a required Link field linked to `Cost Center`.
- `percentage` is a required Percent field.

**Evidence** [cost_center_allocation_percentage.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.py#L8-L22) `<module>`; [cost_center_allocation_percentage.json L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.json#L13-L27) `<module>`

---

<a id="e-acc-struct-339"></a>

### E-ACC-STRUCT-339 · Cost Center Allocation Percentage child permissions

`permission` · trigger `permission` · applies to Cost Center Allocation Percentage · confidence high

The Cost Center Allocation Percentage child definition lists no independent role grants. Its permission table is empty.

**Evidence** [cost_center_allocation_percentage.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.py#L8-L22) `<module>`; [cost_center_allocation_percentage.json L37–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation_percentage/cost_center_allocation_percentage.json#L37-L41) `<module>`

---

<a id="e-acc-struct-340"></a>

### E-ACC-STRUCT-340 · Finance Book identity and lifecycle

`data-model` · trigger `metadata` · applies to Finance Book · confidence high

The Finance Book definition describes a standalone document. It has no submission flag. The declared naming field is `finance_book_name`. The definition enables import, change tracking. The default sort uses `creation` in descending order.

**Evidence** [finance_book.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.py#L8-L18) `<module>`; [finance_book.json L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L1-L15) `<module>`; [finance_book.json L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L22-L30) `<module>`; [finance_book.json L75–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L75-L81) `<module>`

---

<a id="e-acc-struct-341"></a>

### E-ACC-STRUCT-341 · Finance Book · finance_book_name

`data-model` · trigger `metadata` · applies to Finance Book · confidence high

On Finance Book, `finance_book_name` is an optional Data field. The field `finance_book_name` is unique.

**Evidence** [finance_book.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.py#L8-L18) `<module>`; [finance_book.json L16–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L16-L21) `<module>`

---

<a id="e-acc-struct-342"></a>

### E-ACC-STRUCT-342 · Finance Book role grants

`permission` · trigger `permission` · applies to Finance Book · confidence high

For Finance Book the following grants apply at the base permission level unless otherwise specified. The definition grants email, export, print, read, report, share to Accounts User, Auditor. The definition grants create, delete, email, export, print, read, report, share, write to Accounts Manager. The definition grants select to HR Manager, Manufacturing Manager, Quality Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [finance_book.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.py#L8-L18) `<module>`; [finance_book.json L30–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L30-L81) `<module>`

---

<a id="e-acc-struct-343"></a>

### E-ACC-STRUCT-343 · Fiscal Year identity and lifecycle

`data-model` · trigger `metadata` · applies to Fiscal Year · confidence high

The Fiscal Year definition describes a standalone document. It has no submission flag. The declared naming field is `year`. The definition enables import. The default sort uses `name` in descending order.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L1-L20) `<module>`; [fiscal_year.json L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L82-L92) `<module>`; [fiscal_year.json L139–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L139-L145) `<module>`

---

<a id="e-acc-struct-344"></a>

### E-ACC-STRUCT-344 · Fiscal Year · year, disabled, year_start_date, year_end_date

`data-model` · trigger `metadata` · applies to Fiscal Year · confidence high

On Fiscal Year, `year` is a required Data field. The field `year` is unique. `disabled` is an optional Check field and defaults to `0`. `year_start_date` is a required Date field. The field `year_start_date` is set only once, excluded from copies. `year_end_date` is a required Date field. The field `year_end_date` is set only once, excluded from copies.

**Conditions**

- `year` is a required Data field.
- `year_start_date` is a required Date field.
- The field `year_start_date` is set only once, excluded from copies.
- `year_end_date` is a required Date field.
- The field `year_end_date` is set only once, excluded from copies.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L21–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L21-L57) `<module>`

---

<a id="e-acc-struct-345"></a>

### E-ACC-STRUCT-345 · Fiscal Year · companies, auto_created, is_short_year

`data-model` · trigger `metadata` · applies to Fiscal Year · confidence high

On Fiscal Year, `companies` is an optional Table field linked to `Fiscal Year Company`. `auto_created` is an optional Check field and defaults to `0`. The field `auto_created` is read-only, hidden, excluded from copies, excluded from printing. `is_short_year` is an optional Check field and defaults to `0`. The field `is_short_year` is set only once.

**Conditions**

- The field `is_short_year` is set only once.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L58–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L58-L81) `<module>`

---

<a id="e-acc-struct-346"></a>

### E-ACC-STRUCT-346 · Fiscal Year role grants

`permission` · trigger `permission` · applies to Fiscal Year · confidence high

For Fiscal Year the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, print, read, report, share, write to System Manager. The definition grants read to Sales User, Purchase User, Accounts User, Stock User, Employee, Accounts Manager, Stock Manager, Auditor. The definition grants select to Sales Master Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L92–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L92-L145) `<module>`

---

<a id="e-acc-struct-347"></a>

### E-ACC-STRUCT-347 · Fiscal Year Company identity and lifecycle

`data-model` · trigger `metadata` · applies to Fiscal Year Company · confidence high

The Fiscal Year Company definition describes a child table. It has no submission flag. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [fiscal_year_company.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.py#L8-L21) `<module>`; [fiscal_year_company.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.json#L1-L11) `<module>`; [fiscal_year_company.json L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.json#L21-L30) `<module>`; [fiscal_year_company.json L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.json#L30-L36) `<module>`

---

<a id="e-acc-struct-348"></a>

### E-ACC-STRUCT-348 · Fiscal Year Company · company

`data-model` · trigger `metadata` · applies to Fiscal Year Company · confidence high

On Fiscal Year Company, `company` is a required Link field linked to `Company`. The field `company` is exempt from user permission filtering.

**Conditions**

- `company` is a required Link field linked to `Company`.

**Evidence** [fiscal_year_company.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.py#L8-L21) `<module>`; [fiscal_year_company.json L12–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.json#L12-L20) `<module>`

---

<a id="e-acc-struct-349"></a>

### E-ACC-STRUCT-349 · Fiscal Year Company child permissions

`permission` · trigger `permission` · applies to Fiscal Year Company · confidence high

The Fiscal Year Company child definition lists no independent role grants. Its permission table is empty.

**Evidence** [fiscal_year_company.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.py#L8-L21) `<module>`; [fiscal_year_company.json L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year_company/fiscal_year_company.json#L30-L36) `<module>`

---

<a id="e-acc-struct-350"></a>

### E-ACC-STRUCT-350 · Ledger Health identity and lifecycle

`data-model` · trigger `metadata` · applies to Ledger Health · confidence high

The Ledger Health definition describes a standalone document. It has no submission flag. Keys increment automatically. The definition enables read-only presentation. The default sort uses `modified` in descending order.

**Evidence** [ledger_health.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L8-L23) `<module>`; [ledger_health.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L1-L14) `<module>`; [ledger_health.json L42–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L42-L53) `<module>`; [ledger_health.json L65–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L65-L71) `<module>`

---

<a id="e-acc-struct-351"></a>

### E-ACC-STRUCT-351 · Ledger Health · voucher_type, voucher_no, debit_credit_mismatch, checked_on

`data-model` · trigger `metadata` · applies to Ledger Health · confidence high

On Ledger Health, `voucher_type` is an optional Data field. `voucher_no` is an optional Data field. `debit_credit_mismatch` is an optional Check field and defaults to `0`. `checked_on` is an optional Datetime field.

**Evidence** [ledger_health.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L8-L23) `<module>`; [ledger_health.json L15–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L15-L35) `<module>`

---

<a id="e-acc-struct-352"></a>

### E-ACC-STRUCT-352 · Ledger Health · general_and_payment_ledger_mismatch

`data-model` · trigger `metadata` · applies to Ledger Health · confidence high

On Ledger Health, `general_and_payment_ledger_mismatch` is an optional Check field and defaults to `0`.

**Evidence** [ledger_health.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L8-L23) `<module>`; [ledger_health.json L36–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L36-L41) `<module>`

---

<a id="e-acc-struct-353"></a>

### E-ACC-STRUCT-353 · Ledger Health role grants

`permission` · trigger `permission` · applies to Ledger Health · confidence high

For Ledger Health the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to System Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [ledger_health.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L8-L23) `<module>`; [ledger_health.json L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L53-L71) `<module>`

---

<a id="e-acc-struct-354"></a>

### E-ACC-STRUCT-354 · Ledger Health Monitor identity and lifecycle

`data-model` · trigger `metadata` · applies to Ledger Health Monitor · confidence high

The Ledger Health Monitor definition describes a singleton. It has no submission flag. The definition enables renaming, change tracking. The default sort uses `modified` in descending order.

**Evidence** [ledger_health_monitor.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.py#L8-L26) `<module>`; [ledger_health_monitor.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L1-L16) `<module>`; [ledger_health_monitor.json L58–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L58-L69) `<module>`; [ledger_health_monitor.json L99–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L99-L105) `<module>`

---

<a id="e-acc-struct-355"></a>

### E-ACC-STRUCT-355 · Ledger Health Monitor · enable_health_monitor, debit_credit_mismatch, general_and_payment_ledger_mismatch, monitor_for_last_x_days

`data-model` · trigger `metadata` · applies to Ledger Health Monitor · confidence high

On Ledger Health Monitor, `enable_health_monitor` is an optional Check field and defaults to `0`. `debit_credit_mismatch` is an optional Check field and defaults to `0`. `general_and_payment_ledger_mismatch` is an optional Check field and defaults to `0`. `monitor_for_last_x_days` is a required Int field and defaults to `60`.

**Conditions**

- `monitor_for_last_x_days` is a required Int field and defaults to `60`.

**Evidence** [ledger_health_monitor.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.py#L8-L26) `<module>`; [ledger_health_monitor.json L17–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L17-L47) `<module>`

---

<a id="e-acc-struct-356"></a>

### E-ACC-STRUCT-356 · Ledger Health Monitor · companies

`data-model` · trigger `metadata` · applies to Ledger Health Monitor · confidence high

On Ledger Health Monitor, `companies` is an optional Table field linked to `Ledger Health Monitor Company`.

**Evidence** [ledger_health_monitor.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.py#L8-L26) `<module>`; [ledger_health_monitor.json L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L53-L57) `<module>`

---

<a id="e-acc-struct-357"></a>

### E-ACC-STRUCT-357 · Ledger Health Monitor role grants

`permission` · trigger `permission` · applies to Ledger Health Monitor · confidence high

For Ledger Health Monitor the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, print, read, share, write to System Manager, Accounts Manager, Accounts User.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [ledger_health_monitor.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.py#L8-L26) `<module>`; [ledger_health_monitor.json L69–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L69-L105) `<module>`

---

<a id="e-acc-struct-358"></a>

### E-ACC-STRUCT-358 · Ledger Health Monitor Company identity and lifecycle

`data-model` · trigger `metadata` · applies to Ledger Health Monitor Company · confidence high

The Ledger Health Monitor Company definition describes a child table. It has no submission flag. The definition enables renaming. The default sort uses `modified` in descending order.

**Evidence** [ledger_health_monitor_company.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.py#L8-L21) `<module>`; [ledger_health_monitor_company.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.json#L1-L11) `<module>`; [ledger_health_monitor_company.json L19–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.json#L19-L28) `<module>`; [ledger_health_monitor_company.json L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.json#L28-L32) `<module>`

---

<a id="e-acc-struct-359"></a>

### E-ACC-STRUCT-359 · Ledger Health Monitor Company · company

`data-model` · trigger `metadata` · applies to Ledger Health Monitor Company · confidence high

On Ledger Health Monitor Company, `company` is an optional Link field linked to `Company`.

**Evidence** [ledger_health_monitor_company.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.py#L8-L21) `<module>`; [ledger_health_monitor_company.json L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.json#L12-L18) `<module>`

---

<a id="e-acc-struct-360"></a>

### E-ACC-STRUCT-360 · Ledger Health Monitor Company child permissions

`permission` · trigger `permission` · applies to Ledger Health Monitor Company · confidence high

The Ledger Health Monitor Company child definition lists no independent role grants. Its permission table is empty.

**Evidence** [ledger_health_monitor_company.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.py#L8-L21) `<module>`; [ledger_health_monitor_company.json L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor_company/ledger_health_monitor_company.json#L28-L32) `<module>`

---
