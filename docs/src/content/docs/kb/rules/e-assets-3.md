---
title: "E-ASSETS: rules 241 to 360"
description: "Rule catalogue for Fixed assets, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Fixed assets](/kb/assets-projects/e-assets/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-assets-241"></a>

### E-ASSETS-241 · Balance added shift time by reducing later rows

`validation` · trigger `called-by:AssetShiftAllocation.adjust_depr_shifts` · applies to Asset Shift Allocation · confidence high

When the edited shifts add factor, only rows after the last row changed in this save are reduced. That position is the last row whose shift differs from the version before this save (or from the Active schedule when there is none), or that did not exist there. Working backwards from the end, a row whose factor is not larger than the remaining excess is removed and its factor deducted. Otherwise the row is given the shift whose factor equals its factor minus the excess; if no such shift exists, reduction stops.

**Conditions**

- The factor difference is greater than zero.

**Refused when**

- Saving is refused when an excess remains after the rows following the changed ones have been processed.

**Edge cases**

- A row with an empty or unknown shift has factor zero and is removed during the backwards walk without reducing the excess.
- Earlier automatic reductions are not treated as user edits.

**Evidence** [asset_shift_allocation.py L123–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L123-L144) `AssetShiftAllocation.reduce_depr_shifts`; [asset_shift_allocation.py L146–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L146-L154) `AssetShiftAllocation.get_last_changed_row_index`

**Tests cited** `TestAssetShiftAllocation.test_increase_is_balanced_only_by_later_rows`

---

<a id="e-assets-242"></a>

### E-ASSETS-242 · Balance removed shift time by appending rows

`automation` · trigger `called-by:AssetShiftAllocation.adjust_depr_shifts` · applies to Asset Shift Allocation · confidence high

When the edited shifts remove factor, rows are appended until the shortfall is used up. Each time the largest shift factor not exceeding the remainder is chosen and deducted. The new row is dated `frequency_of_depreciation` months after the current last row, moved to month end when that last row was on a month end, and carries the shift mapped to the factor. Amounts are filled in by the following recalculation.

**Conditions**

- The factor difference is less than zero.

**Refused when**

- Saving is refused when no shift factor is small enough to cover the remaining shortfall; the message shows the remainder.

**Evidence** [asset_shift_allocation.py L156–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L156-L169) `AssetShiftAllocation.add_depr_shifts`; [asset_shift_allocation.py L171–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L171-L185) `AssetShiftAllocation.add_schedule_row`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-243"></a>

### E-ASSETS-243 · Submitting an allocation replaces the active schedule

`state` · trigger `before_submit, on_submit` · applies to Asset Shift Allocation, Asset Depreciation Schedule · confidence high

Before submission the allocation records the name of the current Active schedule in `previous_depreciation_schedule`. On submission it copies that schedule, replaces its rows with the allocation's rows and writes a note linking the asset and the allocation. The old schedule is cancelled with its depreciation journal entries preserved and with its link from allocations ignored, then the copy is submitted. An Asset Activity entry is added.

**Edge cases**

- Unlike other rescheduling, neither the cancel nor the submit bypasses permission checks, so the user needs those rights on Asset Depreciation Schedule.

**Porting notes**

- The schedule swap must be atomic with the allocation submission.

**Evidence** [asset_shift_allocation.py L54–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L54-L55) `AssetShiftAllocation.before_submit`; [asset_shift_allocation.py L57–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L57-L58) `AssetShiftAllocation.on_submit`; [asset_shift_allocation.py L229–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L229-L261) `AssetShiftAllocation.create_new_asset_depr_schedule`; [asset_shift_allocation.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L286-L291) `replace_active_depr_schedule`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-244"></a>

### E-ASSETS-244 · Cancelling an allocation restores the previous schedule

`state` · trigger `on_cancel` · applies to Asset Shift Allocation, Asset Depreciation Schedule · confidence high

Cancelling an allocation restores the schedule it replaced, provided the current Active schedule still equals the allocation's rows. Rows are compared in order by date, `depreciation_amount` rounded to 2 places, shift and journal entry (empty treated as none). A copy of the recorded previous schedule gets a restoration note and replaces the Active one, keeping depreciation journal entries.

**Conditions**

- `previous_depreciation_schedule` is set; allocations without it are cancelled with no schedule change.

**Refused when**

- Cancellation is refused when the schedule has changed or depreciation was posted after the allocation was submitted.

**Edge cases**

- The accumulated amount is not part of the comparison.
- No Asset Activity entry is written on cancellation.
- Allocations must be cancelled newest first, because an older one no longer matches the Active schedule.
- If the asset and finance book no longer have an Active schedule, cancellation fails with an internal error rather than the refusal message.

**Evidence** [asset_shift_allocation.py L60–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L60-L63) `AssetShiftAllocation.on_cancel`; [asset_shift_allocation.py L263–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L263-L273) `AssetShiftAllocation.restore_previous_depr_schedule`; [asset_shift_allocation.py L275–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L275-L283) `AssetShiftAllocation.validate_previous_depr_schedule_restorable`; [asset_shift_allocation.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L286-L291) `replace_active_depr_schedule`; [asset_shift_allocation.py L294–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L294-L303) `get_schedule_rows`

**Tests cited** `TestAssetShiftAllocation.test_cancel_restores_previous_schedule`, `TestAssetShiftAllocation.test_cancel_of_allocation_without_recorded_schedule_keeps_schedule`, `TestAssetShiftAllocation.test_cancel_in_reverse_order_restores_each_previous_schedule`

---

<a id="e-assets-245"></a>

### E-ASSETS-245 · Shift factor must be positive and only one may be default

`validation` · trigger `validate` · applies to Asset Shift Factor · confidence high

When an Asset Shift Factor is saved, `shift_factor` must be greater than zero. If the record is marked `default`, no other record may already be marked default. Re-saving the existing default is allowed.

**Refused when**

- Saving is refused when the factor is zero, empty or negative.
- Saving is refused when another record is the default; the message names it.

**Edge cases**

- Two records may hold the same factor value.

**Evidence** [asset_shift_factor.py L24–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L24-L26) `AssetShiftFactor.validate`; [asset_shift_factor.py L28–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L28-L30) `AssetShiftFactor.validate_shift_factor`; [asset_shift_factor.py L32–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L32-L43) `AssetShiftFactor.validate_default`

**Tests cited** `TestAssetShiftFactor.test_default_factor_can_be_edited_but_not_duplicated`, `TestAssetShiftFactor.test_shift_factor_must_be_positive`

---

<a id="e-assets-246"></a>

### E-ASSETS-246 · Asset state and date checks for a value adjustment

`validation` · trigger `validate` · applies to Asset Value Adjustment · confidence high

An Asset Value Adjustment is validated in this order: the asset is submitted, it is not disposed of, the date is acceptable, due depreciation is posted where required, the new value is not negative, the finance book fits, the current value and difference are recalculated, and the difference is not zero. The asset counts as disposed when it has a `disposal_date` or its status is Sold, Scrapped or Capitalized. The adjustment `date` may not be before the asset's `purchase_date` nor before the latest booked depreciation date (of the selected finance book when one is given); the same day is allowed.

**Refused when**

- Refused when the asset is not submitted.
- Refused when the asset is disposed of.
- Refused when the date is before the purchase date.
- Refused when the date is before the last booked depreciation entry.

**Edge cases**

- Without a finance book, the latest booked date is taken across all submitted schedules of the asset.

**Evidence** [asset_value_adjustment.py L49–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L49-L58) `AssetValueAdjustment.validate`; [asset_value_adjustment.py L78–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L78-L80) `AssetValueAdjustment.validate_asset_submitted`; [asset_value_adjustment.py L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L82-L89) `AssetValueAdjustment.validate_asset_not_disposed`; [asset_value_adjustment.py L91–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L91-L108) `AssetValueAdjustment.validate_date`; [depreciation.py L427–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L427-L442) `get_last_depreciation_date`

**Tests cited** `TestAssetValueAdjustment.test_asset_must_be_submitted`, `TestAssetValueAdjustment.test_value_of_a_disposed_asset_cannot_be_adjusted`, `TestAssetValueAdjustment.test_adjustment_before_the_last_booked_depreciation_is_refused`, `TestAssetValueAdjustment.test_last_booked_depreciation_of_another_finance_book_is_ignored`

---

<a id="e-assets-247"></a>

### E-ASSETS-247 · When a value adjustment may not be cancelled

`validation` · trigger `before_cancel` · applies to Asset Value Adjustment · confidence high

Before an adjustment is cancelled the asset must still not be disposed of (`disposal_date` empty and status not Sold, Scrapped or Capitalized). No asset may have been split from it (`split_from`) with a creation time later than the adjustment's stored last modification time, which is when it was submitted.

**Refused when**

- Cancellation is refused when the asset has been disposed of.
- Cancellation is refused when the asset was split after the adjustment; the message names the new asset.

**Edge cases**

- The split check does not look at the status of the split asset.
- No check prevents cancelling an older adjustment while later ones or later depreciation exist.

**Evidence** [asset_value_adjustment.py L60–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L60-L62) `AssetValueAdjustment.before_cancel`; [asset_value_adjustment.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L64-L76) `AssetValueAdjustment.validate_asset_not_split`; [asset_value_adjustment.py L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L82-L89) `AssetValueAdjustment.validate_asset_not_disposed`

**Tests cited** `TestAsset.test_value_adjustment_before_split_cannot_be_cancelled`

---

<a id="e-assets-248"></a>

### E-ASSETS-248 · Due depreciation must be booked before the value changes

`validation` · trigger `validate, on_submit` · applies to Asset Value Adjustment · confidence high

Depreciation rows of the Active schedule without a journal entry and dated on or before the adjustment date are due. When automatic booking is off, saving is refused while any row is due. On submission the system first books due rows itself, up to the adjustment date, using the schedule of the first due row and without permission checks, and then checks again that none remain.

**Settings**

- Accounts Settings `book_asset_depreciation_entry_automatically`: when enabled, the check at validation is skipped.

**Refused when**

- Refused when due depreciation is still unposted; the message asks to post entries up to the adjustment date.
- Submission is also refused when booking the due rows fails for any row: the last booking error is raised to the user after the remaining rows have been tried.

**Edge cases**

- Where a Journal Entry workflow leaves the booked entries in draft, submission is refused.
- A booking error on any row is raised after the remaining rows have been tried ([E-ASSETS-085](/kb/rules/e-assets-1/#e-assets-085)).

**Evidence** [asset_value_adjustment.py L110–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L110-L115) `AssetValueAdjustment.validate_due_depreciation_is_posted`; [asset_value_adjustment.py L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L117-L124) `AssetValueAdjustment.throw_if_due_depreciation_is_unposted`; [asset_value_adjustment.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L211-L217) `AssetValueAdjustment.post_due_depreciation`; [asset_value_adjustment.py L179–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L179-L188) `AssetValueAdjustment.get_unposted_due_depreciation`; [depreciation.py L212–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L212-L238) `_make_depreciation_entry`

**Tests cited** `TestAssetValueAdjustment.test_current_asset_value_is_recomputed_on_submit`

---

<a id="e-assets-249"></a>

### E-ASSETS-249 · Non-negative new value and matching finance book

`validation` · trigger `called-by:AssetValueAdjustment.validate_new_asset_value` · applies to Asset Value Adjustment · confidence high

The `new_asset_value` may be zero but not negative. For an asset with `calculate_depreciation`, a chosen `finance_book` must exist among the asset's finance book rows; when none is chosen, the asset must have no finance book row with a named book. For other assets the finance book is not checked.

**Refused when**

- Refused when the new value is negative.
- Refused when the chosen finance book is not on the asset.
- Refused when no book is chosen although the asset has named finance books.

**Evidence** [asset_value_adjustment.py L126–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L126-L128) `AssetValueAdjustment.validate_new_asset_value`; [asset_value_adjustment.py L130–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L130-L137) `AssetValueAdjustment.validate_finance_book`; [asset_value_adjustment.py L139–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L139-L148) `AssetValueAdjustment.validate_finance_book_is_set_on_asset`; [asset_value_adjustment.py L150–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L150-L161) `AssetValueAdjustment.validate_asset_has_no_named_finance_book`

**Tests cited** `TestAssetValueAdjustment.test_negative_new_asset_value_is_refused`, `TestAssetValueAdjustment.test_unchanged_value_and_missing_finance_book_are_refused`, `TestAssetValueAdjustment.test_adjustment_without_finance_book_is_refused_for_named_finance_books`

---

<a id="e-assets-250"></a>

### E-ASSETS-250 · Current asset value net of due depreciation

`calculation` · trigger `validate, api:set_current_asset_value, client` · applies to Asset Value Adjustment · confidence high

The `current_asset_value` is the asset's value after depreciation for the chosen finance book minus the amounts of all due, unbooked rows of the Active schedule up to the adjustment date, rounded to the field's precision. It is recalculated on every validation, overriding any entered value, and the form also requests it when the asset, finance book or date changes.

**Conditions**

- `asset` is set.

**Edge cases**

- For an asset without depreciation calculation the header value is used; otherwise the book value is looked up as in [E-ASSETS-045](/kb/rules/e-assets-1/#e-assets-045).
- No Active schedule means nothing is deducted.

**Formula**

current_asset_value = flt(value after depreciation - sum of due depreciation_amount, field precision)

**Evidence** [asset_value_adjustment.py L170–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L170-L177) `AssetValueAdjustment.set_current_asset_value`; [asset_value_adjustment.py L179–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L179-L188) `AssetValueAdjustment.get_unposted_due_depreciation`; [asset.py L1609–1615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1609-L1615) `_get_asset_value_after_depreciation`; [asset_value_adjustment.py L56–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L56-L56) `AssetValueAdjustment.validate`

**Tests cited** `TestAssetValueAdjustment.test_current_asset_value`, `TestAssetValueAdjustment.test_current_asset_value_is_recomputed_on_submit`

---

<a id="e-assets-251"></a>

### E-ASSETS-251 · Difference amount of an adjustment

`calculation` · trigger `validate` · applies to Asset Value Adjustment · confidence high

The `difference_amount` is `new_asset_value` minus `current_asset_value`, converted with flt without a rounding precision. It is positive for an increase and negative for a decrease, and it may not be zero.

**Refused when**

- Refused when the new value equals the current value.

**Formula**

difference_amount = flt(new_asset_value - current_asset_value)

**Evidence** [asset_value_adjustment.py L163–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L163-L165) `AssetValueAdjustment.validate_difference_amount`; [asset_value_adjustment.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L167-L168) `AssetValueAdjustment.set_difference_amount`

**Tests cited** `TestAssetValueAdjustment.test_difference_amount`

---

<a id="e-assets-252"></a>

### E-ASSETS-252 · Effects of submitting and cancelling an adjustment

`state` · trigger `on_submit, on_cancel` · applies to Asset Value Adjustment · confidence high

Submission books due depreciation, makes the revaluation journal, updates the asset and logs an Asset Activity. Cancellation cancels the linked journal entry if it is still submitted, then updates the asset with the opposite amount and logs an activity. Updating the asset means changing its values ([E-ASSETS-255](/kb/rules/e-assets-3/#e-assets-255)), regenerating the depreciation schedules with an explanatory note ([E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163)) and recomputing the asset status.

**Steps**

1. Cancel path: do nothing for the journal when `journal_entry` is empty or it is not submitted.
2. Otherwise cancel it without permission checks, flagged as coming from the value adjustment.

**Refused when**

- Direct cancellation of the revaluation journal entry is refused while a submitted adjustment links to it.

**Edge cases**

- The journal entry cannot be cancelled directly while the adjustment is submitted; only the flagged cancellation passes.

**Evidence** [asset_value_adjustment.py L190–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L190-L199) `AssetValueAdjustment.on_submit`; [asset_value_adjustment.py L201–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L201-L209) `AssetValueAdjustment.on_cancel`; [asset_value_adjustment.py L306–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L306-L315) `AssetValueAdjustment.cancel_asset_revaluation_entry`; [asset_value_adjustment.py L317–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L317-L321) `AssetValueAdjustment.update_asset`; [journal_entry.py L616–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L616-L627) `JournalEntry.has_asset_adjustment_entry`

**Tests cited** `TestAssetValueAdjustment.test_asset_depreciation_value_adjustment`

---

<a id="e-assets-253"></a>

### E-ASSETS-253 · Revaluation journal entry

`posting` · trigger `on_submit` · applies to Asset Value Adjustment, Journal Entry · confidence high

Submission creates a Journal Entry of voucher type Journal Entry dated on the adjustment date, for the adjustment's company and finance book, numbered with the asset company's `series_for_depreciation_entry`. For an increase, the fixed asset account is debited and `difference_account` credited; for a decrease, the difference account is debited and the fixed asset account credited, each with the absolute difference in account currency. Both lines reference the asset and use the adjustment's `cost_center`, or else the company's `depreciation_cost_center`. The credit line is added first, the entry is submitted without permission checks and its name is stored in `journal_entry`.

**Steps**

1. Resolve the fixed asset account from the asset category and the asset's company ([E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105)).
2. Build the two lines according to the sign of `difference_amount`.
3. Add accounting dimensions ([E-ASSETS-254](/kb/rules/e-assets-3/#e-assets-254)), submit and link.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed asset account on increase; difference account on decrease | difference account on increase; fixed asset account on decrease | absolute difference_amount | cancel the journal entry |

**Evidence** [asset_value_adjustment.py L219–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L219-L262) `AssetValueAdjustment.make_asset_revaluation_entry`; [asset_value_adjustment.py L264–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L264-L276) `AssetValueAdjustment.get_entry_for_asset_value_decrease`; [asset_value_adjustment.py L278–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L278-L290) `AssetValueAdjustment.get_entry_for_asset_value_increase`

**Tests cited** `TestAssetValueAdjustment.test_asset_depreciation_value_adjustment`

---

<a id="e-assets-254"></a>

### E-ASSETS-254 · Accounting dimensions on revaluation lines

`defaulting` · trigger `on_submit` · applies to Asset Value Adjustment, Journal Entry · confidence high

For every enabled accounting dimension that has a per-company detail row, a value set on the adjustment is copied to both journal lines, whichever company the detail belongs to. When the adjustment has no value and the detail is for the adjustment's company, the `default_dimension` is put on the credit line if the dimension is `mandatory_for_bs` and on the debit line if it is `mandatory_for_pl`.

**Edge cases**

- The flags are applied by line side (credit or debit), not by the type of account on the line.
- A dimension with no detail row at all is not returned, so even a value set on the adjustment is not copied by this step.

**Evidence** [asset_value_adjustment.py L292–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L292-L304) `AssetValueAdjustment.update_accounting_dimensions`; [accounting_dimension.py L318–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L331) `get_checks_for_pl_and_bs_accounts`

**Tests cited** `TestAssetValueAdjustment.test_adjustment_ignores_dimension_defaults_of_other_companies`, `TestAssetValueAdjustment.test_adjustment_keeps_explicit_dimension_mandatory_only_in_other_company`

---

<a id="e-assets-255"></a>

### E-ASSETS-255 · Change asset and finance book values by the difference

`calculation` · trigger `on_submit, on_cancel` · applies to Asset Value Adjustment, Asset · confidence high

The signed amount is `difference_amount` on submission and its negative on cancellation. For an asset with depreciation calculation, every finance book row whose book equals the adjustment's book (both empty also match) gets the amount added to `value_after_depreciation` and `value_adjustment_amount`, and its residual `expected_value_after_useful_life` raised by the amount times `salvage_value_percentage` over 100; the header value is then synchronised from the default book. For other assets the amount is added to the header `value_adjustment_amount` and `value_after_depreciation`. The asset is written directly, and a note states whether the schedules follow from the adjustment or its cancellation.

**Edge cases**

- No rounding precision is applied to any of these additions.
- Cancellation uses the salvage percentage held on the row at that time.

**Formula**

residual change = flt(signed difference * salvage_value_percentage / 100)

**Evidence** [asset_value_adjustment.py L323–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L323-L341) `AssetValueAdjustment.update_asset_value_after_depreciation`; [asset_value_adjustment.py L343–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L343-L344) `AssetValueAdjustment.get_adjusted_salvage_value_amount`; [asset_value_adjustment.py L346–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L346-L362) `AssetValueAdjustment.get_adjustment_note`

**Tests cited** `TestAssetValueAdjustment.test_expected_value_after_useful_life`, `TestAssetValueAdjustment.test_cancel_restores_the_salvage_value`, `TestAssetValueAdjustment.test_asset_depreciation_value_adjustment`

---

<a id="e-assets-256"></a>

### E-ASSETS-256 · Dimension projection

`integration` · trigger `api:erpnext.assets.doctype.asset_value_adjustment.asset_value_adjustment.get_value_of_accounting_dimensions` · applies to Asset Value Adjustment · confidence high

Read visible accounting dimension field names, append cost center and return those fields directly from named asset as a mapping without explicit document permission check.

**Conditions**

- Read visible accounting dimension field names, append cost center and return those fields directly from named asset as a mapping without explicit document permission check.

**Evidence** [asset_value_adjustment.py L365–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L365-L368) `get_value_of_accounting_dimensions`

---

<a id="e-assets-257"></a>

### E-ASSETS-257 · Coordinate limits and area on save

`validation` · trigger `validate` · applies to Location · confidence high

When a Location is saved, latitude must lie from -90 to 90 and longitude from -180 to 180, both ends included; missing values count as zero. The `area` is then recalculated from the features stored in the `location` map, and for an existing record the current ancestors are remembered for the later roll-up. A missing map has no features; a `features` value that is not a list is decoded from JSON a second time.

**Refused when**

- Saving is refused when the latitude is outside the range.
- Saving is refused when the longitude is outside the range.

**Edge cases**

- A non-empty map without a `features` entry raises a decoding error.

**Evidence** [location.py L40–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L40-L43) `Location.validate`; [location.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L45-L47) `Location.on_update`; [location.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L56-L60) `Location.validate_coordinates`; [location.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L62-L63) `Location.calculate_location_area`; [location.py L65–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L65-L74) `Location.get_location_features`

**Tests cited** `TestLocation.test_coordinates_out_of_range_are_refused`, `TestLocation.test_location_features`

---

<a id="e-assets-258"></a>

### E-ASSETS-258 · Keep ancestor maps in step with tree changes

`state` · trigger `on_update, after_rename, on_trash` · applies to Location · confidence high

After every save or rename of a Location, the features of its whole subtree are removed from ancestors it has left and replaced in its current ancestors; on rename, features still tagged with the old name are removed as well. Nothing is done when there are neither current nor former ancestors. Deleting a Location first checks that it has no children, then takes it out of the tree and removes features tagged with its `location_name` from each former ancestor.

**Refused when**

- Deletion is refused while the Location has child nodes.

**Evidence** [location.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L45-L47) `Location.on_update`; [location.py L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L49-L54) `Location.on_trash`; [location.py L85–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L85-L87) `Location.after_rename`; [location.py L89–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L89-L100) `Location.update_ancestor_location_features`; [nestedset.py L353–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L353-L357) `NestedSet.validate_if_child_exists`

**Tests cited** `TestLocation.test_area_rolls_up_on_insert_delete_and_move`, `TestLocation.test_moving_a_group_moves_its_descendants_features`, `TestLocation.test_renamed_child_features_are_not_counted_twice`

---

<a id="e-assets-259"></a>

### E-ASSETS-259 · Roll map features up into ancestors

`state` · trigger `called-by:Location.update_ancestor_location_features` · applies to Location · confidence high

The features rolled up for a Location are its own features plus those of every descendant, read without permission checks. A feature already tagged `feature_of` another member of the subtree is skipped, so rolled-up copies are not counted twice; each kept feature is marked `child_feature` and tagged with its owner's `location_name`. In each ancestor, features tagged with a replaced name are removed, the new ones are appended, and the map and recalculated area are written directly. An empty map is first created as an empty feature collection.

**Edge cases**

- Edits made in an ancestor's map to a child's rolled-up feature are overwritten by the child's stored version.
- A feature without a `properties` object causes an error.

**Porting notes**

- Ancestors are updated by direct field writes without their validation; concurrent saves of sibling locations can overwrite each other's roll-up.

**Evidence** [location.py L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L102-L109) `Location.get_subtree_features`; [location.py L111–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L111-L123) `Location.get_own_features`; [location.py L126–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L126-L137) `set_features_in_ancestor`; [location.py L76–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L76-L83) `Location.set_location_features`

**Tests cited** `TestLocation.test_ancestors_keep_child_features_deleted_from_group_map`, `TestLocation.test_child_cannot_replace_sibling_features_in_parent`

---

<a id="e-assets-260"></a>

### E-ASSETS-260 · Area of map features

`calculation` · trigger `validate, called-by:set_features_in_ancestor` · applies to Location · confidence high

A Location's area is the sum over its features of polygon areas and circle areas, in approximate square metres. A polygon is the absolute area of its first ring minus the absolute areas of its other rings (holes). A circle is a Point with `point_type` circle and contributes pi times its radius squared. Other geometry types add nothing.

**Edge cases**

- A polygon without coordinates adds zero.
- Holes larger than the outer ring give a negative result.

**Formula**

circle area = pi * radius * radius

**Evidence** [location.py L140–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L140-L163) `compute_area`; [location.py L166–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L166-L175) `_polygon_area`; [location.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L62-L63) `Location.calculate_location_area`

**Tests cited** `TestLocation.test_location_features`

---

<a id="e-assets-261"></a>

### E-ASSETS-261 · Geodesic area of one ring

`calculation` · trigger `called-by:_polygon_area` · applies to Location · confidence high

The signed area of a ring with more than two coordinate pairs (longitude, latitude) is computed over every cyclic triple of consecutive points: the third longitude minus the first, both in radians, times the sine of the middle latitude in radians. The sum is multiplied by the square of the Earth radius 6378137 and divided by 2. Rings with two points or fewer have zero area.

**Formula**

area = sum((lon3 - lon1) * sin(lat2)) * 6378137 * 6378137 / 2, angles in radians

**Evidence** [location.py L178–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L178-L204) `_ring_area`; [location.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L13-L13) `<module>`

**Tests cited** `TestLocation.test_location_features`

---

<a id="e-assets-262"></a>

### E-ASSETS-262 · Location children

`permission` · trigger `api:erpnext.assets.doctype.location.location.get_children` · applies to Location · confidence high

Require location permission then list permitted records under supplied parent or unset parent for empty or All Locations. Return name as value and group flag as expandable ignoring root and location parameters.

**Conditions**

- Require location permission then list permitted records under supplied parent or unset parent for empty or All Locations.
- No Location permission denies tree access.

**Steps**

1. Require location permission then list permitted records under supplied parent or unset parent for empty or All Locations.
2. Return name as value and group flag as expandable ignoring root and location parameters.

**Refused when**

- No Location permission denies tree access.

**Edge cases**

- Require location permission then list permitted records under supplied parent or unset parent for empty or All Locations.

**Evidence** [location.py L207–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L207-L219) `get_children`

**Tests cited** `TestLocation.test_get_children_needs_location_permission`

---

<a id="e-assets-263"></a>

### E-ASSETS-263 · Add location

`integration` · trigger `api:erpnext.assets.doctype.location.location.add_node` · applies to Location · confidence high

`add_node` accepts only POST requests and creates a Location from the form fields of the tree view. The fields pass through the framework tree argument helper, which drops the command name, converts the `is_root` text to a flag and copies the chosen parent into `parent_location`. A parent of All Locations is then cleared, so the new location becomes a root, and the record is inserted.

**Evidence** [location.py L222–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L222-L232) `add_node`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`

---

<a id="e-assets-264"></a>

### E-ASSETS-264 · Tree index

`data-model` · trigger `called-by:on_doctype_update` · applies to Location · confidence high

When the Location document type definition is updated, the system adds a combined database index on the tree boundary columns `lft` and `rgt` of Location.

**Evidence** [location.py L235–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L235-L236) `on_doctype_update`

---

<a id="e-assets-265"></a>

### E-ASSETS-265 · Ungrouped register rows

`report` · trigger `report:Fixed Asset Register` · applies to Asset, Fixed Asset Register report · confidence high

Without grouping by category or location, the Fixed Asset Register lists the assets matching the filters that the user is permitted to see. An asset with `calculate_depreciation` is left out unless it belongs to the eligible finance book set. Each row's vendor is the supplier of its purchase receipt, or else of its purchase invoice, taken from submitted non-return documents with a fixed asset line. Missing depreciation and revaluation amounts count as zero. A chart is built for this view only; grouped views return an empty chart.

**Steps**

1. Build filters and supplier maps.
2. Choose the finance book: the company default when `include_default_book_assets` is set and the company has one, else the selected book, else none.
3. Build the depreciation and revaluation maps; without a book, add first-book amounts ([E-ASSETS-269](/kb/rules/e-assets-3/#e-assets-269)).
4. Return one row per asset with the value of [E-ASSETS-272](/kb/rules/e-assets-3/#e-assets-272).

**Settings**

- Company `default_finance_book` is used when `include_default_book_assets` is ticked.

**Evidence** [fixed_asset_register.py L22–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L22-L32) `execute`; [fixed_asset_register.py L76–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L76-L124) `get_data`; [fixed_asset_register.py L467–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L467-L479) `get_purchase_receipt_supplier_map`; [fixed_asset_register.py L482–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L482-L494) `get_purchase_invoice_supplier_map`; [fixed_asset_register.py L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L44-L51) `get_data`

**Tests cited** `TestFixedAssetRegister.test_group_by_shows_only_permitted_assets`

---

<a id="e-assets-266"></a>

### E-ASSETS-266 · Report period and date filters

`report` · trigger `report:Fixed Asset Register` · applies to Asset, Fixed Asset Register report · confidence high

The register first checks that a supplied from date is not after the to date, in every mode. In Date Range mode, when both dates are empty they default to the last 12 months up to today. In Fiscal Year mode, when both years are empty both default to the current fiscal year; the period runs from the earliest start to the latest end of the fiscal years lying between the two selected ones. The period limits, inclusive, the field named by `date_based_on` (purchase date by default). Other modes apply no date limit.

**Refused when**

- Refused when the from date is after the to date.
- Refused when no start or end date can be derived from the selected fiscal years.
- Refused when the end year is before the start year.

**Edge cases**

- If only one of the two dates or years is given, no default is applied to the other.

**Evidence** [fixed_asset_register.py L154–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L154-L180) `get_conditions`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `<module>`; [financial_statements.py L304–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L304-L326) `<module>`

---

<a id="e-assets-267"></a>

### E-ASSETS-267 · Which assets the register selects

`report` · trigger `report:Fixed Asset Register` · applies to Asset, Fixed Asset Register report · confidence high

The register selects submitted assets, narrowed by company, by type Existing Asset when `only_existing_assets` is ticked, by asset category and by cost center when given. A status filter whose text is contained in the phrase In Location excludes the statuses Sold, Scrapped and Capitalized; any other non-empty status (such as Disposed) selects only those three. An empty status adds no condition.

**Evidence** [fixed_asset_register.py L154–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L154-L162) `get_conditions`; [fixed_asset_register.py L182–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L182-L197) `get_conditions`

---

<a id="e-assets-268"></a>

### E-ASSETS-268 · Eligible finance books

`report` · trigger `report:Fixed Asset Register` · applies to Asset, Fixed Asset Register report · confidence high

In the Fixed Asset Register, a depreciating asset is eligible when it has an Asset Finance Book row whose book is the selected one, empty or not set. With `include_default_book_assets` ticked, rows for the company default book (`default_finance_book`) also count, and selecting a book different from a non-empty company default is refused. The eligible set is the list of parents of all such rows; this query applies no company or asset status filter. Depreciation and revaluation amounts are read for the company default book when the option is ticked and a default exists, otherwise for the selected book, otherwise without a book.

**Conditions**

- When no book is selected, or the company has no default book, the refusal does not apply.

**Settings**

- Company `default_finance_book` together with the report option `include_default_book_assets`.

**Refused when**

- The report is refused when default book assets are included and the selected finance book differs from the company default book; the user is told to untick the option.

**Evidence** [fixed_asset_register.py L35–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L35-L61) `get_data`; [fixed_asset_register.py L262–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L262-L286) `get_assets_linked_to_fb`

**Tests cited** `TestFixedAssetRegister.test_asset_with_only_named_finance_books_is_valued_on_its_first_book`

---

<a id="e-assets-269"></a>

### E-ASSETS-269 · Assets with only named books are valued on their first book

`calculation` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register report · confidence high

When the register has no effective finance book, it looks for assets that have no book row for a blank book but whose first finance book row (`idx` 1) names a book. For each such book it rebuilds the depreciation and revaluation maps and, for the assets whose first book it is, replaces their amounts with that book's figures, or zero when there are none. Those assets are then added to the eligible set so they are listed.

**Conditions**

- No effective finance book: none is selected and the company default is not being applied.
- The asset is not already in the eligible set and its first row's book is not empty.

**Steps**

1. Read the first finance book row of every Asset.
2. Keep named books of assets not already eligible.
3. Recalculate both maps once per distinct book.
4. Overwrite those assets' amounts and extend the eligible set.

**Edge cases**

- The first row lookup is not restricted by company or filters; the maps and the asset query apply them.

**Evidence** [fixed_asset_register.py L289–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L289-L302) `value_assets_on_first_finance_book`; [fixed_asset_register.py L305–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L305-L318) `get_first_finance_books`; [fixed_asset_register.py L57–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L57-L60) `get_data`

**Tests cited** `TestFixedAssetRegister.test_asset_with_only_named_finance_books_is_valued_on_its_first_book`

---

<a id="e-assets-270"></a>

### E-ASSETS-270 · Depreciation amount shown in the register

`calculation` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register report · confidence high

The depreciated amount of an asset is the sum of debit minus credit of general ledger rows whose against voucher is the asset and whose account is the depreciation expense account: the one on the asset category's account row for the company, or the company's `depreciation_expense_account` when that is null. Only rows that are not cancelled and not opening entries count, for submitted assets of the selected company. Rows without a finance book count together with those of the effective book; with no effective book only rows without one count. In Date Range and Fiscal Year modes the posting date must lie within the period, limits included.

**Conditions**

- The asset filters `only_existing_assets`, `asset_category`, `cost_center` and `status` are applied when given.
- A status equal to In Location excludes Sold, Scrapped and Capitalized; any other non-empty status selects only those.

**Edge cases**

- An asset whose category has no account row for the company gets no amount.
- The figure comes from the ledger, not from the depreciation schedule; opening accumulated depreciation is not part of it.
- A reversal entry dated after the period end does not offset the original inside the period.
- In Date Range mode with only one of the two dates given, the missing limit is compared as empty.

**Formula**

depreciated amount = sum(debit - credit) per asset

**Evidence** [fixed_asset_register.py L321–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L321-L369) `get_asset_depreciation_amount_map`

**Tests cited** `TestFixedAssetRegister.test_reversed_depreciation_is_not_counted`

---

<a id="e-assets-271"></a>

### E-ASSETS-271 · Revaluation amount shown in the register

`calculation` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register report · confidence high

The revaluation amount of an asset is the sum of debit minus credit of general ledger rows on the asset category's `fixed_asset_account` whose against voucher is the asset. It uses the same company, submitted asset, not cancelled, not opening, finance book, posting period and asset filters as the depreciation amount. No voucher type is filtered, so every such row counts, including journal entry lines that reference the asset.

**Conditions**

- The asset filters `only_existing_assets`, `asset_category`, `cost_center` and `status` are applied when given.
- A status equal to In Location excludes Sold, Scrapped and Capitalized; any other non-empty status selects only those.

**Edge cases**

- An asset whose category has no account row for the company gets no amount.
- A journal entry line's reference becomes the ledger row's against voucher, so manual journals on the fixed asset account that name the asset change the reported value.

**Formula**

revaluation amount = sum(debit - credit) on the fixed asset account per asset

**Evidence** [fixed_asset_register.py L372–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L372-L420) `get_asset_value_adjustment_map`; [journal_entry.py L1220–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1220-L1221) `JournalEntry.build_gl_map`

---

<a id="e-assets-272"></a>

### E-ASSETS-272 · Asset value shown in the register

`calculation` · trigger `report:Fixed Asset Register` · applies to Asset, Fixed Asset Register report · confidence high

An asset in status Sold, Scrapped or Capitalized has value zero, unless the report has a period end date and the asset has a `disposal_date` after it. Otherwise the value is net purchase amount minus opening accumulated depreciation minus the period's depreciation plus the period's revaluation. The end date is the to date in Date Range mode, the fiscal year end in Fiscal Year mode, and absent otherwise. The result is not rounded or limited to zero.

**Edge cases**

- The status is the asset's current one, even when the report period lies in the past.

**Formula**

asset value = net_purchase_amount - opening_accumulated_depreciation - depreciation_amount + revaluation_amount

**Evidence** [fixed_asset_register.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L127-L137) `get_asset_value`; [fixed_asset_register.py L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L140-L144) `is_disposed_by`; [fixed_asset_register.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L147-L151) `get_report_end_date`

**Tests cited** `TestFixedAssetRegister.test_disposed_assets_have_no_value`, `TestFixedAssetRegister.test_asset_disposed_after_period_keeps_its_value`

---

<a id="e-assets-273"></a>

### E-ASSETS-273 · Totals grouped by category or location

`report` · trigger `report:Fixed Asset Register` · applies to Asset, Fixed Asset Register report · confidence high

Grouped by asset category or location, the register reads the permitted assets matching the filters, applies the finance book eligibility to depreciating assets only, and computes each asset's value as in [E-ASSETS-272](/kb/rules/e-assets-3/#e-assets-272). Rows with the same group value are summed in the order first met, adding net purchase amount, opening accumulated depreciation, depreciated amount and asset value. The columns are the group, those four amounts and company.

**Edge cases**

- The company column has no data, because company is not fetched.
- Assets with no location fall into one group.
- No chart is produced for grouped views ([E-ASSETS-265](/kb/rules/e-assets-3/#e-assets-265)).

**Evidence** [fixed_asset_register.py L62–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L62-L74) `get_data`; [fixed_asset_register.py L423–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L423-L464) `get_group_by_data`; [fixed_asset_register.py L497–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L497-L542) `get_columns`

**Tests cited** `TestFixedAssetRegister.test_group_by_shows_only_permitted_assets`

---

<a id="e-assets-274"></a>

### E-ASSETS-274 · Columns of the ungrouped register

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register report · confidence high

Without grouping, the register columns are, in order: asset ID, asset name, asset category, status, purchase date, available for use date, net purchase amount, asset value, opening accumulated depreciation, depreciated amount, cost center, department, vendor name, location and company. The four amount columns are in the company's default currency. Grouped views use the shorter column set described in [E-ASSETS-273](/kb/rules/e-assets-3/#e-assets-273).

**Conditions**

- `group_by` is neither Asset Category nor Location.

**Evidence** [fixed_asset_register.py L544–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L544-L625) `get_columns`; [fixed_asset_register.py L498–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L498-L506) `get_columns`

---

<a id="e-assets-275"></a>

### E-ASSETS-275 · Monthly chart of the ungrouped register

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register report · confidence high

For the ungrouped view with data, the register charts asset value and depreciated amount by month. In Date Range and Fiscal Year modes the field named by `date_based_on` places each row and the buckets cover the chosen period; otherwise the buckets span the earliest to the latest `purchase_date` of the rows. Buckets are one month long from the start date, except that in date range mode the first ends at its month end, and the last is cut at the period end. Each row is added to the first bucket containing its date; buckets are labelled with the month and year of their end date, and the stacked bar values are rounded to 2 places.

**Conditions**

- `group_by` is neither Asset Category nor Location.
- The data is not empty.

**Steps**

1. Choose the date field and the two end dates.
2. Build monthly buckets and a zero entry per label.
3. Add each dated row's `asset_value` and `depreciated_amount` to its bucket.
4. Return labels and the two series.

**Refused when**

- Refused when a date range is missing one of its two dates.

**Edge cases**

- Rows without the date, or dated outside all buckets, are skipped.
- The bars show today's figures grouped by acquisition month, not a history of values.
- Outside the two period modes, data in which no row has a purchase date causes an error.

**Evidence** [fixed_asset_register.py L200–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L200-L259) `prepare_chart_data`; [financial_statements.py L209–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L209-L302) `<module>`; [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `<module>`; [fixed_asset_register.py L26–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L26-L30) `execute`

**Tests cited** `TestFixedAssetRegister.test_chart_of_a_fiscal_year_starting_mid_month`

---

<a id="e-assets-276"></a>

### E-ASSETS-276 · Register controls

`report` · trigger `client` · applies to Fixed Asset Register · confidence high

The Fixed Asset Register filters are set up in the browser. `company` is mandatory and starts at the user default company. `status` offers blank, In Location or Disposed and starts at In Location. `group_by` is mandatory, offers Asset Category or Location and starts ungrouped. There are optional filters for asset category, cost center and finance book, a check for existing assets only, and `include_default_book_assets`, on by default. `filter_based_on` starts unset and offers Fiscal Year or Date Range. Date Range shows `from_date` (12 months before today) and `to_date` (today); Fiscal Year shows start and end year, both defaulting to the current fiscal year. With either, `date_based_on` chooses Purchase Date (default) or Available For Use Date.

**Evidence** [fixed_asset_register.js L4–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.js#L4-L104) `<module>`

---

<a id="e-assets-277"></a>

### E-ASSETS-277 · Asset: record kind and naming

`naming` · trigger `document definition` · applies to Asset · confidence high

Asset is a submittable document with the draft, submitted and cancelled stages. Records are named from the series held in `naming_series`. Changes to records are version tracked; records may be bulk imported; records may be renamed; the record title is taken from `asset_name`; `image` is the record picture; record names appear in global search; lists sort by `modified` descending. The connections shown on a record are Asset Maintenance (matched on `asset_name`), Asset Repair (matched on `asset`), Asset Value Adjustment (matched on `asset`), Asset Depreciation Schedule (matched on `asset`), Asset Activity (matched on `asset`), Journal Entry (matched on `reference_name` in its `accounts` rows), Asset Capitalization (matched on `target_asset`).

**Evidence** [asset.json L1–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L1-L90) `<module>`; [asset.json L612–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L612-L660) `<module>`; [asset.json L723–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L723-L731) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-278"></a>

### E-ASSETS-278 · Asset: identity and item fields

`data-model` · trigger `document definition` · applies to Asset · confidence high

Asset record, identity and item fields. `naming_series` is a selection among `ACC-ASS-.YYYY.-`. `asset_name` is a short text; it is mandatory, shown only when `item_code` has a value, filled from `item_code.item_name` only while empty, editable after submission. `item_code` is a link to Item; it is mandatory. `item_name` is a display-only value; it is read-only, hidden on the form, filled from `item_code.item_name` only while empty. `asset_category` is a link to Asset Category; it is read-only, shown only when `item_code` has a value, filled from `item_code.asset_category`. `image` is an image attachment; it is hidden on the form, filled from `item_code.image` only while empty, editable after submission, not copied when a record is duplicated or amended. `asset_type` is a selection among blank, `Existing Asset`, `Composite Asset` or `Composite Component`. `status` is a selection among `Draft`, `Submitted`, `Cancelled`, `Partially Depreciated`, `Fully Depreciated`, `Sold`, `Scrapped`, `In Maintenance`, `Out of Order`, `Issue`, `Receipt`, `Capitalized` or `Work In Progress`; it is given the default `Draft`, read-only, not copied when a record is duplicated or amended. `amended_from` is a link to Asset; it is read-only, not copied when a record is duplicated or amended. `split_from` is a link to Asset; it is read-only, not copied when a record is duplicated or amended. `asset_quantity` is a whole number; it is given the default `1`. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset.json L92–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L92-L129) `<module>`; [asset.json L158–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L158-L168) `<module>`; [asset.json L348–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L348-L358) `<module>`; [asset.json L398–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L398-L406) `<module>`; [asset.json L426–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L426-L439) `<module>`; [asset.json L562–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L562-L568) `<module>`; [asset.json L594–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L594-L601) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-279"></a>

### E-ASSETS-279 · Asset: ownership and placement fields

`data-model` · trigger `document definition` · applies to Asset · confidence high

Asset record, ownership and placement fields. `asset_owner` is a selection among blank, `Company`, `Supplier` or `Customer`; it is given the default `Company`. `asset_owner_company` is a link to Company; it is shown only when `doc.asset_owner == "Company"` holds. `supplier` is a link to Supplier; it is shown only when `doc.asset_owner == "Supplier"` holds. `customer` is a link to Customer; it is shown only when `doc.asset_owner == "Customer"` holds. `company` is a link to Company; it is mandatory, pre-filled with the value the user chose last. `location` is a link to Location; it is mandatory. `custodian` is a link to Employee; it is not restricted by user permissions on the linked record. `cost_center` is a link to Cost Center. `department` is a link to Department. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset.json L130–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L130-L157) `<module>`; [asset.json L173–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L173-L209) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-280"></a>

### E-ASSETS-280 · Asset: purchase and cost fields

`data-model` · trigger `document definition` · applies to Asset · confidence high

Asset record, purchase and cost fields. `purchase_date` is a date; it is mandatory, read-only when `doc.asset_type != "Existing Asset" && doc.asset_type != "Composite Asset"` holds. `available_for_use_date` is a date; it is mandatory when `(!(doc.asset_type == "Composite Component" || doc.asset_type == "Composite Asset") || doc.docstatus==1)` holds. `purchase_receipt` is a link to Purchase Receipt; it is shown only when `doc.asset_type != "Composite Asset" && doc.asset_type != "Existing Asset"` holds, not copied when a record is duplicated or amended. `purchase_receipt_item` is a short text; it is hidden on the form. `purchase_invoice` is a link to Purchase Invoice; it is shown only when `doc.asset_type != "Composite Asset" && doc.asset_type != "Existing Asset"` holds, not copied when a record is duplicated or amended. `purchase_invoice_item` is a short text; it is hidden on the form. `purchase_amount` is a money amount; it is read-only, hidden on the form, not copied when a record is duplicated or amended. `net_purchase_amount` is a money amount whose currency option names a field `currency`; it is mandatory when `(doc.asset_type != "Composite Asset" || doc.docstatus==1)` holds, read-only when `doc.asset_type == "Composite Asset"` holds. `total_asset_cost` is a money amount in the company default currency; it is read-only, shown only when `doc.docstatus > 0` holds, not copied when a record is duplicated or amended. `additional_asset_cost` is a money amount in the company default currency; it is given the default `0`, read-only, shown only when `doc.docstatus > 0` holds, not copied when a record is duplicated or amended. `value_adjustment_amount` is a money amount in the company default currency; it is read-only, shown only when `value_adjustment_amount` has a value, not copied when a record is duplicated or amended. `booked_fixed_asset` is a yes/no flag; it is off by default, read-only, hidden on the form, not copied when a record is duplicated or amended. `disposal_date` is a date; it is read-only, not copied when a record is duplicated or amended. `journal_entry_for_scrap` is a link to Journal Entry; it is read-only, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset.json L210–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L210-L239) `<module>`; [asset.json L359–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L359-L367) `<module>`; [asset.json L372–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L372-L388) `<module>`; [asset.json L469–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L469-L506) `<module>`; [asset.json L514–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L514-L525) `<module>`; [asset.json L553–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L553-L561) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-281"></a>

### E-ASSETS-281 · Asset: depreciation fields

`data-model` · trigger `document definition` · applies to Asset · confidence high

Asset record, depreciation fields. `calculate_depreciation` is a yes/no flag; it is off by default, read-only when `(doc.asset_type == "Composite Asset" && !doc.net_purchase_amount) || doc.asset_type == "Composite Component"` holds. `finance_books` is a table of Asset Finance Book rows. `is_fully_depreciated` is a yes/no flag; it is off by default, shown only when `(doc.asset_type == "Existing Asset" && !doc.calculate_depreciation) || doc.calculate_depreciation` holds, read-only when `doc.calculate_depreciation` holds. `opening_accumulated_depreciation` is a money amount in the company default currency; it is shown only when `(doc.asset_type == "Existing Asset")` holds. `opening_number_of_booked_depreciations` is a whole number; it is shown only when `(doc.asset_type == "Existing Asset")` holds. `depreciation_method` is a selection among blank, `Straight Line`, `Double Declining Balance`, `Written Down Value` or `Manual`. `total_number_of_depreciations` is a whole number. `frequency_of_depreciation` is a whole number. `next_depreciation_date` is a date; it is hidden on the form, not copied when a record is duplicated or amended. `value_after_depreciation` is a money amount in the company default currency; it is read-only, hidden on the form. `default_finance_book` is a link to Finance Book; it is read-only, hidden on the form, filled from `company.default_finance_book`. `depr_entry_posting_status` is a selection among blank, `Successful` or `Failed`; it is read-only, hidden on the form, not copied when a record is duplicated or amended. `depreciation_schedule_view` is a display area; it is hidden on the form. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset.json L240–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L240-L262) `<module>`; [asset.json L269–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L269-L289) `<module>`; [asset.json L294–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L294-L306) `<module>`; [asset.json L389–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L389-L397) `<module>`; [asset.json L440–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L440-L449) `<module>`; [asset.json L455–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L455-L468) `<module>`; [asset.json L507–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L507-L513) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-282"></a>

### E-ASSETS-282 · Asset: insurance and maintenance fields

`data-model` · trigger `document definition` · applies to Asset · confidence high

Asset record, insurance and maintenance fields. `policy_number` is a short text. `insurer` is a short text. `insured_value` is a short text. `insurance_start_date` is a date. `insurance_end_date` is a date. `comprehensive_insurance` is a short text. `maintenance_required` is a yes/no flag; it is off by default, editable after submission. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset.json L307–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L307-L321) `<module>`; [asset.json L326–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L326-L347) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-283"></a>

### E-ASSETS-283 · Asset: role permissions

`permission` · trigger `document definition` · applies to Asset · confidence high

The standard permission table of Asset grants the following, per role. Accounts User: amend, cancel, create, delete, email, export, import, print, read, run reports on, share, submit, write. Quality Manager: cancel, create, delete, email, export, print, read, run reports on, share, submit, write. Manufacturing Manager, Manufacturing User, Purchase Manager, Purchase User, Stock Manager, Stock User, Accounts Manager, System Manager: select (look up in link fields only). A role not listed gets no access from this table.

**Evidence** [asset.json L661–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L661-L722) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-284"></a>

### E-ASSETS-284 · Asset Activity: record kind and naming

`naming` · trigger `document definition` · applies to Asset Activity · confidence high

Asset Activity is a standalone document without a submission stage. The definition declares no naming expression, so the framework default or server code names the records. Users are not offered manual creation (`in_create`); the default view is List; lists sort by `creation` descending.

**Evidence** [asset_activity.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.json#L1-L16) `<module>`; [asset_activity.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.json#L75-L84) `<module>`; [asset_activity.json L107–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.json#L107-L111) `<module>`; [asset_activity.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L9-L9) `AssetActivity`

---

<a id="e-assets-285"></a>

### E-ASSETS-285 · Asset Activity: log fields

`data-model` · trigger `document definition` · applies to Asset Activity · confidence high

Asset Activity record, log fields. `asset` is a link to Asset; it is mandatory, read-only. `subject` is a short free text; it is mandatory, read-only. `date` is a date and time; it is mandatory, given the default the current moment (`now`), read-only. `user` is a link to User; it is mandatory, read-only. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_activity.json L18–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.json#L18-L29) `<module>`; [asset_activity.json L38–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.json#L38-L69) `<module>`; [asset_activity.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L9-L9) `AssetActivity`

---

<a id="e-assets-286"></a>

### E-ASSETS-286 · Asset Activity: role permissions

`permission` · trigger `document definition` · applies to Asset Activity · confidence high

The standard permission table of Asset Activity grants the following, per role. System Manager: delete, email, read, run reports on, share. Accounts User, Quality Manager: email, read, run reports on, share. A role not listed gets no access from this table.

**Evidence** [asset_activity.json L85–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.json#L85-L106) `<module>`; [asset_activity.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L9-L9) `AssetActivity`

---

<a id="e-assets-287"></a>

### E-ASSETS-287 · Asset Capitalization: record kind and naming

`naming` · trigger `document definition` · applies to Asset Capitalization · confidence high

Asset Capitalization is a submittable document with the draft, submitted and cancelled stages. Records are named from the series held in `naming_series`. Changes to records are version tracked; the users who have seen a record are tracked; the record title is taken from `title`; lists sort by `creation` descending.

**Evidence** [asset_capitalization.json L1–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L1-L51) `<module>`; [asset_capitalization.json L298–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L298-L308) `<module>`; [asset_capitalization.json L366–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L366-L374) `<module>`; [asset_capitalization.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L49-L49) `AssetCapitalization`

---

<a id="e-assets-288"></a>

### E-ASSETS-288 · Asset Capitalization: header fields

`data-model` · trigger `document definition` · applies to Asset Capitalization · confidence high

Asset Capitalization record, header fields. `naming_series` is a selection among `ACC-ASC-.YYYY.-`; it is mandatory. `title` is a short text; it is hidden on the form. `company` is a link to Company; it is mandatory, pre-filled with the value the user chose last. `posting_date` is a date; it is mandatory, given the default the current date (`Today`), not copied when a record is duplicated or amended. `posting_time` is a time; it is mandatory, given the default the current moment (`Now`), not copied when a record is duplicated or amended. `set_posting_time` is a yes/no flag; it is off by default, shown only when `doc.docstatus==0` holds. `amended_from` is a link to Asset Capitalization; it is read-only, not copied when a record is duplicated or amended. `target_asset` is a link to Asset; it is mandatory, not copied when a record is duplicated or amended. `target_asset_name` is a short text; it is read-only, filled from `target_asset.asset_name`, not copied when a record is duplicated or amended. `target_item_code` is a link to Item; it is read-only, hidden on the form, shown only when `(doc.target_item_code && !doc.__islocal)` holds. `finance_book` is a link to Finance Book. `cost_center` is a link to Cost Center. `project` is a link to Project. `target_fixed_asset_account` is a link to Account; it is read-only. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_capitalization.json L53–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L53-L85) `<module>`; [asset_capitalization.json L90–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L90-L139) `<module>`; [asset_capitalization.json L182–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L182-L187) `<module>`; [asset_capitalization.json L238–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L238-L249) `<module>`; [asset_capitalization.json L254–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L254-L260) `<module>`; [asset_capitalization.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L49-L49) `AssetCapitalization`

---

<a id="e-assets-289"></a>

### E-ASSETS-289 · Asset Capitalization: consumed rows and totals

`data-model` · trigger `document definition` · applies to Asset Capitalization · confidence high

Asset Capitalization record, consumed rows and totals. `stock_items` is a table of Asset Capitalization Stock Item rows. `asset_items` is a table of Asset Capitalization Asset Item rows. `service_items` is a table of Asset Capitalization Service Item rows. `stock_items_total` is a money amount in the company default currency; it is read-only, shown only when `doc.stock_items_total` holds. `asset_items_total` is a money amount in the company default currency; it is read-only, shown only when `doc.asset_items_total` holds. `service_items_total` is a money amount in the company default currency; it is read-only, shown only when `doc.service_items_total` holds. `total_value` is a money amount in the company default currency; it is read-only. `target_incoming_rate` is a money amount in the company default currency; it is read-only. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_capitalization.json L147–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L147-L152) `<module>`; [asset_capitalization.json L160–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L160-L181) `<module>`; [asset_capitalization.json L195–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L195-L208) `<module>`; [asset_capitalization.json L214–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L214-L220) `<module>`; [asset_capitalization.json L225–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L225-L231) `<module>`; [asset_capitalization.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L49-L49) `AssetCapitalization`

---

<a id="e-assets-290"></a>

### E-ASSETS-290 · Asset Capitalization: role permissions

`permission` · trigger `document definition` · applies to Asset Capitalization · confidence high

The standard permission table of Asset Capitalization grants the following, per role. Manufacturing Manager, Quality Manager, Accounts Manager: amend, cancel, create, delete, email, export, print, read, run reports on, share, submit, write. Accounts User: create, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_capitalization.json L309–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L309-L365) `<module>`; [asset_capitalization.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L49-L49) `AssetCapitalization`

---

<a id="e-assets-291"></a>

### E-ASSETS-291 · Asset Capitalization Asset Item: record kind and naming

`naming` · trigger `document definition` · applies to Asset Capitalization Asset Item · confidence high

Asset Capitalization Asset Item is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked.

**Evidence** [asset_capitalization_asset_item.json L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L1-L23) `<module>`; [asset_capitalization_asset_item.json L124–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L124-L132) `<module>`; [asset_capitalization_asset_item.json L132–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L132-L137) `<module>`; [asset_capitalization_asset_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.py#L8-L8) `AssetCapitalizationAssetItem`

---

<a id="e-assets-292"></a>

### E-ASSETS-292 · Asset Capitalization Asset Item: row fields

`data-model` · trigger `document definition` · applies to Asset Capitalization Asset Item · confidence high

Asset Capitalization Asset Item record, row fields. `asset` is a link to Asset; it is mandatory. `asset_name` is a short text; it is read-only, filled from `asset.asset_name`. `item_code` is a link to Item; it is mandatory, read-only, filled from `asset.item_code`. `item_name` is a short text; it is read-only. `current_asset_value` is a money amount in the company default currency; it is read-only. `asset_value` is a money amount in the company default currency; it is given the default `0`, read-only. `fixed_asset_account` is a link to Account; it is read-only. `cost_center` is a link to Cost Center. `project` is a link to Project; it is editable after submission. `finance_book` is a link to Finance Book. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_capitalization_asset_item.json L25–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L25-L40) `<module>`; [asset_capitalization_asset_item.json L45–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L45-L60) `<module>`; [asset_capitalization_asset_item.json L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L66-L74) `<module>`; [asset_capitalization_asset_item.json L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L79-L91) `<module>`; [asset_capitalization_asset_item.json L102–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.json#L102-L122) `<module>`; [asset_capitalization_asset_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_asset_item/asset_capitalization_asset_item.py#L8-L8) `AssetCapitalizationAssetItem`

---

<a id="e-assets-293"></a>

### E-ASSETS-293 · Asset Capitalization Service Item: record kind and naming

`naming` · trigger `document definition` · applies to Asset Capitalization Service Item · confidence high

Asset Capitalization Service Item is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked.

**Evidence** [asset_capitalization_service_item.json L1–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L1-L21) `<module>`; [asset_capitalization_service_item.json L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L110-L118) `<module>`; [asset_capitalization_service_item.json L118–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L118-L123) `<module>`; [asset_capitalization_service_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.py#L8-L8) `AssetCapitalizationServiceItem`

---

<a id="e-assets-294"></a>

### E-ASSETS-294 · Asset Capitalization Service Item: row fields

`data-model` · trigger `document definition` · applies to Asset Capitalization Service Item · confidence high

Asset Capitalization Service Item record, row fields. `item_code` is a link to Item. `item_name` is a short text; it is read-only, filled from `item_code.item_name`. `expense_account` is a link to Account; it is mandatory. `qty` is a decimal number; it is given the default `1`, not allowed to be negative. `uom` is a link to UOM; it is filled from `item_code.stock_uom`. `rate` is a money amount in the company default currency. `amount` is a money amount in the company default currency; it is given the default `0`, read-only. `cost_center` is a link to Cost Center. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_capitalization_service_item.json L23–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L23-L37) `<module>`; [asset_capitalization_service_item.json L42–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L42-L49) `<module>`; [asset_capitalization_service_item.json L55–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L55-L72) `<module>`; [asset_capitalization_service_item.json L77–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L77-L92) `<module>`; [asset_capitalization_service_item.json L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.json#L99-L104) `<module>`; [asset_capitalization_service_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_service_item/asset_capitalization_service_item.py#L8-L8) `AssetCapitalizationServiceItem`

---

<a id="e-assets-295"></a>

### E-ASSETS-295 · Asset Capitalization Stock Item: record kind and naming

`naming` · trigger `document definition` · applies to Asset Capitalization Stock Item · confidence high

Asset Capitalization Stock Item is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked.

**Evidence** [asset_capitalization_stock_item.json L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L1-L31) `<module>`; [asset_capitalization_stock_item.json L184–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L184-L193) `<module>`; [asset_capitalization_stock_item.json L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L193-L199) `<module>`; [asset_capitalization_stock_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.py#L8-L8) `AssetCapitalizationStockItem`

---

<a id="e-assets-296"></a>

### E-ASSETS-296 · Asset Capitalization Stock Item: row fields

`data-model` · trigger `document definition` · applies to Asset Capitalization Stock Item · confidence high

Asset Capitalization Stock Item record, row fields. `item_code` is a link to Item; it is mandatory. `item_name` is a short text; it is read-only, filled from `item_code.item_name`. `warehouse` is a link to Warehouse; it is mandatory. `stock_qty` is a decimal number; it is not allowed to be negative. `stock_uom` is a link to UOM; it is mandatory, read-only, filled from `item_code.stock_uom`. `actual_qty` is a decimal number; it is read-only, not copied when a record is duplicated or amended. `valuation_rate` is a money amount in the company default currency; it is read-only. `amount` is a money amount in the company default currency; it is given the default `0`, read-only. `cost_center` is a link to Cost Center. `purchase_receipt_item` is a short text; it is hidden on the form. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_capitalization_stock_item.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L37-L44) `<module>`; [asset_capitalization_stock_item.json L59–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L59-L77) `<module>`; [asset_capitalization_stock_item.json L82–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L82-L98) `<module>`; [asset_capitalization_stock_item.json L115–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L115-L136) `<module>`; [asset_capitalization_stock_item.json L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L143-L148) `<module>`; [asset_capitalization_stock_item.json L177–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L177-L182) `<module>`; [asset_capitalization_stock_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.py#L8-L8) `AssetCapitalizationStockItem`

---

<a id="e-assets-297"></a>

### E-ASSETS-297 · Asset Capitalization Stock Item: serial and batch fields

`data-model` · trigger `document definition` · applies to Asset Capitalization Stock Item · confidence high

Asset Capitalization Stock Item record, serial and batch fields. `use_serial_batch_fields` is a yes/no flag; it is off by default. `serial_and_batch_bundle` is a link to Serial and Batch Bundle; it is shown only when `doc.use_serial_batch_fields === 0 || doc.docstatus === 1` holds, not copied when a record is duplicated or amended. `serial_no` is a free text; it is shown only when `doc.use_serial_batch_fields === 1` holds. `batch_no` is a link to Batch; it is shown only when `doc.use_serial_batch_fields === 1` holds, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_capitalization_stock_item.json L45–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L45-L53) `<module>`; [asset_capitalization_stock_item.json L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L108-L114) `<module>`; [asset_capitalization_stock_item.json L153–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L153-L167) `<module>`; [asset_capitalization_stock_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.py#L8-L8) `AssetCapitalizationStockItem`

---

<a id="e-assets-298"></a>

### E-ASSETS-298 · Asset Category: record kind and naming

`naming` · trigger `document definition` · applies to Asset Category · confidence high

Asset Category is a standalone document without a submission stage. Records are named after the value of `asset_category_name`. Changes to records are version tracked; records may be bulk imported; records may be renamed; record names appear in global search; lists sort by `creation` descending.

**Evidence** [asset_category.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L1-L22) `<module>`; [asset_category.json L77–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L77-L84) `<module>`; [asset_category.json L127–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L127-L134) `<module>`; [asset_category.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L20-L20) `AssetCategory`

---

<a id="e-assets-299"></a>

### E-ASSETS-299 · Asset Category: fields

`data-model` · trigger `document definition` · applies to Asset Category · confidence high

Asset Category record, fields. `asset_category_name` is a short text; it is mandatory, unique across records. `finance_books` is a table of Asset Finance Book rows. `accounts` is a table of Asset Category Account rows; it is mandatory. `enable_cwip_accounting` is a yes/no flag; it is off by default. `non_depreciable_category` is a yes/no flag; it is off by default. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_category.json L24–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L24-L31) `<module>`; [asset_category.json L41–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L41-L46) `<module>`; [asset_category.json L52–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L52-L58) `<module>`; [asset_category.json L64–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L64-L75) `<module>`; [asset_category.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L20-L20) `AssetCategory`

---

<a id="e-assets-300"></a>

### E-ASSETS-300 · Asset Category: role permissions

`permission` · trigger `document definition` · applies to Asset Category · confidence high

The standard permission table of Asset Category grants the following, per role. Accounts User, Accounts Manager: create, delete, email, export, import, print, read, run reports on, share, write. Quality Manager: create, delete, email, export, print, read, run reports on, share, write. Item Manager: select (look up in link fields only). A role not listed gets no access from this table.

**Evidence** [asset_category.json L85–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.json#L85-L126) `<module>`; [asset_category.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L20-L20) `AssetCategory`

---

<a id="e-assets-301"></a>

### E-ASSETS-301 · Asset Category Account: record kind and naming

`naming` · trigger `document definition` · applies to Asset Category Account · confidence high

Asset Category Account is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked.

**Evidence** [asset_category_account.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category_account/asset_category_account.json#L1-L13) `<module>`; [asset_category_account.json L61–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category_account/asset_category_account.json#L61-L68) `<module>`; [asset_category_account.json L68–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category_account/asset_category_account.json#L68-L73) `<module>`; [asset_category_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category_account/asset_category_account.py#L8-L8) `AssetCategoryAccount`

---

<a id="e-assets-302"></a>

### E-ASSETS-302 · Asset Category Account: row fields

`data-model` · trigger `document definition` · applies to Asset Category Account · confidence high

Asset Category Account record, row fields. `company_name` is a link to Company; it is mandatory, pre-filled with the value the user chose last. `fixed_asset_account` is a link to Account; it is mandatory. `accumulated_depreciation_account` is a link to Account. `depreciation_expense_account` is a link to Account. `capital_work_in_progress_account` is a link to Account. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_category_account.json L15–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category_account/asset_category_account.json#L15-L59) `<module>`; [asset_category_account.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category_account/asset_category_account.py#L8-L8) `AssetCategoryAccount`

---

<a id="e-assets-303"></a>

### E-ASSETS-303 · Asset Depreciation Schedule: record kind and naming

`naming` · trigger `document definition` · applies to Asset Depreciation Schedule · confidence high

Asset Depreciation Schedule is a submittable document with the draft, submitted and cancelled stages. Records are named from the series held in `naming_series`. Records may be renamed; lists sort by `creation` descending.

**Evidence** [asset_depreciation_schedule.json L1–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L1-L37) `<module>`; [asset_depreciation_schedule.json L217–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L217-L227) `<module>`; [asset_depreciation_schedule.json L257–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L257-L262) `<module>`; [asset_depreciation_schedule.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L19-L19) `AssetDepreciationSchedule`

---

<a id="e-assets-304"></a>

### E-ASSETS-304 · Asset Depreciation Schedule: header fields

`data-model` · trigger `document definition` · applies to Asset Depreciation Schedule · confidence high

Asset Depreciation Schedule record, header fields. `naming_series` is a selection among `ACC-ADS-.YYYY.-`. `asset` is a link to Asset; it is mandatory, limited in its picker to records whose `docstatus` is below 2. `company` is a link to Company; it is read-only, filled from `asset.company`. `amended_from` is a link to Asset Depreciation Schedule; it is read-only, not copied when a record is duplicated or amended. `finance_book` is a link to Finance Book. `finance_book_id` is a whole number; it is read-only, hidden on the form. `status` is a selection among `Draft`, `Active` or `Cancelled`; it is read-only, hidden on the form. `notes` is a short free text; it is read-only. `depreciation_schedule` is a table of Depreciation Schedule rows. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_depreciation_schedule.json L39–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L39-L62) `<module>`; [asset_depreciation_schedule.json L73–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L73-L78) `<module>`; [asset_depreciation_schedule.json L110–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L110-L115) `<module>`; [asset_depreciation_schedule.json L123–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L123-L136) `<module>`; [asset_depreciation_schedule.json L151–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L151-L158) `<module>`; [asset_depreciation_schedule.json L193–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L193-L200) `<module>`; [asset_depreciation_schedule.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L19-L19) `AssetDepreciationSchedule`

---

<a id="e-assets-305"></a>

### E-ASSETS-305 · Asset Depreciation Schedule: depreciation terms

`data-model` · trigger `document definition` · applies to Asset Depreciation Schedule · confidence high

Asset Depreciation Schedule record, depreciation terms. `depreciation_method` is a selection among blank, `Straight Line`, `Double Declining Balance`, `Written Down Value` or `Manual`; it is read-only. `rate_of_depreciation` is a percentage; it is read-only, shown only when `doc.depreciation_method == 'Written Down Value'` holds. `total_number_of_depreciations` is a whole number; it is read-only, shown only when `total_number_of_depreciations` has a value. `frequency_of_depreciation` is a whole number; it is read-only, shown only when `frequency_of_depreciation` has a value. `expected_value_after_useful_life` is a money amount in the company default currency; it is read-only. `opening_accumulated_depreciation` is a money amount in the company default currency; it is read-only, hidden on the form. `opening_number_of_booked_depreciations` is a whole number; it is read-only, hidden on the form. `daily_prorata_based` is a yes/no flag; it is off by default, read-only, shown only when `doc.depreciation_method == "Straight Line" || doc.depreciation_method == "Manual"` holds. `shift_based` is a yes/no flag; it is off by default, read-only, shown only when `doc.depreciation_method == "Straight Line"` holds. `value_after_depreciation` is a money amount; it is read-only. `net_purchase_amount` is a money amount in the company default currency; it is read-only, hidden on the form. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_depreciation_schedule.json L79–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L79-L93) `<module>`; [asset_depreciation_schedule.json L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L98-L104) `<module>`; [asset_depreciation_schedule.json L137–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L137-L150) `<module>`; [asset_depreciation_schedule.json L159–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L159-L192) `<module>`; [asset_depreciation_schedule.json L201–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L201-L215) `<module>`; [asset_depreciation_schedule.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L19-L19) `AssetDepreciationSchedule`

---

<a id="e-assets-306"></a>

### E-ASSETS-306 · Asset Depreciation Schedule: role permissions

`permission` · trigger `document definition` · applies to Asset Depreciation Schedule · confidence high

The standard permission table of Asset Depreciation Schedule grants the following, per role. Accounts User: amend, cancel, create, delete, email, export, print, read, run reports on, share, submit, write. Quality Manager: cancel, create, delete, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_depreciation_schedule.json L228–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.json#L228-L256) `<module>`; [asset_depreciation_schedule.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L19-L19) `AssetDepreciationSchedule`

---

<a id="e-assets-307"></a>

### E-ASSETS-307 · Asset Finance Book: record kind and naming

`naming` · trigger `document definition` · applies to Asset Finance Book · confidence high

Asset Finance Book is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked; a short quick-entry form is enabled.

**Evidence** [asset_finance_book.json L1–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L1-L26) `<module>`; [asset_finance_book.json L162–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L162-L170) `<module>`; [asset_finance_book.json L170–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L170-L176) `<module>`; [asset_finance_book.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.py#L8-L8) `AssetFinanceBook`

---

<a id="e-assets-308"></a>

### E-ASSETS-308 · Asset Finance Book: row fields

`data-model` · trigger `document definition` · applies to Asset Finance Book · confidence high

Asset Finance Book record, row fields. `finance_book` is a link to Finance Book. `depreciation_method` is a selection among blank, `Straight Line`, `Double Declining Balance`, `Written Down Value` or `Manual`; it is mandatory. `total_number_of_depreciations` is a whole number; it is mandatory. `frequency_of_depreciation` is a whole number; it is mandatory. `depreciation_start_date` is a date; it is mandatory when `parent.doctype == 'Asset'` holds. `expected_value_after_useful_life` is a money amount in the company default currency; it is given the default `0`, shown only when `parent.doctype == 'Asset'` holds. `salvage_value_percentage` is a percentage. `rate_of_depreciation` is a percentage; it is shown only when `doc.depreciation_method == 'Written Down Value'` holds, mandatory when `doc.depreciation_method == 'Written Down Value'` holds, not copied when a record is duplicated or amended. `is_rate_of_depreciation_entered` is a yes/no flag; it is off by default, read-only, hidden on the form, not copied when a record is duplicated or amended. `daily_prorata_based` is a yes/no flag; it is off by default. `shift_based` is a yes/no flag; it is off by default, shown only when `doc.depreciation_method == "Straight Line"` holds. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_finance_book.json L28–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L28-L51) `<module>`; [asset_finance_book.json L56–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L56-L80) `<module>`; [asset_finance_book.json L101–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L101-L135) `<module>`; [asset_finance_book.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.py#L8-L8) `AssetFinanceBook`

---

<a id="e-assets-309"></a>

### E-ASSETS-309 · Asset Finance Book: computed value fields

`data-model` · trigger `document definition` · applies to Asset Finance Book · confidence high

Asset Finance Book record, computed value fields. `value_after_depreciation` is a money amount in the company default currency; it is read-only, not copied when a record is duplicated or amended. `value_adjustment_amount` is a money amount in the company default currency; it is read-only, shown only when `value_adjustment_amount` has a value, not copied when a record is duplicated or amended. `total_number_of_booked_depreciations` is a whole number; it is given the default `0`, read-only, shown only when `total_number_of_booked_depreciations` has a value, not copied when a record is duplicated or amended. `increase_in_asset_life` is a whole number; it is read-only, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_finance_book.json L81–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L81-L100) `<module>`; [asset_finance_book.json L136–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L136-L144) `<module>`; [asset_finance_book.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.json#L153-L160) `<module>`; [asset_finance_book.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_finance_book/asset_finance_book.py#L8-L8) `AssetFinanceBook`

---

<a id="e-assets-310"></a>

### E-ASSETS-310 · Asset Maintenance: record kind and naming

`naming` · trigger `document definition` · applies to Asset Maintenance · confidence high

Asset Maintenance is a standalone document without a submission stage. Records are named after the value of `asset_name`. Changes to records are version tracked; lists sort by `creation` descending.

**Evidence** [asset_maintenance.json L1–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L1-L24) `<module>`; [asset_maintenance.json L109–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L109-L116) `<module>`; [asset_maintenance.json L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L141-L146) `<module>`; [asset_maintenance.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L12-L12) `AssetMaintenance`

---

<a id="e-assets-311"></a>

### E-ASSETS-311 · Asset Maintenance: fields

`data-model` · trigger `document definition` · applies to Asset Maintenance · confidence high

Asset Maintenance record, fields. `asset_name` is a link to Asset; it is mandatory, unique across records. `asset_category` is a link to Asset Category; it is read-only, filled from `asset_name.asset_category`. `item_code` is a display-only value; it is read-only, filled from `asset_name.item_code`. `item_name` is a display-only value; it is read-only, filled from `asset_name.item_name`. `company` is a link to Company; it is mandatory. `maintenance_team` is a link to Asset Maintenance Team; it is mandatory. `maintenance_manager` is a short text; it is read-only, hidden on the form, filled from `maintenance_team.maintenance_manager`. `maintenance_manager_name` is a display-only value; it is read-only, filled from `maintenance_team.maintenance_manager_name`. `asset_maintenance_tasks` is a table of Asset Maintenance Task rows; it is mandatory. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_maintenance.json L26–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L26-L54) `<module>`; [asset_maintenance.json L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L59-L65) `<module>`; [asset_maintenance.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L70-L77) `<module>`; [asset_maintenance.json L82–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L82-L95) `<module>`; [asset_maintenance.json L101–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L101-L107) `<module>`; [asset_maintenance.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L12-L12) `AssetMaintenance`

---

<a id="e-assets-312"></a>

### E-ASSETS-312 · Asset Maintenance: role permissions

`permission` · trigger `document definition` · applies to Asset Maintenance · confidence high

The standard permission table of Asset Maintenance grants the following, per role. Quality Manager, Manufacturing User: create, delete, email, export, print, read, run reports on, share, write. A role not listed gets no access from this table.

**Evidence** [asset_maintenance.json L117–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.json#L117-L140) `<module>`; [asset_maintenance.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L12-L12) `AssetMaintenance`

---

<a id="e-assets-313"></a>

### E-ASSETS-313 · Asset Maintenance Log: record kind and naming

`naming` · trigger `document definition` · applies to Asset Maintenance Log · confidence high

Asset Maintenance Log is a submittable document with the draft, submitted and cancelled stages. Records are named from the series held in `naming_series`. Changes to records are version tracked; the users who have seen a record are tracked; lists sort by `creation` descending.

**Evidence** [asset_maintenance_log.json L1–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L1-L35) `<module>`; [asset_maintenance_log.json L182–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L182-L192) `<module>`; [asset_maintenance_log.json L208–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L208-L214) `<module>`; [asset_maintenance_log.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L15-L15) `AssetMaintenanceLog`

---

<a id="e-assets-314"></a>

### E-ASSETS-314 · Asset Maintenance Log: plan and task fields

`data-model` · trigger `document definition` · applies to Asset Maintenance Log · confidence high

Asset Maintenance Log record, plan and task fields. `naming_series` is a selection among `ACC-AML-.YYYY.-`; it is mandatory. `asset_maintenance` is a link to Asset Maintenance. `asset_name` is a display-only value; it is read-only, filled from `asset_maintenance.asset_name`. `item_code` is a display-only value; it is read-only, filled from `asset_maintenance.item_code`. `item_name` is a display-only value; it is read-only, filled from `asset_maintenance.item_name`. `task` is a link to Asset Maintenance Task. `task_name` is a short text; it is read-only, filled from `task.maintenance_task`. `maintenance_type` is a display-only value; it is read-only, filled from `task.maintenance_type`. `periodicity` is a short text; it is read-only, filled from `task.periodicity`. `assign_to_name` is a display-only value; it is read-only, filled from `task.assign_to_name`. `task_assignee_email` is a short text; it is read-only. `due_date` is a date; it is read-only, filled from `task.next_due_date`. `amended_from` is a link to Asset Maintenance Log; it is read-only, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_maintenance_log.json L37–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L37-L55) `<module>`; [asset_maintenance_log.json L60–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L60-L71) `<module>`; [asset_maintenance_log.json L77–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L77-L101) `<module>`; [asset_maintenance_log.json L106–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L106-L113) `<module>`; [asset_maintenance_log.json L158–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L158-L180) `<module>`; [asset_maintenance_log.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L15-L15) `AssetMaintenanceLog`

---

<a id="e-assets-315"></a>

### E-ASSETS-315 · Asset Maintenance Log: completion fields

`data-model` · trigger `document definition` · applies to Asset Maintenance Log · confidence high

Asset Maintenance Log record, completion fields. `maintenance_status` is a selection among `Planned`, `Completed`, `Cancelled` or `Overdue`; it is mandatory. `completion_date` is a date. `has_certificate` is a yes/no flag; it is off by default, filled from `task.certificate_required`. `certificate_attachement` is a file attachment; it is shown only when `doc.has_certificate` holds. `description` is a display-only value; it is read-only, filled from `task.description`. `actions_performed` is a formatted text; it is editable after submission. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_maintenance_log.json L114–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L114-L147) `<module>`; [asset_maintenance_log.json L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L152-L157) `<module>`; [asset_maintenance_log.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L15-L15) `AssetMaintenanceLog`

---

<a id="e-assets-316"></a>

### E-ASSETS-316 · Asset Maintenance Log: role permissions

`permission` · trigger `document definition` · applies to Asset Maintenance Log · confidence high

The standard permission table of Asset Maintenance Log grants the following, per role. Manufacturing User: amend, cancel, create, delete, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_maintenance_log.json L193–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.json#L193-L207) `<module>`; [asset_maintenance_log.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L15-L15) `AssetMaintenanceLog`

---

<a id="e-assets-317"></a>

### E-ASSETS-317 · Asset Maintenance Task: record kind and naming

`naming` · trigger `document definition` · applies to Asset Maintenance Task · confidence high

Asset Maintenance Task is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. A short quick-entry form is enabled.

**Evidence** [asset_maintenance_task.json L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L1-L29) `<module>`; [asset_maintenance_task.json L145–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L145-L152) `<module>`; [asset_maintenance_task.json L152–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L152-L157) `<module>`; [asset_maintenance_task.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.py#L8-L8) `AssetMaintenanceTask`

---

<a id="e-assets-318"></a>

### E-ASSETS-318 · Asset Maintenance Task: row fields

`data-model` · trigger `document definition` · applies to Asset Maintenance Task · confidence high

Asset Maintenance Task record, row fields. `maintenance_task` is a short text; it is mandatory. `maintenance_type` is a selection among `Preventive Maintenance` or `Calibration`. `maintenance_status` is a selection among `Planned`, `Overdue` or `Cancelled`; it is mandatory. `start_date` is a date; it is mandatory, given the default the current date (`Today`). `periodicity` is a selection among blank, `Daily`, `Weekly`, `Monthly`, `Quarterly`, `Half-yearly`, `Yearly`, `2 Yearly` or `3 Yearly`; it is mandatory. `end_date` is a date. `certificate_required` is a yes/no flag; it is off by default, settable only once. `assign_to` is a link to User. `assign_to_name` is a display-only value; it is read-only, filled from `assign_to.full_name`. `next_due_date` is a date. `last_completion_date` is a date. `description` is a formatted text. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_maintenance_task.json L31–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L31-L45) `<module>`; [asset_maintenance_task.json L50–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L50-L57) `<module>`; [asset_maintenance_task.json L62–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L62-L76) `<module>`; [asset_maintenance_task.json L81–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L81-L93) `<module>`; [asset_maintenance_task.json L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L98-L104) `<module>`; [asset_maintenance_task.json L109–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L109-L114) `<module>`; [asset_maintenance_task.json L119–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L119-L124) `<module>`; [asset_maintenance_task.json L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L129-L134) `<module>`; [asset_maintenance_task.json L139–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.json#L139-L143) `<module>`; [asset_maintenance_task.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_task/asset_maintenance_task.py#L8-L8) `AssetMaintenanceTask`

---

<a id="e-assets-319"></a>

### E-ASSETS-319 · Asset Maintenance Team: record kind and naming

`naming` · trigger `document definition` · applies to Asset Maintenance Team · confidence high

Asset Maintenance Team is a standalone document without a submission stage. Records are named after the value of `maintenance_team_name`. Changes to records are version tracked; a short quick-entry form is enabled; lists sort by `creation` descending.

**Evidence** [asset_maintenance_team.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L1-L18) `<module>`; [asset_maintenance_team.json L64–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L64-L72) `<module>`; [asset_maintenance_team.json L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L89-L95) `<module>`; [asset_maintenance_team.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L9-L9) `AssetMaintenanceTeam`

---

<a id="e-assets-320"></a>

### E-ASSETS-320 · Asset Maintenance Team: fields

`data-model` · trigger `document definition` · applies to Asset Maintenance Team · confidence high

Asset Maintenance Team record, fields. `maintenance_team_name` is a short text; it is mandatory, unique across records. `maintenance_manager` is a link to User. `maintenance_manager_name` is a display-only value; it is read-only, filled from `maintenance_manager.full_name`. `company` is a link to Company; it is mandatory. `maintenance_team_members` is a table of Maintenance Team Member rows; it is mandatory. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_maintenance_team.json L20–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L20-L39) `<module>`; [asset_maintenance_team.json L44–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L44-L50) `<module>`; [asset_maintenance_team.json L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L56-L62) `<module>`; [asset_maintenance_team.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L9-L9) `AssetMaintenanceTeam`

---

<a id="e-assets-321"></a>

### E-ASSETS-321 · Asset Maintenance Team: role permissions

`permission` · trigger `document definition` · applies to Asset Maintenance Team · confidence high

The standard permission table of Asset Maintenance Team grants the following, per role. Manufacturing User: create, delete, email, export, print, read, run reports on, share, write. Quality Manager: select (look up in link fields only). A role not listed gets no access from this table.

**Evidence** [asset_maintenance_team.json L73–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.json#L73-L88) `<module>`; [asset_maintenance_team.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L9-L9) `AssetMaintenanceTeam`

---

<a id="e-assets-322"></a>

### E-ASSETS-322 · Asset Movement: record kind and naming

`naming` · trigger `document definition` · applies to Asset Movement · confidence high

Asset Movement is a submittable document with the draft, submitted and cancelled stages. Records are named by the format `ACC-ASM-{YYYY}-{#####}`, that is a fixed prefix, the year and a five-place counter. Records may be bulk imported; lists sort by `creation` descending.

**Evidence** [asset_movement.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L1-L22) `<module>`; [asset_movement.json L99–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L99-L110) `<module>`; [asset_movement.json L156–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L156-L161) `<module>`; [asset_movement.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L17-L17) `AssetMovement`

---

<a id="e-assets-323"></a>

### E-ASSETS-323 · Asset Movement: fields

`data-model` · trigger `document definition` · applies to Asset Movement · confidence high

Asset Movement record, fields. `company` is a link to Company; it is mandatory, pre-filled with the value the user chose last. `purpose` is a selection among blank, `Issue`, `Receipt`, `Transfer` or `Transfer and Issue`; it is mandatory. `transaction_date` is a date and time; it is mandatory, given the default the current moment (`Now`). `reference_doctype` is a link to DocType; it is not copied when a record is duplicated or amended. `reference_name` is a link whose target type is named by `reference_doctype`; it is not copied when a record is duplicated or amended. `amended_from` is a link to Asset Movement; it is read-only, not copied when a record is duplicated or amended. `assets` is a table of Asset Movement Item rows; it is mandatory. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_movement.json L24–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L24-L49) `<module>`; [asset_movement.json L60–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L60-L82) `<module>`; [asset_movement.json L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L87-L93) `<module>`; [asset_movement.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L17-L17) `AssetMovement`

---

<a id="e-assets-324"></a>

### E-ASSETS-324 · Asset Movement: role permissions

`permission` · trigger `document definition` · applies to Asset Movement · confidence high

The standard permission table of Asset Movement grants the following, per role. System Manager, Accounts Manager, Stock Manager: amend, cancel, create, delete, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_movement.json L111–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L111-L155) `<module>`; [asset_movement.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L17-L17) `AssetMovement`

---

<a id="e-assets-325"></a>

### E-ASSETS-325 · Asset Movement Item: record kind and naming

`naming` · trigger `document definition` · applies to Asset Movement Item · confidence high

Asset Movement Item is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked; rows may be bulk edited; a short quick-entry form is enabled.

**Evidence** [asset_movement_item.json L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.json#L1-L17) `<module>`; [asset_movement_item.json L77–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.json#L77-L84) `<module>`; [asset_movement_item.json L84–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.json#L84-L90) `<module>`; [asset_movement_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.py#L9-L9) `AssetMovementItem`

---

<a id="e-assets-326"></a>

### E-ASSETS-326 · Asset Movement Item: row fields

`data-model` · trigger `document definition` · applies to Asset Movement Item · confidence high

Asset Movement Item record, row fields. `asset` is a link to Asset; it is mandatory. `asset_name` is a short text; it is read-only, filled from `asset.asset_name`. `source_location` is a link to Location. `target_location` is a link to Location. `from_employee` is a link to Employee; it is not restricted by user permissions on the linked record. `to_employee` is a link to Employee; it is not restricted by user permissions on the linked record. `company` is a link to Company; it is read-only, hidden on the form. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_movement_item.json L19–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.json#L19-L63) `<module>`; [asset_movement_item.json L68–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.json#L68-L75) `<module>`; [asset_movement_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement_item/asset_movement_item.py#L9-L9) `AssetMovementItem`

---

<a id="e-assets-327"></a>

### E-ASSETS-327 · Asset Repair: record kind and naming

`naming` · trigger `document definition` · applies to Asset Repair · confidence high

Asset Repair is a submittable document with the draft, submitted and cancelled stages. Records are named from the series held in `naming_series`. Changes to records are version tracked; the users who have seen a record are tracked; records may be bulk imported; the record title is taken from `asset_name`; lists sort by `creation` descending. The connections shown on a record are Stock Entry (matched on `asset_repair`).

**Evidence** [asset_repair.json L1–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L1-L51) `<module>`; [asset_repair.json L283–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L283-L298) `<module>`; [asset_repair.json L354–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L354-L362) `<module>`; [asset_repair.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L24-L24) `AssetRepair`

---

<a id="e-assets-328"></a>

### E-ASSETS-328 · Asset Repair: header and status fields

`data-model` · trigger `document definition` · applies to Asset Repair · confidence high

Asset Repair record, header and status fields. `naming_series` is a selection among `ACC-ASR-.YYYY.-`; it is mandatory. `asset` is a link to Asset; it is mandatory, limited in its picker to records whose `status` is not `Work In Progress`, `Capitalized`, `Sold`, `Scrapped` or `Cancelled`. `asset_name` is a display-only value; it is read-only, filled from `asset.asset_name`. `company` is a link to Company; it is filled from `asset.company`. `failure_date` is a date and time; it is mandatory. `completion_date` is a date and time; it is shown only when `doc.repair_status=="Completed"` holds, mandatory when `doc.repair_status=="Completed"` holds, not copied when a record is duplicated or amended. `repair_status` is a selection among `Pending`, `Completed` or `Cancelled`; it is given the default `Pending`, not copied when a record is duplicated or amended. `downtime` is a short text; it is read-only. `description` is a long free text. `actions_performed` is a long free text. `amended_from` is a link to Asset Repair; it is read-only, not copied when a record is duplicated or amended. `cost_center` is a link to Cost Center; it is filled from `company.cost_center`. `project` is a link to Project. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_repair.json L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L53-L59) `<module>`; [asset_repair.json L64–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L64-L87) `<module>`; [asset_repair.json L93–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L93-L97) `<module>`; [asset_repair.json L102–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L102-L113) `<module>`; [asset_repair.json L121–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L121-L145) `<module>`; [asset_repair.json L165–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L165-L177) `<module>`; [asset_repair.json L212–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L212-L218) `<module>`; [asset_repair.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L24-L24) `AssetRepair`

---

<a id="e-assets-329"></a>

### E-ASSETS-329 · Asset Repair: cost and capitalisation fields

`data-model` · trigger `document definition` · applies to Asset Repair · confidence high

Asset Repair record, cost and capitalisation fields. `capitalize_repair_cost` is a yes/no flag; it is off by default, shown only when `!doc.__islocal` holds. `invoices` is a table of Asset Repair Purchase Invoice rows; it is mandatory when `doc.repair_status == 'Completed' && doc.repair_cost > 0` holds, not copied when a record is duplicated or amended. `stock_items` is a table of Asset Repair Consumed Item rows; it is mandatory when `stock_consumption` has a value. `repair_cost` is a money amount; it is given the default `0`, read-only. `consumed_items_cost` is a money amount; it is shown only when `doc.consumed_items_cost` holds. `total_repair_cost` is a money amount; it is read-only. `increase_in_asset_life` is a whole number; it is shown only when `capitalize_repair_cost` has a value, not copied when a record is duplicated or amended. `asset_value_updated` is a yes/no flag; it is off by default, read-only, hidden on the form, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_repair.json L114–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L114-L120) `<module>`; [asset_repair.json L146–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L146-L152) `<module>`; [asset_repair.json L158–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L158-L164) `<module>`; [asset_repair.json L189–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L189-L211) `<module>`; [asset_repair.json L219–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L219-L226) `<module>`; [asset_repair.json L260–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L260-L265) `<module>`; [asset_repair.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L24-L24) `AssetRepair`

---

<a id="e-assets-330"></a>

### E-ASSETS-330 · Asset Repair: role permissions

`permission` · trigger `document definition` · applies to Asset Repair · confidence high

The standard permission table of Asset Repair grants the following, per role. Manufacturing Manager, Quality Manager: amend, cancel, create, delete, email, export, import, print, read, run reports on, share, submit, write. Manufacturing User: create, email, export, print, read, run reports on, share, write. Accounts User: create, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_repair.json L299–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L299-L353) `<module>`; [asset_repair.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L24-L24) `AssetRepair`

---

<a id="e-assets-331"></a>

### E-ASSETS-331 · Asset Repair Consumed Item: record kind and naming

`naming` · trigger `document definition` · applies to Asset Repair Consumed Item · confidence high

Asset Repair Consumed Item is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked.

**Evidence** [asset_repair_consumed_item.json L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.json#L1-L17) `<module>`; [asset_repair_consumed_item.json L77–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.json#L77-L85) `<module>`; [asset_repair_consumed_item.json L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.json#L85-L91) `<module>`; [asset_repair_consumed_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.py#L8-L8) `AssetRepairConsumedItem`

---

<a id="e-assets-332"></a>

### E-ASSETS-332 · Asset Repair Consumed Item: row fields

`data-model` · trigger `document definition` · applies to Asset Repair Consumed Item · confidence high

Asset Repair Consumed Item record, row fields. `item_code` is a link to Item; it is mandatory. `warehouse` is a link to Warehouse; it is mandatory. `consumed_quantity` is a short text. `valuation_rate` is a money amount. `total_value` is a money amount; it is read-only. `serial_no` is a short free text; it is hidden on the form. `serial_and_batch_bundle` is a link to Serial and Batch Bundle. `pick_serial_and_batch` is a button. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_repair_consumed_item.json L19–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.json#L19-L71) `<module>`; [asset_repair_consumed_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_consumed_item/asset_repair_consumed_item.py#L8-L8) `AssetRepairConsumedItem`

---

<a id="e-assets-333"></a>

### E-ASSETS-333 · Asset Repair Purchase Invoice: record kind and naming

`naming` · trigger `document definition` · applies to Asset Repair Purchase Invoice · confidence high

Asset Repair Purchase Invoice is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Records may be renamed.

**Evidence** [asset_repair_purchase_invoice.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_purchase_invoice/asset_repair_purchase_invoice.json#L1-L12) `<module>`; [asset_repair_purchase_invoice.json L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_purchase_invoice/asset_repair_purchase_invoice.json#L39-L47) `<module>`; [asset_repair_purchase_invoice.json L47–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_purchase_invoice/asset_repair_purchase_invoice.json#L47-L52) `<module>`; [asset_repair_purchase_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_purchase_invoice/asset_repair_purchase_invoice.py#L8-L8) `AssetRepairPurchaseInvoice`

---

<a id="e-assets-334"></a>

### E-ASSETS-334 · Asset Repair Purchase Invoice: row fields

`data-model` · trigger `document definition` · applies to Asset Repair Purchase Invoice · confidence high

Asset Repair Purchase Invoice record, row fields. `purchase_invoice` is a link to Purchase Invoice. `expense_account` is a link to Account; it is mandatory. `repair_cost` is a money amount in the company default currency; it is mandatory, not allowed to be negative. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_repair_purchase_invoice.json L14–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_purchase_invoice/asset_repair_purchase_invoice.json#L14-L37) `<module>`; [asset_repair_purchase_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair_purchase_invoice/asset_repair_purchase_invoice.py#L8-L8) `AssetRepairPurchaseInvoice`

---

<a id="e-assets-335"></a>

### E-ASSETS-335 · Asset Shift Allocation: record kind and naming

`naming` · trigger `document definition` · applies to Asset Shift Allocation · confidence high

Asset Shift Allocation is a submittable document with the draft, submitted and cancelled stages. Records are named from the series held in `naming_series`. Lists sort by `creation` descending.

**Evidence** [asset_shift_allocation.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L1-L20) `<module>`; [asset_shift_allocation.json L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L90-L100) `<module>`; [asset_shift_allocation.json L128–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L128-L132) `<module>`; [asset_shift_allocation.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L25-L25) `AssetShiftAllocation`

---

<a id="e-assets-336"></a>

### E-ASSETS-336 · Asset Shift Allocation: fields

`data-model` · trigger `document definition` · applies to Asset Shift Allocation · confidence high

Asset Shift Allocation record, fields. `naming_series` is a selection among `ACC-ASA-.YYYY.-`; it is mandatory. `asset` is a link to Asset; it is mandatory. `finance_book` is a link to Finance Book. `previous_depreciation_schedule` is a link to Asset Depreciation Schedule; it is read-only, not copied when a record is duplicated or amended, used to keep the schedule this allocation replaced so that cancelling the allocation can restore it. `depreciation_schedule` is a table of Depreciation Schedule rows; it is read-only, not copied when a record is duplicated or amended. `amended_from` is a link to Asset Shift Allocation; it is read-only, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_shift_allocation.json L26–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L26-L43) `<module>`; [asset_shift_allocation.json L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L48-L63) `<module>`; [asset_shift_allocation.json L70–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L70-L84) `<module>`; [asset_shift_allocation.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L25-L25) `AssetShiftAllocation`

---

<a id="e-assets-337"></a>

### E-ASSETS-337 · Asset Shift Allocation: role permissions

`permission` · trigger `document definition` · applies to Asset Shift Allocation · confidence high

The standard permission table of Asset Shift Allocation grants the following, per role. System Manager: create, delete, email, export, print, read, run reports on, share, write. Accounts User: amend, cancel, create, delete, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_shift_allocation.json L101–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L101-L127) `<module>`; [asset_shift_allocation.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L25-L25) `AssetShiftAllocation`

---

<a id="e-assets-338"></a>

### E-ASSETS-338 · Asset Shift Factor: record kind and naming

`naming` · trigger `document definition` · applies to Asset Shift Factor · confidence high

Asset Shift Factor is a standalone document without a submission stage. Records are named after the value of `shift_name`. Records may be renamed; lists sort by `creation` descending.

**Evidence** [asset_shift_factor.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.json#L1-L13) `<module>`; [asset_shift_factor.json L38–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.json#L38-L47) `<module>`; [asset_shift_factor.json L76–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.json#L76-L80) `<module>`; [asset_shift_factor.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L10-L10) `AssetShiftFactor`

---

<a id="e-assets-339"></a>

### E-ASSETS-339 · Asset Shift Factor: fields

`data-model` · trigger `document definition` · applies to Asset Shift Factor · confidence high

Asset Shift Factor record, fields. `shift_name` is a short text; it is mandatory, unique across records. `shift_factor` is a decimal number; it is mandatory. `default` is a yes/no flag; it is off by default. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_shift_factor.json L15–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.json#L15-L36) `<module>`; [asset_shift_factor.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L10-L10) `AssetShiftFactor`

---

<a id="e-assets-340"></a>

### E-ASSETS-340 · Asset Shift Factor: role permissions

`permission` · trigger `document definition` · applies to Asset Shift Factor · confidence high

The standard permission table of Asset Shift Factor grants the following, per role. System Manager, Accounts User: create, delete, email, export, print, read, run reports on, share, write. Quality Manager: select (look up in link fields only). A role not listed gets no access from this table.

**Evidence** [asset_shift_factor.json L48–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.json#L48-L75) `<module>`; [asset_shift_factor.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L10-L10) `AssetShiftFactor`

---

<a id="e-assets-341"></a>

### E-ASSETS-341 · Asset Value Adjustment: record kind and naming

`naming` · trigger `document definition` · applies to Asset Value Adjustment · confidence high

Asset Value Adjustment is a submittable document with the draft, submitted and cancelled stages. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked; the record title is taken from `asset`; lists sort by `creation` descending.

**Evidence** [asset_value_adjustment.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L1-L27) `<module>`; [asset_value_adjustment.json L138–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L138-L147) `<module>`; [asset_value_adjustment.json L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L193-L199) `<module>`; [asset_value_adjustment.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L26-L26) `AssetValueAdjustment`

---

<a id="e-assets-342"></a>

### E-ASSETS-342 · Asset Value Adjustment: fields

`data-model` · trigger `document definition` · applies to Asset Value Adjustment · confidence high

Asset Value Adjustment record, fields. `company` is a link to Company. `asset` is a link to Asset; it is mandatory. `asset_category` is a display-only value; it is read-only, filled from `asset.asset_category`. `finance_book` is a link to Finance Book. `journal_entry` is a link to Journal Entry; it is read-only, not copied when a record is duplicated or amended. `date` is a date; it is mandatory. `current_asset_value` is a money amount; it is mandatory, read-only. `new_asset_value` is a money amount; it is mandatory, not copied when a record is duplicated or amended. `difference_amount` is a money amount; it is read-only, not copied when a record is duplicated or amended. `difference_account` is a link to Account; it is mandatory, not copied when a record is duplicated or amended. `cost_center` is a link to Cost Center. `amended_from` is a link to Asset Value Adjustment; it is read-only, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [asset_value_adjustment.json L29–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L29-L62) `<module>`; [asset_value_adjustment.json L67–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L67-L110) `<module>`; [asset_value_adjustment.json L129–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L129-L136) `<module>`; [asset_value_adjustment.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L26-L26) `AssetValueAdjustment`

---

<a id="e-assets-343"></a>

### E-ASSETS-343 · Asset Value Adjustment: role permissions

`permission` · trigger `document definition` · applies to Asset Value Adjustment · confidence high

The standard permission table of Asset Value Adjustment grants the following, per role. System Manager, Accounts User, Accounts Manager: amend, cancel, create, delete, email, export, print, read, run reports on, share, submit, write. A role not listed gets no access from this table.

**Evidence** [asset_value_adjustment.json L148–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.json#L148-L192) `<module>`; [asset_value_adjustment.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L26-L26) `AssetValueAdjustment`

---

<a id="e-assets-344"></a>

### E-ASSETS-344 · Depreciation Schedule: record kind and naming

`naming` · trigger `document definition` · applies to Depreciation Schedule · confidence high

Depreciation Schedule is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Records may be renamed; a short quick-entry form is enabled.

**Evidence** [depreciation_schedule.json L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.json#L1-L17) `<module>`; [depreciation_schedule.json L69–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.json#L69-L76) `<module>`; [depreciation_schedule.json L76–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.json#L76-L81) `<module>`; [depreciation_schedule.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.py#L8-L8) `DepreciationSchedule`

---

<a id="e-assets-345"></a>

### E-ASSETS-345 · Depreciation Schedule: row fields

`data-model` · trigger `document definition` · applies to Depreciation Schedule · confidence high

Depreciation Schedule record, row fields. `schedule_date` is a date; it is mandatory. `depreciation_amount` is a money amount in the company default currency; it is mandatory. `accumulated_depreciation_amount` is a money amount in the company default currency; it is read-only. `journal_entry` is a link to Journal Entry; it is read-only, shown only when `doc.docstatus==1` holds. `make_depreciation_entry` is a button; it is shown only when `(doc.docstatus==1 && !doc.journal_entry && doc.schedule_date <= frappe.datetime.now_date())` holds, editable after submission. `shift` is a link to Asset Shift Factor. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [depreciation_schedule.json L19–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.json#L19-L33) `<module>`; [depreciation_schedule.json L38–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.json#L38-L67) `<module>`; [depreciation_schedule.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/depreciation_schedule/depreciation_schedule.py#L8-L8) `DepreciationSchedule`

---

<a id="e-assets-346"></a>

### E-ASSETS-346 · Linked Location: record kind and naming

`naming` · trigger `document definition` · applies to Linked Location · confidence high

Linked Location is a child table: its records exist only as rows of a parent document and declare no permissions of their own. The definition declares no naming expression, so the framework default or server code names the records. Changes to records are version tracked; a short quick-entry form is enabled.

**Evidence** [linked_location.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/linked_location/linked_location.json#L1-L9) `<module>`; [linked_location.json L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/linked_location/linked_location.json#L20-L27) `<module>`; [linked_location.json L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/linked_location/linked_location.json#L27-L33) `<module>`; [linked_location.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/linked_location/linked_location.py#L8-L8) `LinkedLocation`

---

<a id="e-assets-347"></a>

### E-ASSETS-347 · Linked Location: row fields

`data-model` · trigger `document definition` · applies to Linked Location · confidence high

Linked Location record, row fields. `location` is a link to Location; it is mandatory. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [linked_location.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/linked_location/linked_location.json#L11-L18) `<module>`; [linked_location.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/linked_location/linked_location.py#L8-L8) `LinkedLocation`

---

<a id="e-assets-348"></a>

### E-ASSETS-348 · Location: record kind and naming

`naming` · trigger `document definition` · applies to Location · confidence high

Location is a standalone document without a submission stage. It is a tree, and `parent_location` is the parent link. Records are named after the value of `location_name`. Changes to records are version tracked; records may be bulk imported; records may be renamed; a short quick-entry form is enabled; the default view is Tree; record names appear in global search; lists sort by `creation` descending.

**Evidence** [location.json L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L1-L30) `<module>`; [location.json L147–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L147-L157) `<module>`; [location.json L210–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L210-L218) `<module>`; [location.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L16-L16) `Location`

---

<a id="e-assets-349"></a>

### E-ASSETS-349 · Location: place fields

`data-model` · trigger `document definition` · applies to Location · confidence high

Location record, place fields. `location_name` is a short text; it is mandatory, unique across records, not copied when a record is duplicated or amended. `parent_location` is a link to Location; it is not restricted by user permissions on the linked record. `is_group` is a yes/no flag; it is off by default. `is_container` is a yes/no flag; it is off by default. `latitude` is a decimal number; it is filled from `parent_location.latitude`. `longitude` is a decimal number; it is filled from `parent_location.longitude`. `area` is a decimal number; it is read-only. `area_uom` is a link to UOM; it is shown only when `doc.area` holds. `location` is a map geometry. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [location.json L32–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L32-L49) `<module>`; [location.json L54–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L54-L69) `<module>`; [location.json L75–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L75-L86) `<module>`; [location.json L91–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L91-L103) `<module>`; [location.json L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L108-L112) `<module>`; [location.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L16-L16) `Location`

---

<a id="e-assets-350"></a>

### E-ASSETS-350 · Location: tree bookkeeping fields

`data-model` · trigger `document definition` · applies to Location · confidence high

Location record, tree bookkeeping fields. `lft` is a whole number; it is read-only, hidden on the form, not copied when a record is duplicated or amended. `rgt` is a whole number; it is read-only, hidden on the form, not copied when a record is duplicated or amended. `old_parent` is a short text; it is read-only, hidden on the form, not copied when a record is duplicated or amended. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [location.json L119–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L119-L145) `<module>`; [location.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L16-L16) `Location`

---

<a id="e-assets-351"></a>

### E-ASSETS-351 · Location: role permissions

`permission` · trigger `document definition` · applies to Location · confidence high

The standard permission table of Location grants the following, per role. System Manager, Stock User, Accounts User, Stock Manager: create, delete, email, export, print, read, run reports on, share, write. Quality Manager: select (look up in link fields only). A role not listed gets no access from this table.

**Evidence** [location.json L158–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.json#L158-L209) `<module>`; [location.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L16-L16) `Location`

---

<a id="e-assets-352"></a>

### E-ASSETS-352 · Maintenance Team Member: record kind and naming

`naming` · trigger `document definition` · applies to Maintenance Team Member · confidence high

Maintenance Team Member is a child table: its records exist only as rows of a parent document and declare no permissions of their own. Records get a random hash name. A short quick-entry form is enabled.

**Evidence** [maintenance_team_member.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/maintenance_team_member/maintenance_team_member.json#L1-L13) `<module>`; [maintenance_team_member.json L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/maintenance_team_member/maintenance_team_member.json#L44-L51) `<module>`; [maintenance_team_member.json L51–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/maintenance_team_member/maintenance_team_member.json#L51-L56) `<module>`; [maintenance_team_member.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/maintenance_team_member/maintenance_team_member.py#L8-L8) `MaintenanceTeamMember`

---

<a id="e-assets-353"></a>

### E-ASSETS-353 · Maintenance Team Member: row fields

`data-model` · trigger `document definition` · applies to Maintenance Team Member · confidence high

Maintenance Team Member record, row fields. `team_member` is a link to User; it is mandatory. `full_name` is a short text; it is read-only, filled from `team_member.full_name`. `maintenance_role` is a link to Role; it is mandatory. A field not called mandatory here is optional unless a condition given for it says otherwise.

**Evidence** [maintenance_team_member.json L15–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/maintenance_team_member/maintenance_team_member.json#L15-L42) `<module>`; [maintenance_team_member.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/maintenance_team_member/maintenance_team_member.py#L8-L8) `MaintenanceTeamMember`

---

<a id="e-assets-354"></a>

### E-ASSETS-354 · Asset: conditional form sections

`data-model` · trigger `document definition` · applies to Asset · confidence high

On the Asset form, the depreciation tab (`depreciation_tab`) is shown only when `calculate_depreciation` is on or `asset_type` is Existing Asset. The section `section_break_36` is shown only when `calculate_depreciation` is on. The purchase details section carries a `collapsible_depends_on` condition that holds when `asset_type` is Existing Asset. The section `section_break_33` is always hidden. The connections tab shows the record dashboard.

**Evidence** [asset.json L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L263-L268) `<module>`; [asset.json L407–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L407-L412) `<module>`; [asset.json L421–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L421-L425) `<module>`; [asset.json L537–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L537-L542) `<module>`; [asset.json L531–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L531-L536) `<module>`; [asset.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L47-L47) `Asset`

---

<a id="e-assets-355"></a>

### E-ASSETS-355 · Asset Capitalization: conditional row sections

`data-model` · trigger `document definition` · applies to Asset Capitalization · confidence high

On an Asset Capitalization, each of the three row sections (stock items, asset items and service items) is shown while the document is a draft (`docstatus` 0). Once it is no longer a draft, a section is shown only when its table (`stock_items`, `asset_items` or `service_items`) has at least one row.

**Evidence** [asset_capitalization.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L140-L146) `<module>`; [asset_capitalization.json L153–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L153-L159) `<module>`; [asset_capitalization.json L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.json#L188-L194) `<module>`; [asset_capitalization.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L49-L49) `AssetCapitalization`

---

<a id="e-assets-356"></a>

### E-ASSETS-356 · Asset Capitalization Stock Item: serial and batch section

`data-model` · trigger `document definition` · applies to Asset Capitalization Stock Item · confidence high

On a consumed stock row, the serial and batch entry section (`section_break_bfqc`) is shown only when `use_serial_batch_fields` is on.

**Evidence** [asset_capitalization_stock_item.json L168–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.json#L168-L172) `<module>`; [asset_capitalization_stock_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization_stock_item/asset_capitalization_stock_item.py#L8-L8) `AssetCapitalizationStockItem`

---

<a id="e-assets-357"></a>

### E-ASSETS-357 · Asset Repair: conditional sections

`data-model` · trigger `document definition` · applies to Asset Repair · confidence high

On an Asset Repair, the accounting dimensions section is shown only when `capitalize_repair_cost` has a value. The stock consumption section is collapsible with the condition `stock_items`, so it depends on whether consumed item rows exist. The connections tab shows the record dashboard.

**Evidence** [asset_repair.json L182–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L182-L188) `<module>`; [asset_repair.json L270–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L270-L275) `<module>`; [asset_repair.json L276–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L276-L281) `<module>`; [asset_repair.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L24-L24) `AssetRepair`

---

<a id="e-assets-358"></a>

### E-ASSETS-358 · Asset Shift Allocation: schedule section

`data-model` · trigger `document definition` · applies to Asset Shift Allocation · confidence high

The depreciation schedule section of an Asset Shift Allocation is shown only after the record has been saved for the first time (`__islocal` is not set).

**Evidence** [asset_shift_allocation.json L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.json#L64-L69) `<module>`; [asset_shift_allocation.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L25-L25) `AssetShiftAllocation`

---

<a id="e-assets-359"></a>

### E-ASSETS-359 · Asset form: pickers for item, warehouse and department

`defaulting` · trigger `client` · applies to Asset · confidence high

On the Asset form the item picker (`item_code`) offers only items that are fixed assets (`is_fixed_asset` 1) and are not stock items (`is_stock_item` 0). The `warehouse` picker offers non-group warehouses of the asset company, and the `department` picker offers departments of the company. These are browser filters; the form also applies the standard accounting dimension filters.

**Evidence** [asset.js L9–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L9-L35) `<module>`

---

<a id="e-assets-360"></a>

### E-ASSETS-360 · Asset form: purchase document pickers

`defaulting` · trigger `client` · applies to Asset · confidence high

The `purchase_receipt` and `purchase_invoice` pickers on an Asset use server searches (`get_purchase_receipts` and `get_purchase_invoices`) that are given the asset item code, so only documents relevant to that item are offered. On a submitted asset the form declares Asset Capitalization as its only custom connection button, and cancelling all linked documents skips Journal Entry and Asset Capitalization records.

**Evidence** [asset.js L43–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L43-L45) `<module>`; [asset.js L64–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L64-L81) `<module>`

---
