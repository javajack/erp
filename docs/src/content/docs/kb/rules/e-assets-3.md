---
title: "E-ASSETS: rules 241 to 276"
description: "Rule catalogue for Fixed assets, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Fixed assets](/kb/assets-projects/e-assets/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-assets-241"></a>

### E-ASSETS-241 · Reduce future shifts

`validation` · trigger `called-by:AssetShiftAllocation.reduce_depr_shifts` · applies to Asset Shift Allocation · confidence high

Locate last new or different shift index compared with prior save or active schedule, default minus one. Walk backwards strictly after it while excess remains. Remove rows whose factor fits and subtract it. Otherwise replace by exact remaining factor after reduction or stop if unavailable.

**Conditions**

- Locate last new or different shift index compared with prior save or active schedule, default minus one.
- Walk backwards strictly after it while excess remains.
- Otherwise replace by exact remaining factor after reduction or stop if unavailable.
- Residual excess requires more later capacity.

**Steps**

1. Locate last new or different shift index compared with prior save or active schedule, default minus one.
2. Walk backwards strictly after it while excess remains.
3. Remove rows whose factor fits and subtract it.
4. Otherwise replace by exact remaining factor after reduction or stop if unavailable.

**Refused when**

- Residual excess requires more later capacity.

**Edge cases**

- Otherwise replace by exact remaining factor after reduction or stop if unavailable.

**Evidence** [asset_shift_allocation.py L123–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L123-L144) `AssetShiftAllocation.reduce_depr_shifts`; [asset_shift_allocation.py L146–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L146-L154) `AssetShiftAllocation.get_last_changed_row_index`

**Tests cited** `TestAssetShiftAllocation.test_increase_is_balanced_only_by_later_rows`

---

<a id="e-assets-242"></a>

### E-ASSETS-242 · Append deficit

`automation` · trigger `called-by:AssetShiftAllocation.add_depr_shifts` · applies to Asset Shift Allocation · confidence high

Until absolute deficit is exhausted choose largest factor no greater than remainder, subtract and append its mapped shift one integer frequency after last row preserving month end.

**Conditions**

- Until absolute deficit is exhausted choose largest factor no greater than remainder, subtract and append its mapped shift one integer frequency after last row preserving month end.
- No fitting factor reports unresolved remainder.

**Refused when**

- No fitting factor reports unresolved remainder.

**Edge cases**

- Until absolute deficit is exhausted choose largest factor no greater than remainder, subtract and append its mapped shift one integer frequency after last row preserving month end.

**Evidence** [asset_shift_allocation.py L156–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L156-L169) `AssetShiftAllocation.add_depr_shifts`; [asset_shift_allocation.py L171–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L171-L185) `AssetShiftAllocation.add_schedule_row`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-243"></a>

### E-ASSETS-243 · Apply allocation

`state` · trigger `before_submit` · applies to Asset Shift Allocation · confidence high

Record active schedule identifier before submission. Copy it replacing terms with allocation dates, charges, cumulative amounts, links and shifts. Attach adjustment note, cancel active preserving journals and ignoring allocation links then submit copy and log activity.

**Conditions**

- Record active schedule identifier before submission.
- Copy it replacing terms with allocation dates, charges, cumulative amounts, links and shifts.

**Steps**

1. Record active schedule identifier before submission.
2. Copy it replacing terms with allocation dates, charges, cumulative amounts, links and shifts.
3. Attach adjustment note, cancel active preserving journals and ignoring allocation links then submit copy and log activity.

**Evidence** [asset_shift_allocation.py L54–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L54-L55) `AssetShiftAllocation.before_submit`; [asset_shift_allocation.py L57–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L57-L58) `AssetShiftAllocation.on_submit`; [asset_shift_allocation.py L229–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L229-L261) `AssetShiftAllocation.create_new_asset_depr_schedule`; [asset_shift_allocation.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L286-L291) `replace_active_depr_schedule`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-244"></a>

### E-ASSETS-244 · Restore allocation

`state` · trigger `on_cancel` · applies to Asset Shift Allocation · confidence high

Without recorded predecessor leave schedule unchanged. Otherwise require ordered equality of active and allocation rows comparing parsed dates, charges rounded to two places, shift and journal normalized to null. Copy predecessor with restoration note and replace active preserving journals and ignoring allocation links.

**Conditions**

- Without recorded predecessor leave schedule unchanged.
- Otherwise require ordered equality of active and allocation rows comparing parsed dates, charges rounded to two places, shift and journal normalized to null.
- Copy predecessor with restoration note and replace active preserving journals and ignoring allocation links.
- Different terms or later postings block cancellation.

**Steps**

1. Without recorded predecessor leave schedule unchanged.
2. Otherwise require ordered equality of active and allocation rows comparing parsed dates, charges rounded to two places, shift and journal normalized to null.
3. Copy predecessor with restoration note and replace active preserving journals and ignoring allocation links.

**Refused when**

- Different terms or later postings block cancellation.

**Edge cases**

- Without recorded predecessor leave schedule unchanged.
- Otherwise require ordered equality of active and allocation rows comparing parsed dates, charges rounded to two places, shift and journal normalized to null.

**Evidence** [asset_shift_allocation.py L60–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L60-L63) `AssetShiftAllocation.on_cancel`; [asset_shift_allocation.py L263–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L263-L273) `AssetShiftAllocation.restore_previous_depr_schedule`; [asset_shift_allocation.py L275–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L275-L283) `AssetShiftAllocation.validate_previous_depr_schedule_restorable`; [asset_shift_allocation.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L286-L291) `replace_active_depr_schedule`; [asset_shift_allocation.py L294–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L294-L303) `get_schedule_rows`

**Tests cited** `TestAssetShiftAllocation.test_cancel_restores_previous_schedule`, `TestAssetShiftAllocation.test_cancel_of_allocation_without_recorded_schedule_keeps_schedule`, `TestAssetShiftAllocation.test_cancel_in_reverse_order_restores_each_previous_schedule`

---

<a id="e-assets-245"></a>

### E-ASSETS-245 · Factor uniqueness

`validation` · trigger `validate` · applies to Asset Shift Factor · confidence high

Require positive numeric factor. Only for default selection check for another default excluding current name. Editing sole default is permitted.

**Conditions**

- Require positive numeric factor.
- Only for default selection check for another default excluding current name.
- Zero or negative factor requires positive value.
- Another default requires changing it first.

**Steps**

1. Require positive numeric factor.
2. Only for default selection check for another default excluding current name.
3. Editing sole default is permitted.

**Refused when**

- Zero or negative factor requires positive value.
- Another default requires changing it first.

**Evidence** [asset_shift_factor.py L24–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L24-L26) `AssetShiftFactor.validate`; [asset_shift_factor.py L28–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L28-L30) `AssetShiftFactor.validate_shift_factor`; [asset_shift_factor.py L32–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_factor/asset_shift_factor.py#L32-L43) `AssetShiftFactor.validate_default`

**Tests cited** `TestAssetShiftFactor.test_default_factor_can_be_edited_but_not_duplicated`, `TestAssetShiftFactor.test_shift_factor_must_be_positive`

---

<a id="e-assets-246"></a>

### E-ASSETS-246 · Adjustment bounds

`validation` · trigger `validate` · applies to Asset Value Adjustment · confidence high

Check submitted status and disposal then purchase and latest booked dates. Equality passes. Filter latest by chosen book when present. Next check due entries, new amount, book, refresh current value and difference then reject zero change.

**Conditions**

- Filter latest by chosen book when present.
- Next check due entries, new amount, book, refresh current value and difference then reject zero change.
- Unsubmitted asset requires submission.
- Disposal date or Sold, Scrapped or Capitalized blocks adjustment.
- Before purchase requires later date.
- Before latest booking requires later date.

**Steps**

1. Check submitted status and disposal then purchase and latest booked dates.
2. Equality passes.
3. Filter latest by chosen book when present.
4. Next check due entries, new amount, book, refresh current value and difference then reject zero change.

**Refused when**

- Unsubmitted asset requires submission.
- Disposal date or Sold, Scrapped or Capitalized blocks adjustment.
- Before purchase requires later date.
- Before latest booking requires later date.

**Edge cases**

- Next check due entries, new amount, book, refresh current value and difference then reject zero change.

**Evidence** [asset_value_adjustment.py L49–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L49-L58) `AssetValueAdjustment.validate`; [asset_value_adjustment.py L78–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L78-L80) `AssetValueAdjustment.validate_asset_submitted`; [asset_value_adjustment.py L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L82-L89) `AssetValueAdjustment.validate_asset_not_disposed`; [asset_value_adjustment.py L91–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L91-L108) `AssetValueAdjustment.validate_date`

**Tests cited** `TestAssetValueAdjustment.test_asset_must_be_submitted`, `TestAssetValueAdjustment.test_value_of_a_disposed_asset_cannot_be_adjusted`, `TestAssetValueAdjustment.test_adjustment_before_the_last_booked_depreciation_is_refused`, `TestAssetValueAdjustment.test_last_booked_depreciation_of_another_finance_book_is_ignored`

---

<a id="e-assets-247"></a>

### E-ASSETS-247 · Adjustment cancellation gate

`validation` · trigger `before_cancel` · applies to Asset Value Adjustment · confidence high

Check disposal again then query for a split child created strictly after stored adjustment modification time, regardless of child status.

**Conditions**

- Check disposal again then query for a split child created strictly after stored adjustment modification time, regardless of child status.
- Disposed state or disposal date bars cancellation.
- Later split requires adjusting individual assets.

**Refused when**

- Disposed state or disposal date bars cancellation.
- Later split requires adjusting individual assets.

**Evidence** [asset_value_adjustment.py L60–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L60-L62) `AssetValueAdjustment.before_cancel`; [asset_value_adjustment.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L64-L76) `AssetValueAdjustment.validate_asset_not_split`; [asset_value_adjustment.py L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L82-L89) `AssetValueAdjustment.validate_asset_not_disposed`

**Tests cited** `TestAsset.test_value_adjustment_before_split_cannot_be_cancelled`

---

<a id="e-assets-248"></a>

### E-ASSETS-248 · Due booking barrier

`validation` · trigger `called-by:AssetValueAdjustment.validate_due_depreciation_is_posted` · applies to Asset Value Adjustment · confidence high

When automatic booking is disabled require all due terms posted during validation. On submission if due rows exist invoke internal booking for first parent through adjustment date then always check again.

**Conditions**

- When automatic booking is disabled require all due terms posted during validation.
- On submission if due rows exist invoke internal booking for first parent through adjustment date then always check again.
- Remaining unposted depreciation through adjustment date requires booking first even under workflow.

**Steps**

1. When automatic booking is disabled require all due terms posted during validation.
2. On submission if due rows exist invoke internal booking for first parent through adjustment date then always check again.

**Settings**

- Accounts Settings `book_asset_depreciation_entry_automatically` defers this validation when enabled.

**Refused when**

- Remaining unposted depreciation through adjustment date requires booking first even under workflow.

**Evidence** [asset_value_adjustment.py L110–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L110-L115) `AssetValueAdjustment.validate_due_depreciation_is_posted`; [asset_value_adjustment.py L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L117-L124) `AssetValueAdjustment.throw_if_due_depreciation_is_unposted`; [asset_value_adjustment.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L211-L217) `AssetValueAdjustment.post_due_depreciation`

**Tests cited** `TestAssetValueAdjustment.test_current_asset_value_is_recomputed_on_submit`

---

<a id="e-assets-249"></a>

### E-ASSETS-249 · Adjustment scope

`validation` · trigger `called-by:AssetValueAdjustment.validate_new_asset_value` · applies to Asset Value Adjustment · confidence high

Allow zero new value. Only for calculated assets require a selected book on an Asset child of this asset, or verify no named books if omitted.

**Conditions**

- Only for calculated assets require a selected book on an Asset child of this asset, or verify no named books if omitted.
- Negative proposed amount requires nonnegative value.
- Selected book outside asset is refused.
- Unnamed adjustment with named books requires selection.

**Steps**

1. Allow zero new value.
2. Only for calculated assets require a selected book on an Asset child of this asset, or verify no named books if omitted.

**Refused when**

- Negative proposed amount requires nonnegative value.
- Selected book outside asset is refused.
- Unnamed adjustment with named books requires selection.

**Edge cases**

- Allow zero new value.
- Only for calculated assets require a selected book on an Asset child of this asset, or verify no named books if omitted.

**Evidence** [asset_value_adjustment.py L126–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L126-L128) `AssetValueAdjustment.validate_new_asset_value`; [asset_value_adjustment.py L130–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L130-L137) `AssetValueAdjustment.validate_finance_book`; [asset_value_adjustment.py L139–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L139-L148) `AssetValueAdjustment.validate_finance_book_is_set_on_asset`; [asset_value_adjustment.py L150–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L150-L161) `AssetValueAdjustment.validate_asset_has_no_named_finance_book`

**Tests cited** `TestAssetValueAdjustment.test_negative_new_asset_value_is_refused`, `TestAssetValueAdjustment.test_adjustment_without_finance_book_is_refused_for_named_finance_books`

---

<a id="e-assets-250"></a>

### E-ASSETS-250 · Effective carrying amount

`calculation` · trigger `api:erpnext.assets.doctype.asset_value_adjustment.asset_value_adjustment.AssetValueAdjustment.set_current_asset_value` · applies to Asset Value Adjustment · confidence high

When asset exists refresh current value using requested book less all unlinked active charges due through adjustment date. No schedule gives empty deduction. Without asset leave unchanged.

**Conditions**

- When asset exists refresh current value using requested book less all unlinked active charges due through adjustment date.
- Without asset leave unchanged.

**Steps**

1. When asset exists refresh current value using requested book less all unlinked active charges due through adjustment date.
2. No schedule gives empty deduction.
3. Without asset leave unchanged.

**Edge cases**

- No schedule gives empty deduction.
- Without asset leave unchanged.

**Formula**

Current = round(book value − due charges, current field precision)

**Evidence** [asset_value_adjustment.py L170–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L170-L177) `AssetValueAdjustment.set_current_asset_value`; [asset_value_adjustment.py L179–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L179-L188) `AssetValueAdjustment.get_unposted_due_depreciation`

**Tests cited** `TestAssetValueAdjustment.test_current_asset_value_is_recomputed_on_submit`

---

<a id="e-assets-251"></a>

### E-ASSETS-251 · Adjustment delta

`calculation` · trigger `called-by:AssetValueAdjustment.validate_difference_amount` · applies to Asset Value Adjustment · confidence high

Store numeric proposed value less current without another precision argument. Both signs are accepted.

**Conditions**

- Store numeric proposed value less current without another precision argument.
- Falsy difference rejects unchanged value.

**Steps**

1. Store numeric proposed value less current without another precision argument.
2. Both signs are accepted.

**Refused when**

- Falsy difference rejects unchanged value.

**Formula**

Difference = new − current

**Evidence** [asset_value_adjustment.py L163–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L163-L165) `AssetValueAdjustment.validate_difference_amount`; [asset_value_adjustment.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L167-L168) `AssetValueAdjustment.set_difference_amount`

**Tests cited** `TestAssetValueAdjustment.test_difference_amount`, `TestAssetValueAdjustment.test_unchanged_value_and_missing_finance_book_are_refused`

---

<a id="e-assets-252"></a>

### E-ASSETS-252 · Apply or undo

`state` · trigger `on_submit` · applies to Asset Value Adjustment · confidence high

Post due depreciation then make revaluation journal on submission. On cancellation cancel linked journal only if submitted ignoring permissions with adjustment origin flag. In either case update asset, reschedule with corresponding note, set status and log linked event.

**Conditions**

- On cancellation cancel linked journal only if submitted ignoring permissions with adjustment origin flag.
- In either case update asset, reschedule with corresponding note, set status and log linked event.

**Steps**

1. Post due depreciation then make revaluation journal on submission.
2. On cancellation cancel linked journal only if submitted ignoring permissions with adjustment origin flag.
3. In either case update asset, reschedule with corresponding note, set status and log linked event.

**Evidence** [asset_value_adjustment.py L190–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L190-L199) `AssetValueAdjustment.on_submit`; [asset_value_adjustment.py L201–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L201-L209) `AssetValueAdjustment.on_cancel`; [asset_value_adjustment.py L306–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L306-L315) `AssetValueAdjustment.cancel_asset_revaluation_entry`; [asset_value_adjustment.py L317–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L317-L321) `AssetValueAdjustment.update_asset`

**Tests cited** `TestAssetValueAdjustment.test_asset_depreciation_value_adjustment`

---

<a id="e-assets-253"></a>

### E-ASSETS-253 · Revaluation

`posting` · trigger `called-by:AssetValueAdjustment.make_asset_revaluation_entry` · applies to Asset Value Adjustment · confidence high

Resolve depreciation accounts by asset category and company. Use asset company depreciation series, adjustment date, company and book, asset reference and adjustment or company depreciation center. Increase credits difference and debits fixed, decrease credits fixed and debits difference. Apply dimensions, append credit then debit, submit ordinary journal ignoring permissions and persist link.

**Steps**

1. Resolve depreciation accounts by asset category and company.
2. Use asset company depreciation series, adjustment date, company and book, asset reference and adjustment or company depreciation center.
3. Increase credits difference and debits fixed, decrease credits fixed and debits difference.
4. Apply dimensions, append credit then debit, submit ordinary journal ignoring permissions and persist link.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed on increase or difference on decrease | difference on increase or fixed on decrease | absolute difference in account currency | Cancel submitted journal |

**Evidence** [asset_value_adjustment.py L219–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L219-L262) `AssetValueAdjustment.make_asset_revaluation_entry`; [asset_value_adjustment.py L264–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L264-L276) `AssetValueAdjustment.get_entry_for_asset_value_decrease`; [asset_value_adjustment.py L278–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L278-L290) `AssetValueAdjustment.get_entry_for_asset_value_increase`

**Tests cited** `TestAssetValueAdjustment.test_asset_depreciation_value_adjustment`

---

<a id="e-assets-254"></a>

### E-ASSETS-254 · Adjustment dimensions

`defaulting` · trigger `called-by:AssetValueAdjustment.update_accounting_dimensions` · applies to Asset Value Adjustment · confidence high

Copy explicit truthy adjustment dimension to both sides regardless of company. Otherwise only for matching company copy default to credit when mandatory for balance sheet and debit when mandatory for profit and loss.

**Conditions**

- Otherwise only for matching company copy default to credit when mandatory for balance sheet and debit when mandatory for profit and loss.

**Steps**

1. Copy explicit truthy adjustment dimension to both sides regardless of company.
2. Otherwise only for matching company copy default to credit when mandatory for balance sheet and debit when mandatory for profit and loss.

**Edge cases**

- Otherwise only for matching company copy default to credit when mandatory for balance sheet and debit when mandatory for profit and loss.

**Evidence** [asset_value_adjustment.py L292–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L292-L304) `AssetValueAdjustment.update_accounting_dimensions`

**Tests cited** `TestAssetValueAdjustment.test_adjustment_ignores_dimension_defaults_of_other_companies`, `TestAssetValueAdjustment.test_adjustment_keeps_explicit_dimension_mandatory_only_in_other_company`

---

<a id="e-assets-255"></a>

### E-ASSETS-255 · Revaluation balances

`calculation` · trigger `called-by:AssetValueAdjustment.update_asset_value_after_depreciation` · applies to Asset Value Adjustment · confidence high

Use difference on submission and negate for cancellation. For calculated assets update every book matching by string, adding signed amount to carrying and cumulative adjustment and proportional amount to residual. Persist rows and synchronize header. Otherwise add to header adjustment and carrying only. Directly update asset and generate event-specific note linking both documents.

**Conditions**

- Otherwise add to header adjustment and carrying only.

**Steps**

1. Use difference on submission and negate for cancellation.
2. For calculated assets update every book matching by string, adding signed amount to carrying and cumulative adjustment and proportional amount to residual.
3. Persist rows and synchronize header.
4. Otherwise add to header adjustment and carrying only.
5. Directly update asset and generate event-specific note linking both documents.

**Edge cases**

- Otherwise add to header adjustment and carrying only.

**Formula**

Residual increment = signed difference × salvage percentage / 100

**Evidence** [asset_value_adjustment.py L323–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L323-L341) `AssetValueAdjustment.update_asset_value_after_depreciation`; [asset_value_adjustment.py L343–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L343-L344) `AssetValueAdjustment.get_adjusted_salvage_value_amount`; [asset_value_adjustment.py L346–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L346-L362) `AssetValueAdjustment.get_adjustment_note`

**Tests cited** `TestAssetValueAdjustment.test_expected_value_after_useful_life`, `TestAssetValueAdjustment.test_cancel_restores_the_salvage_value`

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

### E-ASSETS-257 · Coordinates and map

`validation` · trigger `validate` · applies to Location · confidence high

Check absolute numeric latitude then longitude. Recompute area from map features and remember prior ancestors unless new. Missing map yields empty list. Decode JSON features again if not a list.

**Conditions**

- Recompute area from map features and remember prior ancestors unless new.
- Decode JSON features again if not a list.
- Absolute latitude above 90 is out of bounds.
- Absolute longitude above 180 is out of bounds.

**Steps**

1. Check absolute numeric latitude then longitude.
2. Recompute area from map features and remember prior ancestors unless new.
3. Missing map yields empty list.
4. Decode JSON features again if not a list.

**Refused when**

- Absolute latitude above 90 is out of bounds.
- Absolute longitude above 180 is out of bounds.

**Edge cases**

- Missing map yields empty list.

**Evidence** [location.py L40–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L40-L43) `Location.validate`; [location.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L45-L47) `Location.on_update`; [location.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L56-L60) `Location.validate_coordinates`; [location.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L62-L63) `Location.calculate_location_area`; [location.py L65–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L65-L74) `Location.get_location_features`

**Tests cited** `TestLocation.test_coordinates_out_of_range_are_refused`

---

<a id="e-assets-258"></a>

### E-ASSETS-258 · Maintain tree

`state` · trigger `on_update` · applies to Location · confidence high

After nested set update or rename obtain current ancestors. Skip if neither current nor former ancestors. Remove subtree features from departed ancestors and replace in current ancestors including old name on rename. On trash check children, capture ancestors, update tree and remove deleted location features from each.

**Conditions**

- After nested set update or rename obtain current ancestors.
- Skip if neither current nor former ancestors.

**Steps**

1. After nested set update or rename obtain current ancestors.
2. Skip if neither current nor former ancestors.
3. Remove subtree features from departed ancestors and replace in current ancestors including old name on rename.
4. On trash check children, capture ancestors, update tree and remove deleted location features from each.

**Edge cases**

- Skip if neither current nor former ancestors.

**Evidence** [location.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L45-L47) `Location.on_update`; [location.py L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L49-L54) `Location.on_trash`; [location.py L85–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L85-L87) `Location.after_rename`; [location.py L89–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L89-L100) `Location.update_ancestor_location_features`

**Tests cited** `TestLocation.test_area_rolls_up_on_insert_delete_and_move`, `TestLocation.test_moving_a_group_moves_its_descendants_features`, `TestLocation.test_renamed_child_features_are_not_counted_twice`

---

<a id="e-assets-259"></a>

### E-ASSETS-259 · Map propagation

`state` · trigger `called-by:Location.get_subtree_features` · applies to Location · confidence high

Read all descendants bypassing permissions. For self then each descendant collect own map features except those attributed to another subtree node. Mark child and retag to that location name. For each ancestor retain features outside replaced names then append replacements. Initialize absent map as empty collection, persist JSON and recomputed area directly.

**Conditions**

- For self then each descendant collect own map features except those attributed to another subtree node.
- For each ancestor retain features outside replaced names then append replacements.

**Steps**

1. Read all descendants bypassing permissions.
2. For self then each descendant collect own map features except those attributed to another subtree node.
3. Mark child and retag to that location name.
4. For each ancestor retain features outside replaced names then append replacements.
5. Initialize absent map as empty collection, persist JSON and recomputed area directly.

**Edge cases**

- Initialize absent map as empty collection, persist JSON and recomputed area directly.

**Evidence** [location.py L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L102-L109) `Location.get_subtree_features`; [location.py L111–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L111-L123) `Location.get_own_features`; [location.py L126–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L126-L137) `set_features_in_ancestor`; [location.py L76–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L76-L83) `Location.set_location_features`

**Tests cited** `TestLocation.test_ancestors_keep_child_features_deleted_from_group_map`, `TestLocation.test_child_cannot_replace_sibling_features_in_parent`

---

<a id="e-assets-260"></a>

### E-ASSETS-260 · Feature areas

`calculation` · trigger `called-by:compute_area` · applies to Location · confidence high

Sum polygons and circular points only in approximate square metres. Empty polygon contributes zero. Use absolute outer ring less absolute holes, allowing negative result. Circle requires point type circle.

**Conditions**

- Sum polygons and circular points only in approximate square metres.
- Circle requires point type circle.

**Steps**

1. Sum polygons and circular points only in approximate square metres.
2. Empty polygon contributes zero.
3. Use absolute outer ring less absolute holes, allowing negative result.
4. Circle requires point type circle.

**Edge cases**

- Empty polygon contributes zero.
- Use absolute outer ring less absolute holes, allowing negative result.

**Formula**

Circle = pi × radius squared

**Evidence** [location.py L140–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L140-L163) `compute_area`; [location.py L166–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L166-L175) `_polygon_area`

**Tests cited** `TestLocation.test_location_features`

---

<a id="e-assets-261"></a>

### E-ASSETS-261 · Signed ring

`calculation` · trigger `called-by:_ring_area` · applies to Location · confidence high

Return zero for fewer than three coordinates. For each cyclic triple take third longitude minus first after conversion to radians and multiply by sine of middle latitude in radians. Sum before scaling.

**Conditions**

- For each cyclic triple take third longitude minus first after conversion to radians and multiply by sine of middle latitude in radians.
- Sum before scaling.

**Steps**

1. Return zero for fewer than three coordinates.
2. For each cyclic triple take third longitude minus first after conversion to radians and multiply by sine of middle latitude in radians.
3. Sum before scaling.

**Edge cases**

- Return zero for fewer than three coordinates.

**Formula**

Signed area = sum × 6378137 squared / two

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

`integration` · trigger `api:erpnext.assets.doctype.location.location.add_node` · applies to Location · confidence medium

POST takes form fields through tree argument normalization and clears All Locations parent to null before inserting.

**Conditions**

- POST takes form fields through tree argument normalization and clears All Locations parent to null before inserting.

**Open questions**

- Which auxiliary fields are discarded by tree argument normalization.

**Evidence** [location.py L222–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L222-L232) `add_node`

---

<a id="e-assets-264"></a>

### E-ASSETS-264 · Tree index

`data-model` · trigger `called-by:on_doctype_update` · applies to Location · confidence high

On document type update add a joint index on left and right nested set boundaries.

**Evidence** [location.py L235–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L235-L236) `on_doctype_update`

---

<a id="e-assets-265"></a>

### E-ASSETS-265 · Detail rows

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

For ungrouped output list visible matching assets excluding calculating assets outside selected books. Fill vendor from receipt then invoice maps of submitted nonreturn parents joined to fixed asset lines. Default absent depreciation and revaluation to zero. Return columns and data with empty message and chart.

**Conditions**

- Return columns and data with empty message and chart.

**Steps**

1. For ungrouped output list visible matching assets excluding calculating assets outside selected books.
2. Fill vendor from receipt then invoice maps of submitted nonreturn parents joined to fixed asset lines.
3. Default absent depreciation and revaluation to zero.
4. Return columns and data with empty message and chart.

**Edge cases**

- Default absent depreciation and revaluation to zero.
- Return columns and data with empty message and chart.

**Evidence** [fixed_asset_register.py L22–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L22-L32) `execute`; [fixed_asset_register.py L76–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L76-L124) `get_data`; [fixed_asset_register.py L467–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L467-L479) `get_purchase_receipt_supplier_map`; [fixed_asset_register.py L482–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L482-L494) `get_purchase_invoice_supplier_map`

---

<a id="e-assets-266"></a>

### E-ASSETS-266 · Period filters

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Check date order even before selecting mode. Constrain selected date field defaulting to purchase inclusively. Date Range defaults only if both dates missing to today minus 12 months through today. Fiscal Year defaults both missing years to current and takes minimum start and maximum end of years contained between selected boundaries. Store parsed bounds. Other modes add no date restriction.

**Conditions**

- Check date order even before selecting mode.
- Date Range defaults only if both dates missing to today minus 12 months through today.
- Start later than end fails range validation.
- Missing fiscal aggregate boundary requires both years.
- Inverted fiscal span rejects year order.

**Steps**

1. Check date order even before selecting mode.
2. Constrain selected date field defaulting to purchase inclusively.
3. Date Range defaults only if both dates missing to today minus 12 months through today.
4. Fiscal Year defaults both missing years to current and takes minimum start and maximum end of years contained between selected boundaries.
5. Store parsed bounds.
6. Other modes add no date restriction.

**Refused when**

- Start later than end fails range validation.
- Missing fiscal aggregate boundary requires both years.
- Inverted fiscal span rejects year order.

**Edge cases**

- Date Range defaults only if both dates missing to today minus 12 months through today.
- Fiscal Year defaults both missing years to current and takes minimum start and maximum end of years contained between selected boundaries.
- Other modes add no date restriction.

**Evidence** [fixed_asset_register.py L154–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L154-L180) `get_conditions`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `<module>`; [financial_statements.py L304–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L304-L326) `<module>`

---

<a id="e-assets-267"></a>

### E-ASSETS-267 · Population

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Select submitted assets optionally matching company, existing type only, category and center. For truthy status exclude Sold, Scrapped and Capitalized when supplied status is a substring of In Location and otherwise include only those three.

**Conditions**

- Select submitted assets optionally matching company, existing type only, category and center.
- For truthy status exclude Sold, Scrapped and Capitalized when supplied status is a substring of In Location and otherwise include only those three.

**Steps**

1. Select submitted assets optionally matching company, existing type only, category and center.
2. For truthy status exclude Sold, Scrapped and Capitalized when supplied status is a substring of In Location and otherwise include only those three.

**Edge cases**

- For truthy status exclude Sold, Scrapped and Capitalized when supplied status is a substring of In Location and otherwise include only those three.

**Evidence** [fixed_asset_register.py L154–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L154-L162) `get_conditions`; [fixed_asset_register.py L182–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L182-L197) `get_conditions`

---

<a id="e-assets-268"></a>

### E-ASSETS-268 · Eligible books

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Collect distinct parent identifiers across book rows with requested book, blank or null and optionally company default. For amounts prefer included company default then request else no selection. Without effective book supplement first-book amounts.

**Conditions**

- Collect distinct parent identifiers across book rows with requested book, blank or null and optionally company default.
- Without effective book supplement first-book amounts.
- Different explicit and company books when including defaults require disabling inclusion.

**Steps**

1. Collect distinct parent identifiers across book rows with requested book, blank or null and optionally company default.
2. For amounts prefer included company default then request else no selection.
3. Without effective book supplement first-book amounts.

**Refused when**

- Different explicit and company books when including defaults require disabling inclusion.

**Edge cases**

- Collect distinct parent identifiers across book rows with requested book, blank or null and optionally company default.
- For amounts prefer included company default then request else no selection.

**Evidence** [fixed_asset_register.py L35–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L35-L61) `get_data`; [fixed_asset_register.py L262–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L262-L286) `get_assets_linked_to_fb`

---

<a id="e-assets-269"></a>

### E-ASSETS-269 · Named fallback

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Without selected book query first indexed Asset child for each unlinked parent. For each distinct truthy first book recalculate both maps and replace corresponding assets with matching amounts or zero then extend membership.

**Conditions**

- Without selected book query first indexed Asset child for each unlinked parent.
- For each distinct truthy first book recalculate both maps and replace corresponding assets with matching amounts or zero then extend membership.

**Steps**

1. Without selected book query first indexed Asset child for each unlinked parent.
2. For each distinct truthy first book recalculate both maps and replace corresponding assets with matching amounts or zero then extend membership.

**Edge cases**

- For each distinct truthy first book recalculate both maps and replace corresponding assets with matching amounts or zero then extend membership.

**Evidence** [fixed_asset_register.py L289–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L289-L302) `value_assets_on_first_finance_book`; [fixed_asset_register.py L305–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L305-L318) `get_first_finance_books`

**Tests cited** `TestFixedAssetRegister.test_asset_with_only_named_finance_books_is_valued_on_its_first_book`

---

<a id="e-assets-270"></a>

### E-ASSETS-270 · Period depreciation

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Group uncancelled nonopening ledger debit less credit by submitted asset joined via against voucher, category account by company and category and company by asset. Require requested company and category expense account falling back only on null to company depreciation expense. Apply optional existing, category, center and status filters (exact In Location excludes disposed states, other truthy includes them). Include blank and null plus selected book. Restrict ledger posting inclusively only for date or fiscal mode.

**Conditions**

- Require requested company and category expense account falling back only on null to company depreciation expense.
- Restrict ledger posting inclusively only for date or fiscal mode.

**Steps**

1. Group uncancelled nonopening ledger debit less credit by submitted asset joined via against voucher, category account by company and category and company by asset.
2. Require requested company and category expense account falling back only on null to company depreciation expense.
3. Apply optional existing, category, center and status filters (exact In Location excludes disposed states, other truthy includes them).
4. Include blank and null plus selected book.
5. Restrict ledger posting inclusively only for date or fiscal mode.

**Edge cases**

- Include blank and null plus selected book.

**Evidence** [fixed_asset_register.py L321–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L321-L369) `get_asset_depreciation_amount_map`

**Tests cited** `TestFixedAssetRegister.test_reversed_depreciation_is_not_counted`

---

<a id="e-assets-271"></a>

### E-ASSETS-271 · Revaluation measure

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Sum debit less credit per submitted asset on category fixed account joined by asset category and company using against voucher. Require requested company, uncancelled nonopening entries, blank or null or selected book and inclusive posting bounds in date or fiscal mode. Apply existing, category, center and status filters using exact In Location exclusion of Sold, Scrapped and Capitalized, other truthy status inclusion. No journal subtype filter applies.

**Conditions**

- Require requested company, uncancelled nonopening entries, blank or null or selected book and inclusive posting bounds in date or fiscal mode.

**Steps**

1. Sum debit less credit per submitted asset on category fixed account joined by asset category and company using against voucher.
2. Require requested company, uncancelled nonopening entries, blank or null or selected book and inclusive posting bounds in date or fiscal mode.
3. Apply existing, category, center and status filters using exact In Location exclusion of Sold, Scrapped and Capitalized, other truthy status inclusion.
4. No journal subtype filter applies.

**Edge cases**

- Require requested company, uncancelled nonopening entries, blank or null or selected book and inclusive posting bounds in date or fiscal mode.
- No journal subtype filter applies.

**Evidence** [fixed_asset_register.py L372–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L372-L420) `get_asset_value_adjustment_map`

---

<a id="e-assets-272"></a>

### E-ASSETS-272 · Report value

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Sold, Scrapped and Capitalized show zero unless both dates exist and disposal follows date range end or fiscal end. Other statuses retain computed value. Outside those period modes end is absent.

**Conditions**

- Sold, Scrapped and Capitalized show zero unless both dates exist and disposal follows date range end or fiscal end.

**Steps**

1. Sold, Scrapped and Capitalized show zero unless both dates exist and disposal follows date range end or fiscal end.
2. Other statuses retain computed value.
3. Outside those period modes end is absent.

**Edge cases**

- Sold, Scrapped and Capitalized show zero unless both dates exist and disposal follows date range end or fiscal end.
- Outside those period modes end is absent.

**Formula**

Value = net purchase − opening depreciation − period depreciation + period revaluation

**Evidence** [fixed_asset_register.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L127-L137) `get_asset_value`; [fixed_asset_register.py L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L140-L144) `is_disposed_by`; [fixed_asset_register.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L147-L151) `get_report_end_date`

**Tests cited** `TestFixedAssetRegister.test_disposed_assets_have_no_value`, `TestFixedAssetRegister.test_asset_disposed_after_period_keeps_its_value`

---

<a id="e-assets-273"></a>

### E-ASSETS-273 · Group totals

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

For category or location fetch visible assets and apply book eligibility only to calculating assets. Compute values individually with missing amounts zero. Remove identity and state fields and combine in first-seen order adding only net, opening, depreciation and value. Hidden adjustment stays first. Company column exists without group data. Omit chart.

**Conditions**

- For category or location fetch visible assets and apply book eligibility only to calculating assets.
- Compute values individually with missing amounts zero.
- Remove identity and state fields and combine in first-seen order adding only net, opening, depreciation and value.
- Company column exists without group data.

**Steps**

1. For category or location fetch visible assets and apply book eligibility only to calculating assets.
2. Compute values individually with missing amounts zero.
3. Remove identity and state fields and combine in first-seen order adding only net, opening, depreciation and value.
4. Hidden adjustment stays first.
5. Company column exists without group data.
6. Omit chart.

**Edge cases**

- Compute values individually with missing amounts zero.

**Evidence** [fixed_asset_register.py L62–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L62-L74) `get_data`; [fixed_asset_register.py L423–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L423-L464) `get_group_by_data`; [fixed_asset_register.py L497–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L497-L542) `get_columns`

**Tests cited** `TestFixedAssetRegister.test_group_by_shows_only_permitted_assets`

---

<a id="e-assets-274"></a>

### E-ASSETS-274 · Detail columns

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Show identifier, name, category, status, purchase and availability dates, net cost, value, opening depreciation, period depreciation, center, department, vendor, location and company in order. Monetary columns use company default currency.

**Steps**

1. Show identifier, name, category, status, purchase and availability dates, net cost, value, opening depreciation, period depreciation, center, department, vendor, location and company in order.
2. Monetary columns use company default currency.

**Evidence** [fixed_asset_register.py L544–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L544-L625) `get_columns`

---

<a id="e-assets-275"></a>

### E-ASSETS-275 · Monthly chart

`report` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

Skip empty data. Outside period modes span minimum through maximum populated purchase date, else use selected field and period. Advance inclusive monthly buckets from start through day before next month anniversary capped at end, aligning first date range bucket to month end. Label by ending abbreviated month and year. Add value and depreciation to first containing bucket for each dated row, combining equal labels. Return stacked bars rounded to two places.

**Conditions**

- Skip empty data.
- Advance inclusive monthly buckets from start through day before next month anniversary capped at end, aligning first date range bucket to month end.
- Add value and depreciation to first containing bucket for each dated row, combining equal labels.
- Date range buckets require both endpoints.

**Steps**

1. Skip empty data.
2. Outside period modes span minimum through maximum populated purchase date, else use selected field and period.
3. Advance inclusive monthly buckets from start through day before next month anniversary capped at end, aligning first date range bucket to month end.
4. Label by ending abbreviated month and year.
5. Add value and depreciation to first containing bucket for each dated row, combining equal labels.
6. Return stacked bars rounded to two places.

**Refused when**

- Date range buckets require both endpoints.

**Edge cases**

- Skip empty data.

**Evidence** [fixed_asset_register.py L200–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L200-L259) `prepare_chart_data`; [financial_statements.py L209–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L209-L302) `<module>`; [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `<module>`

**Tests cited** `TestFixedAssetRegister.test_chart_of_a_fiscal_year_starting_mid_month`

---

<a id="e-assets-276"></a>

### E-ASSETS-276 · Register controls

`report` · trigger `client` · applies to Fixed Asset Register · confidence high

Require user default company and grouping selection initially ungrouped. Offer category or location grouping, status blank or Disposed or default In Location, category, center, existing only, book and default inclusion initially on. Period initially unset. Show dates defaulting to preceding twelve months through today for range, current year endpoints for fiscal mode and purchase or availability basis default purchase for either.

**Conditions**

- Require user default company and grouping selection initially ungrouped.
- Offer category or location grouping, status blank or Disposed or default In Location, category, center, existing only, book and default inclusion initially on.

**Steps**

1. Require user default company and grouping selection initially ungrouped.
2. Offer category or location grouping, status blank or Disposed or default In Location, category, center, existing only, book and default inclusion initially on.
3. Period initially unset.
4. Show dates defaulting to preceding twelve months through today for range, current year endpoints for fiscal mode and purchase or availability basis default purchase for either.

**Edge cases**

- Offer category or location grouping, status blank or Disposed or default In Location, category, center, existing only, book and default inclusion initially on.

**Evidence** [fixed_asset_register.js L4–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.js#L4-L104) `<module>`

---
