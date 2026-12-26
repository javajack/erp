---
title: "E-STK-LEDGER: rules 509 to 516"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-509"></a>

### E-STK-LEDGER-509 · Decide whether a ledger entry is valued from its bundle

`state` · trigger `called-by:update_entries_after.process_sle` · applies to all transactions · confidence high

A ledger entry is valued from its serial and batch bundle only when it names a bundle (`serial_and_batch_bundle`) and serial-wise valuation is not disabled for its item. Serial-wise valuation counts as disabled when the item has serial numbers (`has_serial_no`) and `use_serial_no_wise_valuation` is off. The disabled flag is set afresh from the item of each entry, because a repost also walks other items. When the test fails the entry falls through to the other valuation paths even though it has a bundle.

**Conditions**

- Standard Cost items are valued at the standard rate before this test is applied.

**Settings**

- Item `use_serial_no_wise_valuation`: off on a serialised item disables bundle and serial-number valuation.

**Evidence** [stock_ledger.py L1987–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1987-L1988) `update_entries_after.has_bundle_valuation`; [stock_ledger.py L906–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L909) `update_entries_after.set_item_settings`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [stock_ledger.py L1604–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1609) `update_entries_after.process_sle`

---

<a id="e-stk-ledger-510"></a>

### E-STK-LEDGER-510 · Unused direct bin write from one ledger entry

`state` · trigger `called-by:none (no caller found)` · applies to Bin · confidence high

The method `update_bin_data` finds or creates the bin of the item and warehouse of a ledger entry and writes its `qty_after_transaction` as `actual_qty`, its `stock_value`, and its `valuation_rate` only when not null. It writes these columns directly and does not recalculate projected quantity. No caller of this method exists at this commit.

**Open questions**

- A custom app could call this method.

**Evidence** [stock_ledger.py L2697–2707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2697-L2707) `update_entries_after.update_bin_data`

---

<a id="e-stk-ledger-511"></a>

### E-STK-LEDGER-511 · Fallback rate requested by replay

`defaulting` · trigger `called-by:update_entries_after valuation paths and serial and batch valuation` · applies to all transactions · confidence high

When replay needs a fallback rate, it runs the general valuation lookup of [E-STK-LEDGER-341](/kb/rules/e-stk-ledger-3/#e-stk-ledger-341) to [E-STK-LEDGER-344](/kb/rules/e-stk-ledger-3/#e-stk-ledger-344) for the item, warehouse, voucher type and number of the entry. It passes the zero-rate choice of the run (`allow_zero_rate`), the company currency and company of the entry, and its posting instant and creation as the history bound. It passes no batch and no bundle, so only ledger history and item-level fallbacks apply, and the lookup keeps its defaults of using fallbacks and refusing a missing rate.

**Evidence** [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`

**Tests cited** `TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries`

---

<a id="e-stk-ledger-512"></a>

### E-STK-LEDGER-512 · Rate of an internal receipt row after its transit leg is revalued

`calculation` · trigger `called-by:update_entries_after.update_rate_on_purchase_receipt` · applies to Purchase Receipt, Purchase Invoice · confidence high

For an internal receipt that is not a return, the new item valuation rate is the stored `outgoing_rate` of the ledger entry plus the landed cost per stock unit of the accepted quantity. The accepted stock quantity is the row `qty` times its `conversion_factor`, rounded at the row stock quantity precision. The landed cost per unit is `landed_cost_voucher_amount` divided by that quantity, or zero when the quantity is zero. The sum is not rounded here.

**Formula**

Rate = `outgoing_rate` + `landed_cost_voucher_amount` / accepted stock quantity.

**Evidence** [stock_ledger.py L2395–2403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2395-L2403) `update_entries_after.get_internal_receipt_valuation_rate`; [stock_ledger.py L3693–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3693-L3699) `get_landed_cost_rate`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-stk-ledger-513"></a>

### E-STK-LEDGER-513 · Unused map of bin stock values

`integration` · trigger `called-by:none (no caller found)` · applies to Bin · confidence high

The function `get_latest_stock_balance` reads every bin and returns a map by warehouse and then item holding the first floating `stock_value` seen. No caller of this function exists at this commit.

**Open questions**

- A custom app could call this function.

**Evidence** [utils.py L280–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L280-L289) `get_latest_stock_balance`

---

<a id="e-stk-ledger-514"></a>

### E-STK-LEDGER-514 · Book expenses added to stock for an adjustment

`posting` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

When Accounts Settings `book_stock_expense_gl_entries` is on, the ledger building for an adjustment adds a second pair of entries for each voucher detail group that is not an opening entry. The amount is the sum of the group `stock_value_difference` values rounded at the debit precision; a zero amount or a non-stock item adds nothing. Debit `expenses_added_to_stock_account` by the amount and debit `expenses_added_to_stock_contra_account` by the negative amount, taking the accounts resolved for the item and company. The cost center is the group cost center or the company default. The account pair comes from Item Defaults; when `expenses_added_to_stock_account` is blank there the whole pair is replaced by the Item Group defaults, and if still blank by the Brand defaults; each field still blank is then taken from the Company. The project of both entries is the group project or else the voucher project.

**Conditions**

- The setting `book_stock_expense_gl_entries` is on.
- Each group has ledger entries and a nonzero rounded value change.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` enables the pair.

**Refused when**

- Refuse the posting when either account is missing for a stock item, asking to set it on the Company or in the Item defaults.

**Edge cases**

- Priming entries have their own voucher detail group and are summed apart from the first row.
- The item of a group is taken from its first ledger entry.

**Formula**

Amount = round(sum of stock_value_difference of the group).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expenses added to stock account | expenses added to stock contra account | group value change, company currency; a negative amount reverses the sides | reversed with the other voucher GL entries |

**Evidence** [stock_controller.py L1153–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1153-L1159) `StockController.book_stock_expense_enabled`; [stock_controller.py L1161–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1161-L1181) `StockController.append_expenses_added_to_stock_entries`; [stock_controller.py L1183–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1183-L1232) `StockController.append_expenses_added_to_stock_pair`; [stock_controller.py L1146–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1146-L1147) `StockController.get_gl_entries`; [stock_reconciliation.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L74-L74) `StockReconciliation`; [valuation_adjustment.py L495–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L495-L498) `AdjustmentEntry.reset`; [stock_controller.py L3698–3714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3698-L3714) `get_expenses_added_to_stock_accounts`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-ledger-515"></a>

### E-STK-LEDGER-515 · Skip the later serial and batch check for adjustment bundles

`validation` · trigger `called-by:SerialandBatchBundle.check_future_entries_exists` · applies to Serial and Batch Bundle, Stock Reconciliation · confidence high

The check for later entries of the same serial numbers or batches is skipped for a bundle whose voucher is an Adjustment Entry, as it is for a bundle handled through a landed cost voucher. The adjustment counts the same labels out and back in, and backdated entries before it are blocked by [E-STK-LEDGER-236](/kb/rules/e-stk-ledger-2/#e-stk-ledger-236).

**Conditions**

- The bundle voucher is a Stock Reconciliation with purpose Adjustment Entry.

**Evidence** [serial_and_batch_bundle.py L1243–1252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1243-L1252) `SerialandBatchBundle.check_future_entries_exists`; [valuation_adjustment.py L727–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L727-L732) `is_adjustment_voucher`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`

---

<a id="e-stk-ledger-516"></a>

### E-STK-LEDGER-516 · Collect serial and batch numbers of a ledger entry

`integration` · trigger `called-by:validate_no_later_adjustment_entry, which runs from Stock Ledger Entry validate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

The helper `get_serial_and_batch_nos` gathers every serial number and batch that a ledger entry touches, from both ways of recording them. If the entry has a `serial_and_batch_bundle`, it takes each non-empty `serial_no` and `batch_no` from all Serial and Batch Entry rows whose parent is that bundle. It then adds the serial numbers parsed from the entry's own `serial_no` text and the entry's own `batch_no`, when present. It returns two sorted lists without duplicates, serial numbers first and batches second, and either list may be empty.

**Conditions**

- Bundle rows are read only when the ledger entry names a bundle.

**Steps**

1. Collect non-empty serial and batch numbers from the bundle rows.
2. Parse the legacy `serial_no` text by splitting on new lines and commas, trimming each part and dropping blanks.
3. Add the legacy `batch_no`.
4. Deduplicate and sort each collection.

**Edge cases**

- The bundle rows are filtered by parent only, with no condition on document status or cancellation.
- A bundle and the legacy fields are combined as a union, so neither takes precedence.
- An entry with no bundle, serial text or batch returns two empty lists; the caller then matches later adjustments by warehouse only (see [E-STK-LEDGER-236](/kb/rules/e-stk-ledger-2/#e-stk-ledger-236)).

**Evidence** [valuation_adjustment.py L976–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L976-L994) `get_serial_and_batch_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [valuation_adjustment.py L906–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L906-L917) `validate_no_later_adjustment_entry`; [stock_ledger_entry.py L92–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L92-L105) `StockLedgerEntry.validate`

---
