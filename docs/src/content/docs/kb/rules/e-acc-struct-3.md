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

The worker reloads the request and reruns the closed period and deferred accounting checks on all its rows, including rows already done. It then selects the rows whose status is neither Reposted nor Skipped, and before changing anything loads and locks every one of those vouchers in row order. Only when all are locked is the request set to In Progress, committed if the worker owns the transaction. If any load or lock fails, the locks already taken are released and the whole run fails ([E-ACC-STRUCT-245](/kb/rules/e-acc-struct-3/#e-acc-struct-245)).

**Refused when**

- A voucher cannot be loaded, or is already locked by another process.
- The precondition checks refuse the request ([E-ACC-STRUCT-235](/kb/rules/e-acc-struct-2/#e-acc-struct-235) and [E-ACC-STRUCT-236](/kb/rules/e-acc-struct-2/#e-acc-struct-236)).

**Edge cases**

- The worker does not itself recheck the request's document status or status field.
- A retry can be refused by a period closed since the first run, even if the only offending vouchers were already reposted.

**Porting notes**

- Locks are lock files in the site directory: they do not serialize hosts that do not share it, and a killed worker leaves them until they expire after 3 hours.

**Evidence** [repost_accounting_ledger.py L267–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L267-L284) `_lock_vouchers`; [repost_accounting_ledger.py L287–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L287-L308) `repost`; [repost_accounting_ledger.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L17-L17) `<module>`; [document.py L2244–2264](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2244-L2264) `Document.lock`; [document.py L275–275](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L275) `<module>`

**Tests cited** `TestRepostAccountingLedger.test_12_voucher_failures_are_isolated_and_retried`, `TestRepostAccountingLedger.test_14_period_closed_after_the_repost_was_started`, `TestRepostAccountingLedger.test_16_concurrent_repost_is_blocked_by_voucher_lock`

---

<a id="e-acc-struct-243"></a>

### E-ACC-STRUCT-243 · Isolate each voucher

`state` · trigger `called-by:repost` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

The worker handles the pending vouchers one at a time. Before each it publishes progress (position in the pending list times 100, divided by the number pending) and opens a savepoint. A cancelled voucher (document status 2) is recorded as Skipped with an empty traceback. Otherwise the old ledger rows are deleted if the request asks for it and the ledger is rebuilt. Any error rolls back to the savepoint, which also undoes the deletion, records the row as Failed with the traceback and moves on; success records Reposted and clears the traceback. Each outcome is committed when the worker owns the transaction.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` requests deletion before rebuilding ([E-ACC-STRUCT-244](/kb/rules/e-acc-struct-3/#e-acc-struct-244)).

**Edge cases**

- A voucher for which no rebuild branch applies is still recorded as Reposted ([E-ACC-STRUCT-250](/kb/rules/e-acc-struct-3/#e-acc-struct-250)).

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

If the run as a whole fails, the open transaction is rolled back when the worker owns it, an error log entry referencing the request is written, the request's `error_log` receives the traceback and its status is derived from the rows handled so far, this is committed when the worker owns the transaction, and the error is raised again. When the run finishes, the status is derived, `error_log` is cleared and users viewing the document are notified, even if individual vouchers failed. In both cases every voucher lock taken is released and, when the worker owns the transaction, a final commit is made.

**Refused when**

- An error outside the handling of a single voucher stops the run and is raised after being recorded.

**Edge cases**

- A first run that fails its precondition or locking stage has no handled row and ends as Failed ([E-ACC-STRUCT-246](/kb/rules/e-acc-struct-3/#e-acc-struct-246)).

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

Sales and Purchase Invoices are reposted from the invoice itself. Unless deletion was requested, the invoice is treated in memory as cancelled and `make_gl_entries_on_cancel` is called with `from_repost` true; this leaves the exchange gain or loss journal in place and does anything only if the voucher has some general ledger row. In all cases the invoice is then treated as submitted, its against income account (sales) or against expense account (purchases) is recomputed and saved, and `make_gl_entries` is called without arguments, which builds the rows afresh, posts them without merging and also makes any exchange gain or loss journal.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` skips the reversal step.

**Edge cases**

- For a Sales Invoice, the reversal runs only if the invoice still yields ledger rows, or it updates stock under perpetual inventory.
- A Sales Invoice that is POS, has a write-off account or redeems loyalty points, and a Purchase Invoice that is paid or has a write-off account, has the outstanding amount of itself (or of the invoice it returns) recalculated.
- Reposting a Purchase Invoice, in both the reversal and the rebuild, marks as cancelled the general ledger rows of linked Purchase Receipts that belong to its item rows, without writing reversal rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Invoice controller debit accounts | Invoice controller credit accounts | The original invoice supplies posting amounts and currencies | Use the invoice cancellation handler unless already purged. |

**Evidence** [repost_accounting_ledger.py L389–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L389-L392) `_repost_vouchers`; [repost_accounting_ledger.py L403–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L403-L413) `_repost_invoices`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [sales_invoice.py L1968–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2007) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1069–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1069-L1089) `PurchaseInvoice.cancel_provisional_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [sales_invoice.py L1361–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1361-L1363) `SalesInvoice.force_set_against_income_account`; [purchase_invoice.py L799–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L799-L801) `PurchaseInvoice.force_set_against_expense_account`

**Tests cited** `TestRepostAccountingLedger.test_03_deletion_flag_and_preview_function`, `TestRepostAccountingLedger.test_05_without_deletion_flag`

---

<a id="e-acc-struct-248"></a>

### E-ACC-STRUCT-248 · Rebuild receipt ledgers

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

A Purchase Receipt is reposted from the receipt itself. Unless deletion was requested, it is treated in memory as cancelled and `make_gl_entries_on_cancel` is called with `from_repost` true, which reverses the existing rows when the voucher has any. It is then treated as submitted and `make_gl_entries` is called with `from_repost` true. New rows are posted only when the receipt has stock or packed items under perpetual inventory, or the company enables `enable_provisional_accounting_for_non_stock_items`, or an item is a fixed asset.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` suppresses receipt reversal.

**Edge cases**

- When none of the three posting conditions holds, the old rows are reversed (or deleted) and nothing is posted, yet the row is recorded as Reposted.
- The rebuilt rows are posted with the default merging of similar rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Receipt controller debit accounts | Receipt controller credit accounts | Receipt controller calculates inventory postings | Cancel existing accounting entries unless purged. |

**Evidence** [repost_accounting_ledger.py L393–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L393-L395) `_repost_vouchers`; [repost_accounting_ledger.py L416–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L416-L422) `_repost_purchase_receipt`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`

**Tests cited** `TestRepostAccountingLedger.test_06_repost_purchase_receipt`

---

<a id="e-acc-struct-249"></a>

### E-ACC-STRUCT-249 · Rebuild payment and journal postings

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

A Payment Entry or Journal Entry is reposted through its own posting method. Unless deletion was requested it is first called with cancel set to 1, and it is then always called again without arguments. The voucher's document status is not changed. A Payment Entry builds its rows, merges them according to Accounts Settings `merge_similar_account_heads`, posts or reverses them, cancels (on reversal) or makes (on posting) the exchange gain or loss journal and handles the advance entries. A Journal Entry cancels the exchange gain or loss journal on reversal but does not recreate it here, and leaves outstanding amounts alone for Deferred Revenue and Deferred Expense journals.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` skips the cancellation call.
- Accounts Settings `merge_similar_account_heads` controls merging of the rows.

**Edge cases**

- How the reversal rows are derived is described in [E-ACC-STRUCT-452](/kb/rules/e-acc-struct-4/#e-acc-struct-452).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Source voucher debit accounts | Source voucher credit accounts | The original voucher supplies all amounts and currencies | Call the voucher in cancellation mode unless purged. |

**Evidence** [repost_accounting_ledger.py L396–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L396-L398) `_repost_vouchers`; [repost_accounting_ledger.py L425–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L425-L428) `_repost_pe_je`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`

**Tests cited** `TestRepostAccountingLedger.test_17_journal_entry_repost`, `TestRepostAccountingLedger.test_01_basic_functions`

---

<a id="e-acc-struct-250"></a>

### E-ACC-STRUCT-250 · Handle application extensions

`posting` · trigger `called-by:_repost_vouchers` · applies to Repost Accounting Ledger · confidence high

For any other voucher type, a rebuild happens only when the type is named in the `repost_allowed_doctypes` hook of an installed application and the document has a callable `make_gl_entries`. Unless deletion was requested, the method is first called with cancel set to 1 when its positional arguments include `cancel`; otherwise the general ledger rows of the voucher are reversed by type and number. The method is then called without arguments. When the type is not named or the method is missing, nothing is rebuilt and no error is raised, so the request row is recorded as Reposted.

**Settings**

- Repost Accounting Ledger `delete_cancelled_entries` skips the reversal.

**Edge cases**

- If deletion was requested and nothing is rebuilt, the voucher is left with no ledger rows although its row says Reposted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Extension debit accounts | Extension credit accounts | Extension defines the posting map | Cancel through the extension when supported, otherwise reverse the voucher. |

**Evidence** [repost_accounting_ledger.py L399–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L399-L400) `_repost_vouchers`; [repost_accounting_ledger.py L431–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L431-L440) `_repost_allowed_hook_doctypes`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`; [repost_accounting_ledger.py L327–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L327-L337) `repost`

**Tests cited** `TestRepostAccountingLedger.test_18_hook_allowed_doctype_repost`

---

<a id="e-acc-struct-251"></a>

### E-ACC-STRUCT-251 · Search authorized repost types

`permission` · trigger `api:erpnext.accounts.doctype.repost_accounting_ledger.repost_accounting_ledger.get_repost_allowed_types` · applies to Repost Accounting Ledger · confidence high

Sanitize search parameters and require permission on Repost Accounting Ledger. If text is present, update the supplied filters with a contains pattern on `document_type`. Return distinct matching Repost Allowed Types as lists or an empty list. Pagination and the search field argument are unused.

**Conditions**

- The caller has permission on Repost Accounting Ledger.

**Refused when**

- Without repost document access the user cannot query this list.

**Evidence** [repost_accounting_ledger.py L518–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L518-L536) `get_repost_allowed_types`

---

<a id="e-acc-struct-252"></a>

### E-ACC-STRUCT-252 · Offer preview and restart controls

`state` · trigger `client` · applies to Repost Accounting Ledger · confidence high

Query configured types and, only with company selected, restrict numbers to submitted company documents. Offer restart for submitted requests except Completed and Cancelled, reloading after the call. All noncancelled forms offer a landscape preview when content is returned. Nonempty list statuses use exact filters and yellow for Queued, blue for In Progress, orange for Partially Reposted, green for Completed, red for Failed and gray otherwise.

**Conditions**

- The behaviour exists only in the browser form and list.

**Evidence** [repost_accounting_ledger.js L4–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.js#L4-L71) `<module>`; [repost_accounting_ledger_list.js L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger_list.js#L1-L20) `<module>`

---

<a id="e-acc-struct-253"></a>

### E-ACC-STRUCT-253 · Select payment repost sources

`defaulting` · trigger `before_validate` · applies to Repost Payment Ledger, Repost Payment Ledger Items · confidence high

Each save of a payment repost draft, and its submission, rebuilds the voucher list unless `add_manually` is set. The table `repost_vouchers` is emptied and refilled with every submitted voucher of the document's company whose posting date is on or after `posting_date`. Only the type in `voucher_type` is queried when it is set; otherwise Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry are queried in that order, with no ordering within a type and no limit on the number of rows. In manual mode the table is left as entered.

**Edge cases**

- The list saved at submission can differ from the one shown on the draft if vouchers were added in between.
- The server does not restrict `voucher_type` or manually entered rows to the four types, to submitted vouchers or to the document's company; those limits exist only in the form ([E-ACC-STRUCT-261](/kb/rules/e-acc-struct-3/#e-acc-struct-261)).
- The list is not rebuilt by edits made after submission.

**Evidence** [repost_payment_ledger.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L79-L81) `RepostPaymentLedger.__init__`; [repost_payment_ledger.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L83-L85) `RepostPaymentLedger.before_validate`; [repost_payment_ledger.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L87-L91) `RepostPaymentLedger.load_vouchers_based_on_filters`; [repost_payment_ledger.py L93–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L93-L111) `RepostPaymentLedger.get_vouchers`; [repost_payment_ledger.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L13-L13) `<module>`; [document.py L1745–1747](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1747) `Document.run_before_save_methods`

---

<a id="e-acc-struct-254"></a>

### E-ACC-STRUCT-254 · Queue payment repost drafts

`state` · trigger `before_validate` · applies to Repost Payment Ledger · confidence high

After the voucher list is loaded, the processing status `repost_status` is set to Queued when the document is a draft (document status 0). On submission the document status is no longer 0, so the value saved with the draft is kept.

**Conditions**

- The document is being saved as a draft.

**Edge cases**

- Every draft save resets the status to Queued, which replaces any status copied from an amended document.

**Evidence** [repost_payment_ledger.py L113–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L113-L115) `RepostPaymentLedger.set_status`; [repost_payment_ledger.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L83-L85) `RepostPaymentLedger.before_validate`

---

<a id="e-acc-struct-255"></a>

### E-ACC-STRUCT-255 · Dispatch payment rebuilding

`automation` · trigger `api:erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger.execute_repost_payment_ledger,on_submit,client` · applies to Repost Payment Ledger · confidence high

Submitting a payment repost calls `execute_repost_payment_ledger` and tells the user that reposting started in the background; the form's button calls the same POST method again. The caller needs submit permission on the document. The method queues `start_payment_ledger_repost` for the document, naming the job from `payment_ledger_repost_` and the document name. It does not check the document status or the processing status; the worker does.

**Refused when**

- The caller does not have submit permission on the document.

**Porting notes**

- The job goes to the default queue (300 seconds unless the site configures otherwise) and is pushed immediately, not after commit, so a fast worker can read the document before the submission is committed, find it not submitted and do nothing, leaving it Queued.
- The job name does not deduplicate, and the worker takes no lock, so two queued jobs can rebuild the same vouchers at the same time.

**Evidence** [repost_payment_ledger.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L122-L135) `execute_repost_payment_ledger`; [repost_payment_ledger.py L117–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L117-L119) `RepostPaymentLedger.on_submit`; [repost_payment_ledger.js L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.js#L36-L47) `<module>`; [background_jobs.py L124–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L124-L132) `enqueue`; [background_jobs.py L110–117](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L110-L117) `get_queues_timeout`

---

<a id="e-acc-struct-256"></a>

### E-ACC-STRUCT-256 · Run eligible payment requests

`permission` · trigger `api:erpnext.accounts.doctype.repost_payment_ledger.repost_payment_ledger.start_payment_ledger_repost` · applies to Repost Payment Ledger, Repost Payment Ledger Items · confidence high

With no key return immediately. Otherwise load the request and check submit permission. Process only submitted requests whose `repost_status` is Queued or Failed. In table order load each source and call `build_gl_map` for Payment Entry or Journal Entry and `get_gl_entries` otherwise. Pass type, key and map to payment replacement. This loop does not recheck source submission.

**Conditions**

- A request key is given and the caller has submit permission.
- The request is submitted and `repost_status` is Queued or Failed.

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

For one voucher, payment rows are replaced only when the voucher type, voucher number and newly built ledger map are all non-empty; otherwise the existing rows stay. All Payment Ledger Entry and Advance Payment Ledger Entry rows with that voucher type and number are deleted outright, and new rows are built from the map in posting (not cancellation) mode and submitted ignoring permissions. Submitting a new row recalculates the outstanding amount of the invoice or fee it is matched against, and an advance row updates the total advance paid of its advance document.

**Conditions**

- The voucher type, the voucher number and the ledger map are non-empty.

**Edge cases**

- A map with no Receivable or Payable account deletes the old rows and creates none.
- A document that the deleted rows were matched against, but no new row refers to, does not have its outstanding amount recalculated.
- The deletion also happens when the immutable ledger setting is on.
- A listed voucher that has since been cancelled gets active rows again if it still yields a map.
- No accounting period, freeze date or closed fiscal period check is made by this routine, so rows of closed periods can be rewritten.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable and payable debit movements | Receivable and payable credit movements | Recompute using the original general ledger map | Existing records are deleted without cancellation rows. |

**Evidence** [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [payment_ledger_entry.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L170-L178) `PaymentLedgerEntry.on_update`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2190–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2190-L2192) `get_payment_ledger_entries`

---

<a id="e-acc-struct-258"></a>

### E-ACC-STRUCT-258 · Derive signed payment amounts

`calculation` · trigger `called-by:repost_ple_for_voucher` · applies to Repost Payment Ledger · confidence high

Payment rows come only from map rows whose account is a Receivable or Payable account of a company present in the map. For a Receivable account the amount is debit less credit and for a Payable account credit less debit, computed separately in company currency and account currency without further rounding; cancellation mode would negate both, and reposting never uses it. A missing against voucher type or number falls back, each on its own, to the source voucher type or number. The row also copies company, posting date, due date, account and account type, party type and party, account currency, project, cost centre, finance book, voucher identity and detail, remarks and every enabled accounting dimension.

**Edge cases**

- The `delinked` flag of a reposted row is off.
- The reposting map is the direct output of `build_gl_map` or `get_gl_entries`, while original posting passes the map through general ledger processing first (merging and cost centre distribution), so row count and cost centres can differ from the original payment rows.

**Formula**

Receivable: amount = debit - credit. Payable: amount = credit - debit. The same for account currency.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable increases and payable decreases | Receivable decreases and payable increases | Signed company and account amounts | Cancellation negates the amounts. |

**Evidence** [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L2163–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2235) `get_payment_ledger_entries`; [accounting_dimension.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L352-L354) `get_dimensions`; [repost_payment_ledger.py L34–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L34-L39) `start_payment_ledger_repost`; [general_ledger.py L51–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L51-L60) `make_gl_entries`

---

<a id="e-acc-struct-259"></a>

### E-ACC-STRUCT-259 · Create an advance before its payment

`posting` · trigger `called-by:repost_ple_for_voucher` · applies to Repost Payment Ledger · confidence high

When a Receivable or Payable map row names an advance voucher (`advance_voucher_no`), an Advance Payment Ledger Entry is created before the payment row. It records the company, the source voucher and detail, the advance voucher as the matched document, the signed account-currency amount and the account currency. Its event is Submit when both resolved against voucher fields equal the source voucher itself, and Adjustment otherwise. Only for an Employee Advance does it also carry the company-currency amount as `base_amount` and the map row's transaction exchange rate, each only when present. Without an advance voucher only the payment row is created.

**Edge cases**

- The advance row carries no posting date.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Advance debit movement | Advance credit movement | Signed account amount and optional employee advance base amount | The advance delink flag follows cancellation mode. |

**Evidence** [repost_payment_ledger.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L16-L20) `repost_ple_for_voucher`; [utils.py L2237–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2237-L2258) `get_payment_ledger_entries`; [utils.py L2261–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2261-L2287) `get_advance_ledger_entry`

---

<a id="e-acc-struct-260"></a>

### E-ACC-STRUCT-260 · Finish or roll back payment reposting

`state` · trigger `called-by:start_payment_ledger_repost` · applies to Repost Payment Ledger · confidence high

For a submitted request that is Queued or Failed, all listed vouchers are processed in one transaction. After the whole list, including an empty one, `repost_error_log` is cleared and `repost_status` becomes Completed. If any voucher raises an error, the whole transaction is rolled back, which undoes the deletions and new rows of every earlier voucher; a traceback with local values, when available, is saved in `repost_error_log`, and the status becomes Failed. The error is not raised again.

**Edge cases**

- A Completed request is not processed again; a Failed one can be retried and starts from the first voucher.
- There is no intermediate running status and no commit between vouchers.

**Porting notes**

- The saved traceback can contain sensitive local values.

**Evidence** [repost_payment_ledger.py L31–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L31-L53) `start_payment_ledger_repost`

---

<a id="e-acc-struct-261"></a>

### E-ACC-STRUCT-261 · Select and retry payment work

`state` · trigger `client` · applies to Repost Payment Ledger · confidence high

Limit header and row types to purchase and sales invoices, payment and journal entries. If company is set restrict number choices to submitted company records. On drafts allow table editing only in manual mode and explicitly refresh the writable grid then. Only submitted Queued or Failed forms offer background dispatch and immediate notification. List colours follow `repost_status` with orange, green and red for Queued, Completed and Failed respectively, but the filter targets status.

**Conditions**

- The behaviour exists only in the browser form and list.

**Evidence** [repost_payment_ledger.js L4–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.js#L4-L68) `<module>`; [repost_payment_ledger_list.js L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger_list.js#L1-L12) `<module>`

---

<a id="e-acc-struct-262"></a>

### E-ACC-STRUCT-262 · Find unbalanced vouchers

`report` · trigger `report:Voucher-wise Balance` · applies to Ledger Health · confidence high

Validate date order when both bounds exist and require a company with select access permitted by any applicable Company restrictions. Filter uncancelled company ledger entries by optional exact voucher type and inclusive posting date bounds. Group by voucher type and number. Return those keys and sums of company debit and credit only when unequal, without a tolerance.

**Conditions**

- A company is selected and the user may view it.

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

Use company Receivable and Payable accounts unless an account list replaces them, classifying each selected nonreceivable as payable. Filter both ledgers by company, selected accounts and optional voucher number, inclusive period bounds, party type and party. Use uncancelled general rows and payment rows that are not delinked. Group each by company, account, voucher type and key, party type and party, against type and key. For blank or null general against fields substitute the corresponding voucher field independently.

**Conditions**

- A receivable or payable side is queried only when its account list is nonempty.

**Refused when**

- With both dates present, a start after the end is rejected.

**Edge cases**

- This report code performs no company permission check of its own.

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

- Rows are compared after payment rows are folded under unallocated general rows.

**Edge cases**

- A difference whose party type is blank is dropped, as is one whose party type the user cannot read.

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

- The user is limited to certain companies for this document type.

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

The Account definition describes a nested tree. It has no submission flag. The definition enables copying, import, change tracking. The default sort uses `creation` in ascending order. It declares `is_tree` with the parent link field `parent_account` (`nsm_parent_field`), opens in the Tree view, lists `account_number` as its search field and shows the name in global search.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L1–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L1-L35) `<module>`; [account.json L208–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L208-L219) `<module>`; [account.json L318–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L318-L324) `<module>`; [account.json L1–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L1-L150) `<module>`; [account.json L151–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L151-L300) `<module>`; [account.json L301–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L301-L325) `<module>`

---

<a id="e-acc-struct-268"></a>

### E-ACC-STRUCT-268 · Account · account_name, account_number, is_group, company

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `account_name` is a required Data field. The field `account_name` is excluded from copies. `account_number` is an optional Data field. `is_group` is an optional Check field and defaults to `0`. `company` is a required Link field linked to `Company`. The field `company` is set only once, configured to remember the last choice. Fetch `company` from `parent_account.company` only when empty.

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L46–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L46-L84) `<module>`

**Tests cited** `TestAccount.test_company_of_account_cannot_be_changed`

---

<a id="e-acc-struct-269"></a>

### E-ACC-STRUCT-269 · Account · root_type, report_type, account_currency, parent_account

`data-model` · trigger `metadata` · applies to Account · confidence high

On Account, `root_type` is an optional Select field with choices in this order — blank, `Asset`, `Liability`, `Income`, `Expense`, `Equity`. The field `root_type` is read-only. `report_type` is an optional Select field with choices in this order — blank, `Balance Sheet`, `Profit and Loss`. The field `report_type` is read-only. `account_currency` is an optional Link field linked to `Currency`. Show `account_currency` when the group flag is zero. `parent_account` is a required Link field linked to `Account`. The field `parent_account` is indexed for search, exempt from user permission filtering.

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

**Evidence** [account.py L28–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L28-L88) `<module>`; [account.json L219–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L219-L324) `<module>`

---

<a id="e-acc-struct-274"></a>

### E-ACC-STRUCT-274 · Account Category identity and lifecycle

`data-model` · trigger `metadata` · applies to Account Category · confidence high

The Account Category definition describes a standalone document. It has no submission flag. The declared naming field is `account_category_name`. The definition enables renaming. The default sort uses `creation` in descending order. Link searches use `account_category_name` and `root_type`, and the record links to the Account records that name it in `account_category`.

**Evidence** [account_category.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L13-L25) `<module>`; [account_category.json L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L1-L15) `<module>`; [account_category.json L42–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L42-L58) `<module>`; [account_category.json L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L87-L93) `<module>`; [account_category.json L1–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L1-L94) `<module>`

---

<a id="e-acc-struct-275"></a>

### E-ACC-STRUCT-275 · Account Category · account_category_name, description, root_type

`data-model` · trigger `metadata` · applies to Account Category · confidence high

On Account Category, `account_category_name` is a required Data field. The field `account_category_name` is unique. `description` is an optional Small Text field. `root_type` is an optional Select field with choices in this order — blank, `Asset`, `Liability`, `Income`, `Expense`, `Equity`.

**Evidence** [account_category.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L13-L25) `<module>`; [account_category.json L16–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L16-L41) `<module>`

---

<a id="e-acc-struct-276"></a>

### E-ACC-STRUCT-276 · Account Category role grants

`permission` · trigger `permission` · applies to Account Category · confidence high

For Account Category the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to Accounts User, Accounts Manager. The definition grants read to Auditor.

**Evidence** [account_category.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L13-L25) `<module>`; [account_category.json L58–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.json#L58-L93) `<module>`

---

<a id="e-acc-struct-277"></a>

### E-ACC-STRUCT-277 · Account Closing Balance identity and lifecycle

`data-model` · trigger `metadata` · applies to Account Closing Balance · confidence high

The Account Closing Balance definition describes a standalone document. It has no submission flag. The default sort uses `creation` in descending order. The definition sets `in_create`, so the interface offers users no manual creation of these rows.

**Evidence** [account_closing_balance.py L17–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L17-L42) `<module>`; [account_closing_balance.json L1–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L1-L26) `<module>`; [account_closing_balance.json L149–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L149-L158) `<module>`; [account_closing_balance.json L180–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L180-L186) `<module>`; [account_closing_balance.json L1–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L1-L150) `<module>`; [account_closing_balance.json L151–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.json#L151-L187) `<module>`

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

**Porting notes**

- The definition declares this conditional requirement with `mandatory_depends_on`. No Python code in the framework sources evaluates that property on save, so it is a browser-form check unless a controller repeats it.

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

The Accounting Dimension Filter definition describes a standalone document. It has no submission flag. The naming pattern is `{accounting_dimension}-{#####}`. The definition enables change tracking. The default sort uses `creation` in descending order. It also offers quick entry (`quick_entry`).

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L1–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L1-L24) `<module>`; [accounting_dimension_filter.json L103–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L103-L113) `<module>`; [accounting_dimension_filter.json L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L148-L154) `<module>`; [accounting_dimension_filter.json L1–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L1-L150) `<module>`; [accounting_dimension_filter.json L151–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L151-L155) `<module>`

---

<a id="e-acc-struct-292"></a>

### E-ACC-STRUCT-292 · Accounting Dimension Filter · accounting_dimension, allow_or_restrict, accounts, dimensions

`data-model` · trigger `metadata` · applies to Accounting Dimension Filter · confidence high

On Accounting Dimension Filter, `accounting_dimension` is a required Select field with choices in this order — blank, `Cost Center`, `Project`. `allow_or_restrict` is a required Select field with choices in this order — `Allow`, `Restrict`. Show `allow_or_restrict` when value restriction is selected. `accounts` is a required Table field linked to `Applicable On Account`. `dimensions` is an optional Table field linked to `Allowed Dimension`. Show `dimensions` when both a dimension and value restriction are selected. Require `dimensions` when value restriction is selected. At run time the option list of `accounting_dimension` is widened: it is rebuilt as blank, `Cost Center`, `Project` and then the `document_type` of every Accounting Dimension in creation order, and stored as a property setter.

**Porting notes**

- The definition declares this conditional requirement with `mandatory_depends_on`. No Python code in the framework sources evaluates that property on save, so it is a browser-form check unless a controller repeats it.

**Evidence** [accounting_dimension_filter.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L10-L30) `<module>`; [accounting_dimension_filter.json L25–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L25-L68) `<module>`; [accounting_dimension.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L250-L263) `update_dimension_filter_options`

---

<a id="e-acc-struct-293"></a>

### E-ACC-STRUCT-293 · Accounting Dimension Filter · disabled, company, dimension_filter_help, apply_restriction_on_values

`data-model` · trigger `metadata` · applies to Accounting Dimension Filter · confidence high

On Accounting Dimension Filter, `disabled` is an optional Check field and defaults to `0`. `company` is a required Link field linked to `Company`. `dimension_filter_help` is an optional HTML field. `apply_restriction_on_values` is an optional Check field and defaults to `1`.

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

**Evidence** [accounting_period.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L19-L37) `<module>`; [accounting_period.json L22–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L22-L54) `<module>`

---

<a id="e-acc-struct-298"></a>

### E-ACC-STRUCT-298 · Accounting Period · disabled, closed_documents, exempted_role

`data-model` · trigger `metadata` · applies to Accounting Period · confidence high

On Accounting Period, `disabled` is an optional Check field and defaults to `0`. `closed_documents` is a required Table field linked to `Closed Document`. `exempted_role` is an optional Link field linked to `Role`. Limit `exempted_role` to enabled roles.

**Evidence** [accounting_period.py L19–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L19-L37) `<module>`; [accounting_period.json L55–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.json#L55-L80) `<module>`

---

<a id="e-acc-struct-299"></a>

### E-ACC-STRUCT-299 · Accounting Period role grants

`permission` · trigger `permission` · applies to Accounting Period · confidence high

For Accounting Period the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to System Manager, Accounts Manager, Accounts User.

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

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L184–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L184-L216) `<module>`

---

<a id="e-acc-struct-304"></a>

### E-ACC-STRUCT-304 · Accounts Settings · automatically_fetch_payment_terms, over_billing_allowance, automatically_process_deferred_accounting_entry, book_deferred_entries_via_journal_entry

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `automatically_fetch_payment_terms` is an optional Check field and defaults to `0`. `over_billing_allowance` is an optional Currency field. The field `over_billing_allowance` is restricted to nonnegative values. `automatically_process_deferred_accounting_entry` is an optional Check field and defaults to `1`. `book_deferred_entries_via_journal_entry` is an optional Check field and defaults to `0`. Saving a negative `over_billing_allowance` is refused by the server with `NonNegativeError`, because the framework checks every `non_negative` Currency and Int field.

**Refused when**

- A negative `over_billing_allowance` is refused on save.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L217–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L252) `<module>`; [document.py L1134–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1134-L1139) `Document._validate_non_negative`

---

<a id="e-acc-struct-305"></a>

### E-ACC-STRUCT-305 · Accounts Settings · submit_journal_entries, book_deferred_entries_based_on, delete_linked_ledger_entries, role_allowed_to_over_bill

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `submit_journal_entries` is an optional Check field and defaults to `0`. Show `submit_journal_entries` when deferred entries use journals. `book_deferred_entries_based_on` is an optional Select field with choices in this order — `Days`, `Months` and defaults to `Days`. `delete_linked_ledger_entries` is an optional Check field and defaults to `0`. `role_allowed_to_over_bill` is an optional Link field linked to `Role`. Show `role_allowed_to_over_bill` when the overbilling allowance is positive.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L253–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L253-L282) `<module>`

---

<a id="e-acc-struct-306"></a>

### E-ACC-STRUCT-306 · Accounts Settings · enable_overdue_billing_threshold, role_allowed_to_bypass_overdue_billing, enable_common_party_accounting, allow_multi_currency_invoices_against_single_party_account

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

On Accounts Settings, `enable_overdue_billing_threshold` is an optional Check field and defaults to `0`. `role_allowed_to_bypass_overdue_billing` is an optional Link field linked to `Role`. Show `role_allowed_to_bypass_overdue_billing` when the overdue threshold is enabled. `enable_common_party_accounting` is an optional Check field and defaults to `0`. `allow_multi_currency_invoices_against_single_party_account` is an optional Check field and defaults to `0`.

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

**Porting notes**

- The definition declares this conditional requirement with `mandatory_depends_on`. No Python code in the framework sources evaluates that property on save, so it is a browser-form check unless a controller repeats it.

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

On Accounts Settings, `transfer_match_days` is an optional Int field and defaults to `3`. The field `transfer_match_days` is restricted to nonnegative values. `automatically_run_rules_on_unreconciled_transactions` is an optional Check field and defaults to `1`. `repost_allowed_types` is an optional Table field linked to `Repost Allowed Types`. `transaction_naming_html` is an optional HTML field. Saving a negative `transfer_match_days` is refused by the server with `NonNegativeError`.

**Refused when**

- A negative `transfer_match_days` is refused on save.

**Evidence** [accounts_settings.py L41–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L41-L117) `<module>`; [accounts_settings.json L737–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L737-L771) `<module>`; [document.py L1134–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1134-L1139) `Document._validate_non_negative`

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

The Chart of Accounts Importer definition describes a singleton. It has no submission flag. The definition enables copying, read-only presentation. The default sort uses `creation` in descending order. It also sets `in_create` and `hide_toolbar`, so the form is an action screen and not a record list.

**Evidence** [chart_of_accounts_importer.py L26–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L26-L37) `<module>`; [chart_of_accounts_importer.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L1-L18) `<module>`; [chart_of_accounts_importer.json L49–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L49-L60) `<module>`; [chart_of_accounts_importer.json L68–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L68-L74) `<module>`; [chart_of_accounts_importer.json L1–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L1-L74) `<module>`

---

<a id="e-acc-struct-323"></a>

### E-ACC-STRUCT-323 · Chart of Accounts Importer · company, import_file, chart_tree, download_template

`data-model` · trigger `metadata` · applies to Chart of Accounts Importer · confidence high

On Chart of Accounts Importer, `company` is an optional Link field linked to `Company`. `import_file` is an optional Attach field. Show `import_file` when `company` is populated or enabled. `chart_tree` is an optional HTML field. `download_template` is an optional Button field. Show `download_template` when `company` is populated or enabled.

**Evidence** [chart_of_accounts_importer.py L26–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L26-L37) `<module>`; [chart_of_accounts_importer.json L19–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.json#L19-L48) `<module>`

---

<a id="e-acc-struct-324"></a>

### E-ACC-STRUCT-324 · Chart of Accounts Importer role grants

`permission` · trigger `permission` · applies to Chart of Accounts Importer · confidence high

For Chart of Accounts Importer the following grants apply at the base permission level unless otherwise specified. The definition grants create, read, share, write to Accounts Manager.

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

The Cost Center definition describes a nested tree. It has no submission flag. The definition enables copying, import. The default sort uses `creation` in ascending order. It declares `is_tree` with the parent link field `parent_cost_center`, opens in the Tree view and searches on `parent_cost_center` and `is_group`.

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L1-L25) `<module>`; [cost_center.json L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L127-L138) `<module>`; [cost_center.json L237–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L237-L243) `<module>`; [cost_center.json L1–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L1-L150) `<module>`; [cost_center.json L151–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L151-L244) `<module>`

---

<a id="e-acc-struct-329"></a>

### E-ACC-STRUCT-329 · Cost Center · cost_center_name, cost_center_number, parent_cost_center, company

`data-model` · trigger `metadata` · applies to Cost Center · confidence high

On Cost Center, `cost_center_name` is a required Data field. The field `cost_center_name` is excluded from copies. `cost_center_number` is an optional Data field. Lock `cost_center_number` when the document is no longer local. `parent_cost_center` is a required Link field linked to `Cost Center`. The field `parent_cost_center` is exempt from user permission filtering. `company` is a required Link field linked to `Company`. The field `company` is configured to remember the last choice.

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

**Evidence** [cost_center.py L11–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L11-L29) `<module>`; [cost_center.json L138–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.json#L138-L243) `<module>`

---

<a id="e-acc-struct-333"></a>

### E-ACC-STRUCT-333 · Cost Center Allocation identity and lifecycle

`data-model` · trigger `metadata` · applies to Cost Center Allocation · confidence high

The Cost Center Allocation definition describes a standalone document. It supports submission. The naming pattern is `CC-ALLOC-.#####`. The definition enables renaming. The default sort uses `creation` in descending order. No field is marked as editable after submission, so a submitted allocation can only be cancelled and amended.

**Evidence** [cost_center_allocation.py L36–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L36-L54) `<module>`; [cost_center_allocation.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L1-L20) `<module>`; [cost_center_allocation.json L69–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L69-L80) `<module>`; [cost_center_allocation.json L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L124-L130) `<module>`; [cost_center_allocation.json L1–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.json#L1-L130) `<module>`

---

<a id="e-acc-struct-334"></a>

### E-ACC-STRUCT-334 · Cost Center Allocation · main_cost_center, valid_from, company, allocation_percentages

`data-model` · trigger `metadata` · applies to Cost Center Allocation · confidence high

On Cost Center Allocation, `main_cost_center` is a required Link field linked to `Cost Center`. `valid_from` is a required Date field and defaults to `Today`. `company` is a required Link field linked to `Company`. Fetch `company` from `main_cost_center.company`. `allocation_percentages` is a required Table field linked to `Cost Center Allocation Percentage`.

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

The Finance Book definition describes a standalone document. It has no submission flag. The declared naming field is `finance_book_name`. The definition enables import, change tracking. The default sort uses `creation` in descending order. It offers quick entry, records who has seen a record (`track_seen`) and searches on `finance_book_name`.

**Evidence** [finance_book.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.py#L8-L18) `<module>`; [finance_book.json L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L1-L15) `<module>`; [finance_book.json L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L22-L30) `<module>`; [finance_book.json L75–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L75-L81) `<module>`; [finance_book.json L1–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L1-L81) `<module>`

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

**Evidence** [finance_book.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.py#L8-L18) `<module>`; [finance_book.json L30–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/finance_book/finance_book.json#L30-L81) `<module>`

---

<a id="e-acc-struct-343"></a>

### E-ACC-STRUCT-343 · Fiscal Year identity and lifecycle

`data-model` · trigger `metadata` · applies to Fiscal Year · confidence high

The Fiscal Year definition describes a standalone document. It has no submission flag. The declared naming field is `year`. The definition enables import. The default sort uses `name` in descending order. The year name appears in global search, and the record is not submittable.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L1-L20) `<module>`; [fiscal_year.json L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L82-L92) `<module>`; [fiscal_year.json L139–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L139-L145) `<module>`; [fiscal_year.json L1–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L1-L145) `<module>`

---

<a id="e-acc-struct-344"></a>

### E-ACC-STRUCT-344 · Fiscal Year · year, disabled, year_start_date, year_end_date

`data-model` · trigger `metadata` · applies to Fiscal Year · confidence high

On Fiscal Year, `year` is a required Data field. The field `year` is unique. `disabled` is an optional Check field and defaults to `0`. `year_start_date` is a required Date field. The field `year_start_date` is set only once, excluded from copies. `year_end_date` is a required Date field. The field `year_end_date` is set only once, excluded from copies.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L21–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L21-L57) `<module>`

---

<a id="e-acc-struct-345"></a>

### E-ACC-STRUCT-345 · Fiscal Year · companies, auto_created, is_short_year

`data-model` · trigger `metadata` · applies to Fiscal Year · confidence high

On Fiscal Year, `companies` is an optional Table field linked to `Fiscal Year Company`. `auto_created` is an optional Check field and defaults to `0`. The field `auto_created` is read-only, hidden, excluded from copies, excluded from printing. `is_short_year` is an optional Check field and defaults to `0`. The field `is_short_year` is set only once.

**Evidence** [fiscal_year.py L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L12-L30) `<module>`; [fiscal_year.json L58–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L58-L81) `<module>`

---

<a id="e-acc-struct-346"></a>

### E-ACC-STRUCT-346 · Fiscal Year role grants

`permission` · trigger `permission` · applies to Fiscal Year · confidence high

For Fiscal Year the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, print, read, report, share, write to System Manager. The definition grants read to Sales User, Purchase User, Accounts User, Stock User, Employee, Accounts Manager, Stock Manager, Auditor. The definition grants select to Sales Master Manager.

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

The Ledger Health definition describes a standalone document. It has no submission flag. Keys increment automatically. The definition enables read-only presentation. The default sort uses `modified` in descending order. It sets `in_create` and `read_only`, so users cannot add or edit findings through the form.

**Evidence** [ledger_health.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L8-L23) `<module>`; [ledger_health.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L1-L14) `<module>`; [ledger_health.json L42–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L42-L53) `<module>`; [ledger_health.json L65–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L65-L71) `<module>`; [ledger_health.json L1–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L1-L71) `<module>`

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

**Evidence** [ledger_health.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L8-L23) `<module>`; [ledger_health.json L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.json#L53-L71) `<module>`

---

<a id="e-acc-struct-354"></a>

### E-ACC-STRUCT-354 · Ledger Health Monitor identity and lifecycle

`data-model` · trigger `metadata` · applies to Ledger Health Monitor · confidence high

The Ledger Health Monitor definition describes a singleton. It has no submission flag. The definition enables renaming, change tracking. The default sort uses `modified` in descending order. The form hides the toolbar (`hide_toolbar`).

**Evidence** [ledger_health_monitor.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.py#L8-L26) `<module>`; [ledger_health_monitor.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L1-L16) `<module>`; [ledger_health_monitor.json L58–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L58-L69) `<module>`; [ledger_health_monitor.json L99–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L99-L105) `<module>`; [ledger_health_monitor.json L1–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.json#L1-L105) `<module>`

---

<a id="e-acc-struct-355"></a>

### E-ACC-STRUCT-355 · Ledger Health Monitor · enable_health_monitor, debit_credit_mismatch, general_and_payment_ledger_mismatch, monitor_for_last_x_days

`data-model` · trigger `metadata` · applies to Ledger Health Monitor · confidence high

On Ledger Health Monitor, `enable_health_monitor` is an optional Check field and defaults to `0`. `debit_credit_mismatch` is an optional Check field and defaults to `0`. `general_and_payment_ledger_mismatch` is an optional Check field and defaults to `0`. `monitor_for_last_x_days` is a required Int field and defaults to `60`.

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
