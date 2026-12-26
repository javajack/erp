---
title: "E-ASSETS: rules 121 to 240"
description: "Rule catalogue for Fixed assets, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Fixed assets](/kb/assets-projects/e-assets/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-assets-121"></a>

### E-ASSETS-121 · Consumed eligibility

`validation` · trigger `called-by:AssetCapitalization.validate_consumed_asset_item` · applies to Asset Capitalization · confidence high

For each named consumed asset compare with target then check state, document status and ownership. Empty identifiers skip these checks.

**Conditions**

- For each named consumed asset compare with target then check state, document status and ownership.
- Empty identifiers skip these checks.
- Target cannot consume itself.
- Draft, Scrapped, Sold or Capitalized state blocks consumption.
- Draft document requires submission.
- Cancelled document cannot be consumed.
- Company mismatch requires same company.

**Steps**

1. For each named consumed asset compare with target then check state, document status and ownership.
2. Empty identifiers skip these checks.

**Refused when**

- Target cannot consume itself.
- Draft, Scrapped, Sold or Capitalized state blocks consumption.
- Draft document requires submission.
- Cancelled document cannot be consumed.
- Company mismatch requires same company.

**Edge cases**

- Empty identifiers skip these checks.

**Evidence** [asset_capitalization.py L288–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L288-L319) `AssetCapitalization.validate_consumed_asset_item`

---

<a id="e-assets-122"></a>

### E-ASSETS-122 · Consumption uniqueness and date

`validation` · trigger `called-by:AssetCapitalization.validate_duplicate_consumed_assets` · applies to Asset Capitalization · confidence high

Check every asset identifier including blanks for repetition. For each row require posting no earlier than latest linked depreciation across all books when present.

**Conditions**

- For each row require posting no earlier than latest linked depreciation across all books when present.
- Repeated asset reports duplicate row.
- Earlier posting reports latest depreciation bound.

**Steps**

1. Check every asset identifier including blanks for repetition.
2. For each row require posting no earlier than latest linked depreciation across all books when present.

**Refused when**

- Repeated asset reports duplicate row.
- Earlier posting reports latest depreciation bound.

**Edge cases**

- For each row require posting no earlier than latest linked depreciation across all books when present.

**Evidence** [asset_capitalization.py L321–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L321-L326) `AssetCapitalization.validate_duplicate_consumed_assets`; [asset_capitalization.py L328–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L328-L336) `AssetCapitalization.validate_consumed_asset_disposal_date`

**Tests cited** `TestAssetCapitalization.test_consumed_asset_cannot_be_added_twice`, `TestAssetCapitalization.test_capitalization_before_the_last_booked_depreciation_is_refused`

---

<a id="e-assets-123"></a>

### E-ASSETS-123 · Service eligibility

`validation` · trigger `called-by:AssetCapitalization.validate_service_item` · applies to Asset Capitalization · confidence high

For coded rows check service classification, numeric quantity and rate before item lifetime. Default missing center to cached company center even without code.

**Conditions**

- For coded rows check service classification, numeric quantity and rate before item lifetime.
- Default missing center to cached company center even without code.
- Stock or fixed items require service replacement.
- Nonpositive quantity requires positive units.
- Nonpositive rate prompts for positive amount.

**Steps**

1. For coded rows check service classification, numeric quantity and rate before item lifetime.
2. Default missing center to cached company center even without code.

**Refused when**

- Stock or fixed items require service replacement.
- Nonpositive quantity requires positive units.
- Nonpositive rate prompts for positive amount.

**Edge cases**

- Default missing center to cached company center even without code.

**Evidence** [asset_capitalization.py L338–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L338-L355) `AssetCapitalization.validate_service_item`

**Tests cited** `TestAssetCapitalization.test_capitalize_only_service_item`

---

<a id="e-assets-124"></a>

### E-ASSETS-124 · Warehouse quantity and rate refresh

`defaulting` · trigger `validate and api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.AssetCapitalization.set_warehouse_details` · applies to Asset Capitalization · confidence high

The method requires write permission on the capitalization. For every consumed stock row that has both an item and a warehouse, it reads the previous ledger quantity and the incoming rate for a withdrawal of the row's stock quantity at the posting date and time, passing the row's serial, batch and bundle details, the voucher, the company and the row's `allow_zero_valuation_rate` flag as an integer, and writes `actual_qty` and `valuation_rate` to the row. It then splits rates among rows that share a queue (rule [E-ASSETS-116](/kb/rules/e-assets-1/#e-assets-116)). It runs from the form and also inside every validation, so rates typed by a user are replaced.

**Refused when**

- A user without write permission on the capitalization is refused.

**Edge cases**

- Rows without an item or a warehouse keep their values.

**Evidence** [asset_capitalization.py L378–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L378-L388) `AssetCapitalization.set_warehouse_details`; [asset_capitalization.py L404–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L404-L420) `AssetCapitalization.get_args_for_incoming_rate`; [asset_capitalization.py L97–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L97-L104) `AssetCapitalization.validate`; [asset_capitalization.py L853–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L853-L856) `_get_warehouse_details`

---

<a id="e-assets-125"></a>

### E-ASSETS-125 · Refresh sources

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.AssetCapitalization.set_asset_values` · applies to Asset Capitalization · confidence high

`set_asset_values` on an Asset Capitalization requires write permission on the document. For every consumed asset row that names an asset it uses the row finance book, or else the header finance book. It sets `current_asset_value` to the value after depreciation of the asset for that book, and `asset_value` to the value the asset would have if disposed of on the document posting date. Rows without an asset are left unchanged.

**Refused when**

- A user without write permission on the capitalization is refused.

**Evidence** [asset_capitalization.py L390–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L390-L402) `AssetCapitalization.set_asset_values`

---

<a id="e-assets-126"></a>

### E-ASSETS-126 · Capitalization total

`calculation` · trigger `called-by:AssetCapitalization.calculate_totals` · applies to Asset Capitalization · confidence high

Reset all three subtotals. Round numeric stock quantity times valuation rate and service quantity times rate to respective amount precision, and consumed value to asset value precision. Write rows, sum each category then round each subtotal at its own precision. Copy rounded grand total to target incoming rate.

**Steps**

1. Reset all three subtotals.
2. Round numeric stock quantity times valuation rate and service quantity times rate to respective amount precision, and consumed value to asset value precision.
3. Write rows, sum each category then round each subtotal at its own precision.
4. Copy rounded grand total to target incoming rate.

**Formula**

Total = round(stock subtotal + asset subtotal + service subtotal, total precision)

**Evidence** [asset_capitalization.py L422–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L422-L446) `AssetCapitalization.calculate_totals`

**Tests cited** `TestAssetCapitalization.test_capitalization_with_perpetual_inventory`

---

<a id="e-assets-127"></a>

### E-ASSETS-127 · Stock consumption

`posting` · trigger `called-by:AssetCapitalization.update_stock_ledger` · applies to Asset Capitalization · confidence high

Construct a stock movement per stock row with negative numeric quantity and bundle. Reverse list order on cancellation and dispatch only nonempty lists.

**Conditions**

- Construct a stock movement per stock row with negative numeric quantity and bundle.
- Reverse list order on cancellation and dispatch only nonempty lists.

**Steps**

1. Construct a stock movement per stock row with negative numeric quantity and bundle.
2. Reverse list order on cancellation and dispatch only nonempty lists.

**Edge cases**

- Construct a stock movement per stock row with negative numeric quantity and bundle.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | consumption | source warehouse | negative stock units | Reverse order through stock controller |

**Evidence** [asset_capitalization.py L448–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L448-L463) `AssetCapitalization.update_stock_ledger`

**Tests cited** `TestAssetCapitalization.test_capitalization_with_perpetual_inventory`

---

<a id="e-assets-128"></a>

### E-ASSETS-128 · Ledger dispatch

`automation` · trigger `called-by:AssetCapitalization.make_gl_entries` · applies to Asset Capitalization · confidence high

On submission use supplied nonempty entries or build stock, asset, service then target lines with supplied or fetched inventory map, debit precision, stock ledger details and distinct counterpart set. Post nonempty list without merging passing repost flag. Cancelled documents reverse voucher by type and name.

**Conditions**

- On submission use supplied nonempty entries or build stock, asset, service then target lines with supplied or fetched inventory map, debit precision, stock ledger details and distinct counterpart set.
- Post nonempty list without merging passing repost flag.

**Steps**

1. On submission use supplied nonempty entries or build stock, asset, service then target lines with supplied or fetched inventory map, debit precision, stock ledger details and distinct counterpart set.
2. Post nonempty list without merging passing repost flag.
3. Cancelled documents reverse voucher by type and name.

**Evidence** [asset_capitalization.py L465–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L465-L475) `AssetCapitalization.make_gl_entries`; [asset_capitalization.py L477–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L477-L498) `AssetCapitalization.get_gl_entries`

**Tests cited** `TestAssetCapitalization.test_rebuilding_gl_entries_does_not_dispose_the_consumed_asset_again`

---

<a id="e-assets-129"></a>

### E-ASSETS-129 · Target account

`defaulting` · trigger `called-by:AssetCapitalization.get_target_account` · applies to Asset Capitalization · confidence high

For target category with work in progress enabled prefer category work in progress for this company. Otherwise or when unavailable use target fixed account.

**Conditions**

- For target category with work in progress enabled prefer category work in progress for this company.
- Otherwise or when unavailable use target fixed account.

**Steps**

1. For target category with work in progress enabled prefer category work in progress for this company.
2. Otherwise or when unavailable use target fixed account.

**Edge cases**

- Otherwise or when unavailable use target fixed account.
- Only the category's account row for the company is consulted for work in progress; a company-level default work-in-progress account, which category validation accepts as sufficient, is not used here and the target fixed asset account is debited instead.

**Evidence** [asset_capitalization.py L500–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L500-L512) `AssetCapitalization.get_target_account`; [asset_category.py L146–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L146-L149) `AssetCategory.valide_cwip_account`

**Tests cited** `TestAssetCapitalization.test_capitalization_with_wip_composite_asset`

---

<a id="e-assets-130"></a>

### E-ASSETS-130 · Stock credit

`posting` · trigger `called-by:AssetCapitalization.get_gl_entries_for_consumed_stock_items` · applies to Asset Capitalization · confidence high

For each matching ledger detail under stock row name credit negative stock value difference rounded first at debit precision. Use mapped account for perpetual inventory else company default expense, passing inventory currency in either case. Record counterpart, row center and row or header project. Skip unmatched rows.

**Conditions**

- For each matching ledger detail under stock row name credit negative stock value difference rounded first at debit precision.
- Skip unmatched rows.

**Steps**

1. For each matching ledger detail under stock row name credit negative stock value difference rounded first at debit precision.
2. Use mapped account for perpetual inventory else company default expense, passing inventory currency in either case.
3. Record counterpart, row center and row or header project.
4. Skip unmatched rows.

**Edge cases**

- For each matching ledger detail under stock row name credit negative stock value difference rounded first at debit precision.
- Skip unmatched rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | target | inventory or company expense | negated rounded stock change | Reverse capitalization |

**Evidence** [asset_capitalization.py L514–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L514-L542) `AssetCapitalization.get_gl_entries_for_consumed_stock_items`

**Tests cited** `TestAssetCapitalization.test_capitalization_with_perpetual_inventory`, `TestAssetCapitalization.test_capitalization_with_periodical_inventory`

---

<a id="e-assets-131"></a>

### E-ASSETS-131 · Consume assets

`posting` · trigger `called-by:AssetCapitalization.get_gl_entries_for_consumed_asset_items` · applies to Asset Capitalization · confidence high

Skip composite components. For other rows generate disposal using row value as proceeds, row or header book, capitalization identity and posting date. Set target against each returned line, apply item context and collect its account.

**Conditions**

- Skip composite components.

**Steps**

1. Skip composite components.
2. For other rows generate disposal using row value as proceeds, row or header book, capitalization identity and posting date.
3. Set target against each returned line, apply item context and collect its account.

**Edge cases**

- Skip composite components.
- The proceeds are the row's `asset_value`, so any difference from the carrying value read at posting time goes to the disposal account.
- The lines are rebuilt from the asset's current data each time the ledger is regenerated, including on repost.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | accumulated depreciation and loss | fixed gross and gain | disposal amounts in base and account currencies | Reverse capitalization |

**Evidence** [asset_capitalization.py L544–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L544-L563) `AssetCapitalization.get_gl_entries_for_consumed_asset_items`; [depreciation.py L699–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L699-L737) `get_gl_entries_on_asset_disposal`; [asset_capitalization.py L120–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L120-L123) `AssetCapitalization.on_submit`

**Tests cited** `TestAssetCapitalization.test_capitalize_composite_component`

---

<a id="e-assets-132"></a>

### E-ASSETS-132 · Service credit

`posting` · trigger `called-by:AssetCapitalization.get_gl_entries_for_consumed_service_items` · applies to Asset Capitalization · confidence high

Credit each expense account at debit precision against target using row center, row or header project and document or generic remarks. Add account to counterpart set.

**Steps**

1. Credit each expense account at debit precision against target using row center, row or header project and document or generic remarks.
2. Add account to counterpart set.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | target | service expense | rounded service amount | Reverse capitalization |

**Evidence** [asset_capitalization.py L565–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L565-L585) `AssetCapitalization.get_gl_entries_for_consumed_service_items`

**Tests cited** `TestAssetCapitalization.test_capitalize_only_service_item`

---

<a id="e-assets-133"></a>

### E-ASSETS-133 · Balance target

`posting` · trigger `called-by:AssetCapitalization.get_gl_entries_for_target_item` · applies to Asset Capitalization · confidence high

Sum numeric credits less debits of built lines and round at debit precision. Only if nonzero append this debit at header center against comma-separated distinct accounts with document or default remarks.

**Conditions**

- Only if nonzero append this debit at header center against comma-separated distinct accounts with document or default remarks.

**Steps**

1. Sum numeric credits less debits of built lines and round at debit precision.
2. Only if nonzero append this debit at header center against comma-separated distinct accounts with document or default remarks.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | target | consumption net | rounded net credit | Reverse capitalization |

**Evidence** [asset_capitalization.py L587–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L587-L603) `AssetCapitalization.get_gl_entries_for_target_item`

**Tests cited** `TestAssetCapitalization.test_backdated_receipt_revalues_consumed_stock_on_repost`

---

<a id="e-assets-134"></a>

### E-ASSETS-134 · Target cost

`state` · trigger `called-by:AssetCapitalization.update_target_asset` · applies to Asset Capitalization · confidence high

Add grand total rounded to total precision to target net purchase, purchase and total cost by direct write, negating on cancellation. Display target link with reminder to configure depreciation and submit.

**Conditions**

- Display target link with reminder to configure depreciation and submit.

**Steps**

1. Add grand total rounded to total precision to target net purchase, purchase and total cost by direct write, negating on cancellation.
2. Display target link with reminder to configure depreciation and submit.

**Edge cases**

- The same message asking to set depreciation details and submit the asset is shown on cancellation too.
- Only `net_purchase_amount`, `purchase_amount` and `total_asset_cost` change; `value_after_depreciation` is not written here.

**Evidence** [asset_capitalization.py L605–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L605-L616) `AssetCapitalization.update_target_asset`; [asset_capitalization.py L618–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L618-L626) `AssetCapitalization.add_to_target_asset_cost`; [asset_capitalization.py L397–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L397-L399) `AssetCapitalization.set_asset_values`

**Tests cited** `TestAssetCapitalization.test_capitalization_and_submitted_target_asset_are_cancelled_together`

---

<a id="e-assets-135"></a>

### E-ASSETS-135 · Revaluation repost

`state` · trigger `called-by:AssetCapitalization.update_stock_item_rate` · applies to Asset Capitalization · confidence high

Take first stock row matching name, replace rate and recompute totals. Round total difference to total precision. Zero exits without persistence. Otherwise update child and parent directly, adding difference to target only for draft.

**Conditions**

- Zero exits without persistence.
- Otherwise update child and parent directly, adding difference to target only for draft.
- Submitted target with nonzero change requires cancelling target and capitalization before repost.

**Steps**

1. Take first stock row matching name, replace rate and recompute totals.
2. Round total difference to total precision.
3. Zero exits without persistence.
4. Otherwise update child and parent directly, adding difference to target only for draft.

**Refused when**

- Submitted target with nonzero change requires cancelling target and capitalization before repost.

**Edge cases**

- Zero exits without persistence.
- Otherwise update child and parent directly, adding difference to target only for draft.

**Evidence** [asset_capitalization.py L628–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L628-L652) `AssetCapitalization.update_stock_item_rate`

**Tests cited** `TestAssetCapitalization.test_backdated_receipt_revalues_consumed_stock_on_repost`

---

<a id="e-assets-136"></a>

### E-ASSETS-136 · Consume once

`state` · trigger `called-by:AssetCapitalization.dispose_consumed_assets` · applies to Asset Capitalization · confidence high

On submission depreciate noncomponents through posting with linked notes and reload. Set disposal date on every consumed asset including components, force Capitalized and log activity. This occurs independently of ledger rebuilding.

**Conditions**

- On submission depreciate noncomponents through posting with linked notes and reload.

**Steps**

1. On submission depreciate noncomponents through posting with linked notes and reload.
2. Set disposal date on every consumed asset including components, force Capitalized and log activity.
3. This occurs independently of ledger rebuilding.

**Evidence** [asset_capitalization.py L654–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L654-L670) `AssetCapitalization.dispose_consumed_assets`; [asset_capitalization.py L687–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L687-L695) `AssetCapitalization.set_consumed_asset_status`

**Tests cited** `TestAssetCapitalization.test_rebuilding_gl_entries_does_not_dispose_the_consumed_asset_again`

---

<a id="e-assets-137"></a>

### E-ASSETS-137 · Restore consumption

`state` · trigger `called-by:AssetCapitalization.restore_consumed_asset_items` · applies to Asset Capitalization · confidence high

When a capitalization is cancelled, each consumed asset first has its status recomputed and a restoration activity logged. Then, if the asset calculates depreciation, the depreciation booked for the disposal is reversed where required and the schedules are rebuilt with a restoration note. The disposal date is cleared last.

**Edge cases**

- The status is computed before the depreciation reversal and while `disposal_date` is still set, so it reflects the carrying value before restoration and applies no repair or maintenance overlay; this method does not recompute it afterwards.

**Evidence** [asset_capitalization.py L672–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L672-L685) `AssetCapitalization.restore_consumed_asset_items`; [asset_capitalization.py L687–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L687-L703) `AssetCapitalization.set_consumed_asset_status`; [asset.py L928–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L928-L930) `Asset.has_pending_repair`; [asset.py L922–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L922-L924) `Asset.has_due_maintenance`

**Tests cited** `TestAssetCapitalization.test_capitalization_and_submitted_target_asset_are_cancelled_together`

---

<a id="e-assets-138"></a>

### E-ASSETS-138 · Form access

`permission` · trigger `called-by:check_capitalization_access` · applies to Asset Capitalization · confidence high

The shared lookup check tests permission on Asset Capitalization itself and does not use its company argument.

**Conditions**

- Lack of form permission denies lookup.

**Refused when**

- Lack of form permission denies lookup.

**Evidence** [asset_capitalization.py L706–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L706-L712) `check_capitalization_access`

---

<a id="e-assets-139"></a>

### E-ASSETS-139 · Target item and center

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_target_item_details` · applies to Asset Capitalization · confidence high

`get_target_item_details` checks access to the Asset Capitalization form and returns the item name as `target_item_name` and a default `cost_center`. The cost center comes from `get_default_cost_center`, which here receives only the item and company. When item, item group and brand defaults are all non-empty it takes the buying cost center (the selling one only if a customer were given), in that order of item, group and brand. Otherwise it reads item, group and brand defaults in turn and returns at once the first selling or buying cost center found, preferring selling. If none results, the company cost center is used, and a cost center of another company yields none.

**Evidence** [asset_capitalization.py L715–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L715-L739) `get_target_item_details`; [get_item_details.py L1239–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1239-L1285) `<module>`; [asset_capitalization.py L726–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L726-L739) `get_target_item_details`

---

<a id="e-assets-140"></a>

### E-ASSETS-140 · Target projection

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_target_asset_details` · applies to Asset Capitalization · confidence high

Check form access. With target require asset select, read label, item and company and recheck form access. Return target item code, label under `asset_name` and fixed account by item and supplied company or null without item.

**Conditions**

- With target require asset select, read label, item and company and recheck form access.
- Return target item code, label under `asset_name` and fixed account by item and supplied company or null without item.
- Missing select prevents target access.

**Steps**

1. Check form access.
2. With target require asset select, read label, item and company and recheck form access.
3. Return target item code, label under `asset_name` and fixed account by item and supplied company or null without item.

**Refused when**

- Missing select prevents target access.

**Evidence** [asset_capitalization.py L742–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L742-L767) `get_target_asset_details`

---

<a id="e-assets-141"></a>

### E-ASSETS-141 · Stock lookup

`permission` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_consumed_stock_item_details` · applies to Asset Capitalization · confidence high

Require stock ledger permission and cached item permission when specified. After internal defaults require access to any returned warehouse.

**Conditions**

- Require stock ledger permission and cached item permission when specified.
- After internal defaults require access to any returned warehouse.
- No ledger permission denies lookup.
- No item permission denies selection.
- Inaccessible warehouse blocks returned details.

**Steps**

1. Require stock ledger permission and cached item permission when specified.
2. After internal defaults require access to any returned warehouse.

**Refused when**

- No ledger permission denies lookup.
- No item permission denies selection.
- Inaccessible warehouse blocks returned details.

**Evidence** [asset_capitalization.py L771–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L771-L781) `get_consumed_stock_item_details`

**Tests cited** `TestAssetCapitalization.test_stock_lookups_still_need_stock_ledger_access`

---

<a id="e-assets-142"></a>

### E-ASSETS-142 · Stock defaults

`defaulting` · trigger `called-by:_get_consumed_stock_item_details` · applies to Asset Capitalization · confidence high

Return cached name and stock unit, clear batch and serial, default falsy numeric quantity to one and derive center. With item prefer set warehouse then first permitted default from item, group, brand then context warehouse then permitted company default. With code and warehouse request details using negative quantity, posting timestamp, original tracking, voucher and company. Else return zero rate and actual balance.

**Conditions**

- With item prefer set warehouse then first permitted default from item, group, brand then context warehouse then permitted company default.
- With code and warehouse request details using negative quantity, posting timestamp, original tracking, voucher and company.

**Steps**

1. Return cached name and stock unit, clear batch and serial, default falsy numeric quantity to one and derive center.
2. With item prefer set warehouse then first permitted default from item, group, brand then context warehouse then permitted company default.
3. With code and warehouse request details using negative quantity, posting timestamp, original tracking, voucher and company.
4. Else return zero rate and actual balance.

**Edge cases**

- With code and warehouse request details using negative quantity, posting timestamp, original tracking, voucher and company.
- Else return zero rate and actual balance.

**Evidence** [asset_capitalization.py L785–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L785-L829) `_get_consumed_stock_item_details`; [get_item_details.py L835–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L835-L878) `<module>`

---

<a id="e-assets-143"></a>

### E-ASSETS-143 · Stock balance

`permission` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_warehouse_details` · applies to Asset Capitalization · confidence medium

Decode JSON if necessary and return empty result without item or warehouse. Otherwise public access checks item, warehouse and stock ledger. Internally check supplied company against any Item company restriction, return previous stock ledger balance or zero and incoming rate suppressing missing-rate errors.

**Conditions**

- Decode JSON if necessary and return empty result without item or warehouse.
- Otherwise public access checks item, warehouse and stock ledger.
- Denied item blocks access.
- Denied warehouse blocks access.
- Denied stock ledger blocks access.
- A company outside nonempty allowed companies is forbidden.

**Steps**

1. Decode JSON if necessary and return empty result without item or warehouse.
2. Otherwise public access checks item, warehouse and stock ledger.
3. Internally check supplied company against any Item company restriction, return previous stock ledger balance or zero and incoming rate suppressing missing-rate errors.

**Refused when**

- Denied item blocks access.
- Denied warehouse blocks access.
- Denied stock ledger blocks access.
- A company outside nonempty allowed companies is forbidden.

**Edge cases**

- Decode JSON if necessary and return empty result without item or warehouse.
- Otherwise public access checks item, warehouse and stock ledger.
- Internally check supplied company against any Item company restriction, return previous stock ledger balance or zero and incoming rate suppressing missing-rate errors.

**Open questions**

- How do stock valuation modes and timestamp ties determine previous balance and incoming rate.

**Evidence** [asset_capitalization.py L832–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L832-L843) `get_warehouse_details`; [asset_capitalization.py L846–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L846-L856) `_get_warehouse_details`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `<module>`

**Tests cited** `TestAssetCapitalization.test_stock_lookups_still_need_stock_ledger_access`

---

<a id="e-assets-144"></a>

### E-ASSETS-144 · Asset lookup

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_consumed_asset_details` · applies to Asset Capitalization · confidence high

`get_consumed_asset_details` supplies the values of a consumed asset row. It checks access to the capitalization form and, when an asset is named, requires select access on it (or read access unless the user only has select), then checks form access again for the asset company. It returns the asset item code, asset name and item name. It returns `current_asset_value` for the given finance book and `asset_value` as of disposal on the posting date, both 0 without an asset. When the asset has an item it also returns the fixed asset account of its category for the given company and a default cost center for the item; without an item the account is empty.

**Refused when**

- A user lacking the required access to the named asset is refused.

**Evidence** [asset_capitalization.py L860–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L860-L910) `get_consumed_asset_details`

---

<a id="e-assets-145"></a>

### E-ASSETS-145 · Service defaults

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_service_item_details` · applies to Asset Capitalization · confidence high

`get_service_item_details` checks access to the capitalization form and returns, for a service row, the item name, `qty` (the given quantity, or 1 when it is empty or zero), `uom` (the item purchase unit, or else its stock unit), an expense account and a cost center. For this document type the expense account is the first set of the item default, item group default, brand default and the account already on the row.

**Evidence** [asset_capitalization.py L914–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L914-L935) `get_service_item_details`; [get_item_details.py L1199–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1199-L1204) `<module>`

---

<a id="e-assets-146"></a>

### E-ASSETS-146 · Tagged receipt items

`integration` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_items_tagged_to_wip_composite_asset` · applies to Asset Capitalization · confidence high

`get_items_tagged_to_wip_composite_asset` returns the purchase receipt rows collected for a composite asset. It requires select access to the target asset and form access for its company, then reads all submitted Purchase Receipt Item rows whose `wip_composite_asset` is that asset, and requires read access to every receipt involved. Rows not flagged `is_fixed_asset` go to a stock list and flagged rows to an asset list, each through its own filter (see [E-ASSETS-147](/kb/rules/e-assets-2/#e-assets-147)). The stock list is returned first.

**Refused when**

- A user without select access to the target asset is refused.
- A user who cannot read one of the receipts is refused.

**Edge cases**

- Only `target_asset` is read from the request; the finance book and posting date sent by the form are not used when the asset rows are valued.

**Evidence** [asset_capitalization.py L938–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L938-L986) `get_items_tagged_to_wip_composite_asset`; [asset_capitalization.py L1020–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L1020-L1023) `process_fixed_asset`; [asset_capitalization.js L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L149-L154) `<module>`

**Tests cited** `TestAssetCapitalization.test_items_tagged_to_wip_composite_asset`

---

<a id="e-assets-147"></a>

### E-ASSETS-147 · Tagged row reuse

`integration` · trigger `called-by:process_stock_item` · applies to Asset Capitalization · confidence high

Return nonfixed row data unless submitted capitalization stock child with same receipt detail, parent type and stock table exists. For fixed rows find one asset by item and receipt excluding Draft, Scrapped, Sold and Capitalized without detail filter. Skip missing matches, otherwise merge receipt then consumed asset details into asset data and return enriched row.

**Conditions**

- Return nonfixed row data unless submitted capitalization stock child with same receipt detail, parent type and stock table exists.
- For fixed rows find one asset by item and receipt excluding Draft, Scrapped, Sold and Capitalized without detail filter.
- Skip missing matches, otherwise merge receipt then consumed asset details into asset data and return enriched row.

**Steps**

1. Return nonfixed row data unless submitted capitalization stock child with same receipt detail, parent type and stock table exists.
2. For fixed rows find one asset by item and receipt excluding Draft, Scrapped, Sold and Capitalized without detail filter.
3. Skip missing matches, otherwise merge receipt then consumed asset details into asset data and return enriched row.

**Edge cases**

- Skip missing matches, otherwise merge receipt then consumed asset details into asset data and return enriched row.
- The lookup of consumed asset details is given no posting date and no finance book, so the disposal-date value is computed for the current date by the date parser.
- The asset filter lists only those four statuses, so an asset whose status is Cancelled is not excluded. Only one asset is returned for a receipt line's item and receipt.

**Evidence** [asset_capitalization.py L989–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L989-L1005) `process_stock_item`; [asset_capitalization.py L1008–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L1008-L1026) `process_fixed_asset`; [asset_capitalization.py L976–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L976-L986) `get_items_tagged_to_wip_composite_asset`; [asset_capitalization.py L888–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L888-L890) `get_consumed_asset_details`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [asset.py L968–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L968-L971) `Asset.get_status`; [depreciation.py L903–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L903-L906) `calculate_value_after_depreciation_on_disposal_date`

**Tests cited** `TestAssetCapitalization.test_items_tagged_to_wip_composite_asset`

---

<a id="e-assets-148"></a>

### E-ASSETS-148 · Nondepreciable gate

`validation` · trigger `validate` · applies to Asset Category · confidence high

Before checking books, account types, currency, work in progress and changes, check nondepreciable selection against submitted calculating assets of this category.

**Conditions**

- Before checking books, account types, currency, work in progress and changes, check nondepreciable selection against submitted calculating assets of this category.
- Submitted, Partially Depreciated, In Maintenance or Out of Order matches block disabling depreciation.

**Refused when**

- Submitted, Partially Depreciated, In Maintenance or Out of Order matches block disabling depreciation.

**Evidence** [asset_category.py L39–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L39-L45) `AssetCategory.validate`; [asset_category.py L47–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L47-L59) `AssetCategory.validate_non_depreciable_category`; [asset_category.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L17-L17) `<module>`

**Tests cited** `TestAssetCategory.test_non_depreciable_check_includes_assets_under_repair`

---

<a id="e-assets-149"></a>

### E-ASSETS-149 · Category book bounds

`validation` · trigger `called-by:AssetCategory.validate_finance_books` · applies to Asset Category · confidence high

For every category book validate integer period count and frequency, then numeric salvage percent and rate. Zero salvage and zero rate are permitted.

**Conditions**

- Count or frequency below one requires positive value.
- Salvage outside zero through 100 inclusive requires a valid percentage.
- Negative rate requires nonnegative depreciation.

**Steps**

1. For every category book validate integer period count and frequency, then numeric salvage percent and rate.
2. Zero salvage and zero rate are permitted.

**Refused when**

- Count or frequency below one requires positive value.
- Salvage outside zero through 100 inclusive requires a valid percentage.
- Negative rate requires nonnegative depreciation.

**Edge cases**

- Zero salvage and zero rate are permitted.

**Evidence** [asset_category.py L61–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L61-L72) `AssetCategory.validate_finance_books`

**Tests cited** `TestAssetCategory.test_depreciation_settings_are_checked`

---

<a id="e-assets-150"></a>

### E-ASSETS-150 · Account currencies

`validation` · trigger `called-by:AssetCategory.validate_account_currency` · applies to Asset Category · confidence high

Collect each populated fixed, accumulated, expense or work in progress account whose currency differs from row company default. Report the first collected mismatch.

**Conditions**

- Different currency rejects the account with row and role.

**Steps**

1. Collect each populated fixed, accumulated, expense or work in progress account whose currency differs from row company default.
2. Report the first collected mismatch.

**Refused when**

- Different currency rejects the account with row and role.

**Evidence** [asset_category.py L74–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L74-L94) `AssetCategory.validate_account_currency`; [asset_category.py L10–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L10-L15) `<module>`

---

<a id="e-assets-151"></a>

### E-ASSETS-151 · Category account types

`validation` · trigger `called-by:AssetCategory.validate_account_types` · applies to Asset Category · confidence high

For each populated role require respectively Fixed Asset, Accumulated Depreciation, Depreciation and Capital Work in Progress account types. Then check company, group and disabled in that order.

**Conditions**

- For each populated role require respectively Fixed Asset, Accumulated Depreciation, Depreciation and Capital Work in Progress account types.
- Wrong type requires changing type or account.
- Wrong company rejects the row.
- Group account requires a leaf.
- Disabled account is unavailable.

**Steps**

1. For each populated role require respectively Fixed Asset, Accumulated Depreciation, Depreciation and Capital Work in Progress account types.
2. Then check company, group and disabled in that order.

**Refused when**

- Wrong type requires changing type or account.
- Wrong company rejects the row.
- Group account requires a leaf.
- Disabled account is unavailable.

**Evidence** [asset_category.py L96–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L96-L123) `AssetCategory.validate_account_types`; [asset_category.py L125–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L125-L140) `AssetCategory.validate_account_details`

**Tests cited** `TestAssetCategory.test_account_company_group_and_disabled_are_checked`

---

<a id="e-assets-152"></a>

### E-ASSETS-152 · Work in progress coverage

`validation` · trigger `called-by:AssetCategory.valide_cwip_account` · applies to Asset Category · confidence high

Only when enabled collect companies with neither row nor company work in progress account. Empty table yields no failures.

**Conditions**

- Only when enabled collect companies with neither row nor company work in progress account.
- Any uncovered company requires account setup on category or listed company.

**Steps**

1. Only when enabled collect companies with neither row nor company work in progress account.
2. Empty table yields no failures.

**Refused when**

- Any uncovered company requires account setup on category or listed company.

**Edge cases**

- Empty table yields no failures.

**Evidence** [asset_category.py L143–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L143-L159) `AssetCategory.valide_cwip_account`

**Tests cited** `TestAssetCategory.test_cwip_accounting`

---

<a id="e-assets-153"></a>

### E-ASSETS-153 · Protect account history

`validation` · trigger `called-by:AssetCategory.validate_account_change_for_existing_assets` · applies to Asset Category · confidence high

Skip without prior document. Compare each previously populated role against last current row per company, treating removal as change. For changed roles query one asset in company and category below cancelled status excluding Sold, Scrapped and Capitalized, requiring submitted or receipt or invoice present.

**Conditions**

- Skip without prior document.
- A matching active asset prevents changing or removing those roles.

**Steps**

1. Skip without prior document.
2. Compare each previously populated role against last current row per company, treating removal as change.
3. For changed roles query one asset in company and category below cancelled status excluding Sold, Scrapped and Capitalized, requiring submitted or receipt or invoice present.

**Refused when**

- A matching active asset prevents changing or removing those roles.

**Edge cases**

- Skip without prior document.

**Evidence** [asset_category.py L161–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L161-L181) `AssetCategory.validate_account_change_for_existing_assets`; [asset_category.py L183–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L183-L201) `AssetCategory.has_active_assets`; [asset_category.py L10–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L10-L16) `<module>`

**Tests cited** `TestAssetCategory.test_accounts_cannot_change_while_active_assets_exist`

---

<a id="e-assets-154"></a>

### E-ASSETS-154 · Category lookup

`integration` · trigger `called-by:get_asset_category_account` · applies to Asset Category · confidence high

A fixed item replaces supplied category. Otherwise when category or company missing discard a nonfixed account argument and if no account remains load both from asset or clear both. Return requested field from a category account row by parent and company even when an account argument survived.

**Conditions**

- Otherwise when category or company missing discard a nonfixed account argument and if no account remains load both from asset or clear both.
- Return requested field from a category account row by parent and company even when an account argument survived.

**Steps**

1. A fixed item replaces supplied category.
2. Otherwise when category or company missing discard a nonfixed account argument and if no account remains load both from asset or clear both.
3. Return requested field from a category account row by parent and company even when an account argument survived.

**Edge cases**

- Otherwise when category or company missing discard a nonfixed account argument and if no account remains load both from asset or clear both.

**Evidence** [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `get_asset_category_account`

---

<a id="e-assets-155"></a>

### E-ASSETS-155 · Schedule identity

`validation` · trigger `validate` · applies to Asset Depreciation Schedule · confidence high

Look for one schedule below cancelled status for asset and exact book or unset book. If absent or self, generate when book index missing. Independently regenerate saved shift-based drafts, then validate manual terms.

**Conditions**

- If absent or self, generate when book index missing.
- Another named-book match reports duplicate for that book.
- Another unnamed match reports duplicate for asset.

**Steps**

1. Look for one schedule below cancelled status for asset and exact book or unset book.
2. If absent or self, generate when book index missing.
3. Independently regenerate saved shift-based drafts, then validate manual terms.

**Refused when**

- Another named-book match reports duplicate for that book.
- Another unnamed match reports duplicate for asset.

**Edge cases**

- If absent or self, generate when book index missing.

**Evidence** [asset_depreciation_schedule.py L54–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L54-L59) `AssetDepreciationSchedule.validate`; [asset_depreciation_schedule.py L61–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L61-L87) `AssetDepreciationSchedule.validate_another_asset_depr_schedule_does_not_exist`; [asset_depreciation_schedule.py L173–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L173-L176) `AssetDepreciationSchedule.update_shift_depr_schedule`

**Tests cited** `TestAssetDepreciationSchedule.test_throw_error_if_another_asset_depr_schedule_exist`

---

<a id="e-assets-156"></a>

### E-ASSETS-156 · Manual terms

`validation` · trigger `called-by:AssetDepreciationSchedule.validate_manual_schedule` · applies to Asset Depreciation Schedule · confidence high

Only for Manual without rescheduled flag compare every row including booked against asset availability. Check total then recompute accumulated amounts.

**Conditions**

- Only for Manual without rescheduled flag compare every row including booked against asset availability.
- Nonpositive numeric charge requires positive amount.
- Earlier schedule date requires availability or later.

**Steps**

1. Only for Manual without rescheduled flag compare every row including booked against asset availability.
2. Check total then recompute accumulated amounts.

**Refused when**

- Nonpositive numeric charge requires positive amount.
- Earlier schedule date requires availability or later.

**Evidence** [asset_depreciation_schedule.py L89–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L89-L98) `AssetDepreciationSchedule.validate_manual_schedule`; [asset_depreciation_schedule.py L100–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L100-L109) `AssetDepreciationSchedule.validate_manual_row`

**Tests cited** `TestAssetDepreciationSchedule.test_manual_schedule_rows_are_validated`

---

<a id="e-assets-157"></a>

### E-ASSETS-157 · Manual reconciliation

`validation` · trigger `called-by:AssetDepreciationSchedule.validate_manual_total` · applies to Asset Depreciation Schedule · confidence high

Sum numeric charges with no journal. Compare against numeric carrying less residual after separately rounding both sides to carrying precision.

**Conditions**

- Sum numeric charges with no journal.
- Compare against numeric carrying less residual after separately rounding both sides to carrying precision.
- Mismatch requires pending total equal depreciable balance.

**Steps**

1. Sum numeric charges with no journal.
2. Compare against numeric carrying less residual after separately rounding both sides to carrying precision.

**Refused when**

- Mismatch requires pending total equal depreciable balance.

**Edge cases**

- Sum numeric charges with no journal.

**Evidence** [asset_depreciation_schedule.py L111–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L111-L124) `AssetDepreciationSchedule.validate_manual_total`

**Tests cited** `TestAssetDepreciationSchedule.test_manual_schedule_is_validated_on_submit`

---

<a id="e-assets-158"></a>

### E-ASSETS-158 · Activate schedule

`state` · trigger `on_submit` · applies to Asset Depreciation Schedule · confidence high

On submission load the asset and persist Active only after confirming depreciation enabled and submitted status.

**Conditions**

- On submission load the asset and persist Active only after confirming depreciation enabled and submitted status.
- Calculation disabled prevents activation.
- Unsubmitted parent requires submission.

**Refused when**

- Calculation disabled prevents activation.
- Unsubmitted parent requires submission.

**Evidence** [asset_depreciation_schedule.py L126–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L126-L128) `AssetDepreciationSchedule.on_submit`; [asset_depreciation_schedule.py L130–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L130-L143) `AssetDepreciationSchedule.validate_asset`

---

<a id="e-assets-159"></a>

### E-ASSETS-159 · Schedule cancellation

`state` · trigger `called-by:AssetDepreciationSchedule.before_cancel` · applies to Asset Depreciation Schedule · confidence high

Preserving journals bypasses parent check and journal cancellation. Otherwise require parent outside submitted status. Persist Cancelled and cancel each linked journal after checking draft status.

**Conditions**

- Otherwise require parent outside submitted status.
- Persist Cancelled and cancel each linked journal after checking draft status.
- Submitted asset requires cancellation through asset.
- Draft linked journal prevents schedule cancellation.

**Steps**

1. Preserving journals bypasses parent check and journal cancellation.
2. Otherwise require parent outside submitted status.
3. Persist Cancelled and cancel each linked journal after checking draft status.

**Refused when**

- Submitted asset requires cancellation through asset.
- Draft linked journal prevents schedule cancellation.

**Edge cases**

- Otherwise require parent outside submitted status.

**Evidence** [asset_depreciation_schedule.py L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L145-L154) `AssetDepreciationSchedule.before_cancel`; [asset_depreciation_schedule.py L156–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L156-L159) `AssetDepreciationSchedule.on_cancel`; [asset_depreciation_schedule.py L161–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L161-L171) `AssetDepreciationSchedule.cancel_depreciation_entries`

**Tests cited** `TestAssetDepreciationSchedule.test_active_schedule_is_cancelled_only_with_asset`

---

<a id="e-assets-160"></a>

### E-ASSETS-160 · Schedule snapshot

`defaulting` · trigger `called-by:AssetDepreciationSchedule.get_finance_book_row` · applies to Asset Depreciation Schedule · confidence high

Use supplied row or load one by asset parent and matching book or unset. Copy asset name, both opening figures default zero and net amount. Snapshot book identity and index, method, count, frequency, rate, carrying, residual, daily and shift flags and mark Draft.

**Steps**

1. Use supplied row or load one by asset parent and matching book or unset.
2. Copy asset name, both opening figures default zero and net amount.
3. Snapshot book identity and index, method, count, frequency, rate, carrying, residual, daily and shift flags and mark Draft.

**Edge cases**

- Copy asset name, both opening figures default zero and net amount.

**Evidence** [asset_depreciation_schedule.py L178–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L178-L191) `AssetDepreciationSchedule.get_finance_book_row`; [asset_depreciation_schedule.py L193–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L193-L210) `AssetDepreciationSchedule.fetch_asset_details`

---

<a id="e-assets-161"></a>

### E-ASSETS-161 · Draft helper

`integration` · trigger `called-by:make_draft_asset_depr_schedule` · applies to Asset Depreciation Schedule · confidence medium

The function `make_draft_asset_depr_schedule` creates a new schedule document and passes the asset document and the finance book row to the schedule generator, whose parameters are a finance book row and a disposal date, then inserts it and returns its name. The generator loads the asset from the new document's empty `asset` field, so the arguments do not match what it expects. No caller of this function was found in the application.

**Open questions**

- The absence of callers rests on a text search of the application.

**Evidence** [asset_depreciation_schedule.py L213–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L213-L220) `make_draft_asset_depr_schedule`; [deppreciation_schedule_controller.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L29-L37) `DepreciationScheduleController.create_depreciation_schedule`; [deppreciation_schedule_controller.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L29-L31) `DepreciationScheduleController.create_depreciation_schedule`

---

<a id="e-assets-162"></a>

### E-ASSETS-162 · Batch lifecycle

`automation` · trigger `called-by:convert_draft_asset_depr_schedules_into_active` · applies to Asset Depreciation Schedule · confidence high

Visit each asset book, submitting the matching draft during activation or cancelling the matching active schedule during cancellation. Skip absent matches.

**Conditions**

- Visit each asset book, submitting the matching draft during activation or cancelling the matching active schedule during cancellation.
- Skip absent matches.

**Steps**

1. Visit each asset book, submitting the matching draft during activation or cancelling the matching active schedule during cancellation.
2. Skip absent matches.

**Edge cases**

- Skip absent matches.

**Evidence** [asset_depreciation_schedule.py L223–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L223-L230) `convert_draft_asset_depr_schedules_into_active`; [asset_depreciation_schedule.py L233–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L233-L240) `cancel_asset_depr_schedules`

**Tests cited** `TestDepreciationBasics.test_depreciation_schedules_are_set_up_for_multiple_finance_books`

---

<a id="e-assets-163"></a>

### E-ASSETS-163 · Replace schedules

`state` · trigger `called-by:reschedule_depreciation` · applies to Asset Depreciation Schedule · confidence high

Find each current schedule regardless of status below cancelled. During disposal skip books at or below residual. Copy submitted schedule, reuse draft or allocate new linked schedule. Refresh rate, regenerate through optional disposal, attach notes and mark rescheduled. Cancel submitted predecessor preserving journals and ignoring permissions then submit replacement ignoring permissions.

**Conditions**

- During disposal skip books at or below residual.

**Steps**

1. Find each current schedule regardless of status below cancelled.
2. During disposal skip books at or below residual.
3. Copy submitted schedule, reuse draft or allocate new linked schedule.
4. Refresh rate, regenerate through optional disposal, attach notes and mark rescheduled.
5. Cancel submitted predecessor preserving journals and ignoring permissions then submit replacement ignoring permissions.

**Edge cases**

- During disposal skip books at or below residual.
- The replacement is submitted, so activation requires a submitted asset that calculates depreciation (rule [E-ASSETS-158](/kb/rules/e-assets-2/#e-assets-158)).
- A replacement is marked rescheduled, which exempts a Manual schedule from the manual row and total checks.

**Evidence** [asset_depreciation_schedule.py L243–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L243-L271) `reschedule_depreciation`; [asset_depreciation_schedule.py L89–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L89-L91) `AssetDepreciationSchedule.validate_manual_schedule`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_keeps_rows_booked_after_a_cancelled_entry`, `TestAssetDepreciationSchedule.test_reschedule_of_fully_booked_schedule_adds_no_rows`

---

<a id="e-assets-164"></a>

### E-ASSETS-164 · Rescheduled rates

`calculation` · trigger `called-by:set_modified_depreciation_rate` · applies to Asset Depreciation Schedule · confidence high

For Written Down Value or Double Declining Balance preserve entered rates. Treat flagged rates as entered, otherwise classify using earliest schedule by creation for asset and exact or unset book including cancelled, taking method, rate, residual, count and interval. Absent history means derived. Write derived rate to book and schedule.

**Conditions**

- Treat flagged rates as entered, otherwise classify using earliest schedule by creation for asset and exact or unset book including cancelled, taking method, rate, residual, count and interval.

**Steps**

1. For Written Down Value or Double Declining Balance preserve entered rates.
2. Treat flagged rates as entered, otherwise classify using earliest schedule by creation for asset and exact or unset book including cancelled, taking method, rate, residual, count and interval.
3. Absent history means derived.
4. Write derived rate to book and schedule.

**Edge cases**

- Treat flagged rates as entered, otherwise classify using earliest schedule by creation for asset and exact or unset book including cancelled, taking method, rate, residual, count and interval.
- Absent history means derived.
- A derived rate is rounded to the finance book row's `rate_of_depreciation` precision before it is written.

**Formula**

Replacement rate = asset rate recalculated from book and rounded at book rate precision

**Evidence** [asset_depreciation_schedule.py L274–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L274-L284) `set_modified_depreciation_rate`; [asset_depreciation_schedule.py L287–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L287-L293) `is_depreciation_rate_entered`; [asset_depreciation_schedule.py L296–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L296-L310) `get_first_depreciation_schedule`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_keeps_entered_wdv_rate`, `TestAssetDepreciationSchedule.test_reschedule_recomputes_derived_wdv_rate`, `TestAssetDepreciationSchedule.test_reschedule_recomputes_derived_wdv_rate_after_salvage_adjustment`

---

<a id="e-assets-165"></a>

### E-ASSETS-165 · Temporary projection

`integration` · trigger `called-by:get_temp_depr_schedule_doc` · applies to Asset Depreciation Schedule · confidence high

Copy active asset and book schedule. For truthy replacement rows clear terms then copy date, charge, accumulated amount, journal and shift. Rebuild with supplied book and optional disposal and return unsaved.

**Conditions**

- Rebuild with supplied book and optional disposal and return unsaved.
- Missing active schedule reports asset and book.

**Steps**

1. Copy active asset and book schedule.
2. For truthy replacement rows clear terms then copy date, charge, accumulated amount, journal and shift.
3. Rebuild with supplied book and optional disposal and return unsaved.

**Refused when**

- Missing active schedule reports asset and book.

**Edge cases**

- The schedule generator reloads the asset from the database, so unsaved changes on the passed asset document are not used; only the passed finance book row is.

**Evidence** [asset_depreciation_schedule.py L313–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L313-L321) `get_temp_depr_schedule_doc`; [asset_depreciation_schedule.py L324–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L324-L332) `get_current_asset_depr`; [asset_depreciation_schedule.py L335–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L335-L348) `modify_depreciation_dchedule`; [deppreciation_schedule_controller.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L29-L33) `DepreciationScheduleController.create_depreciation_schedule`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-166"></a>

### E-ASSETS-166 · Factor map

`integration` · trigger `called-by:get_asset_shift_factors_map` · applies to Asset Depreciation Schedule · confidence high

Return every shift name mapped to its factor with later returned duplicates replacing earlier values.

**Conditions**

- Return every shift name mapped to its factor with later returned duplicates replacing earlier values.

**Evidence** [asset_depreciation_schedule.py L351–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L351-L352) `get_asset_shift_factors_map`

---

<a id="e-assets-167"></a>

### E-ASSETS-167 · Schedule retrieval

`permission` · trigger `api:erpnext.assets.doctype.asset_depreciation_schedule.asset_depreciation_schedule.get_asset_depreciation_schedule` · applies to Asset Depreciation Schedule · confidence high

Public retrieval requires asset read. Select at most one schedule by asset below cancelled status with optional status membership (wrap string as singleton) and exact book or unset when omitted. Name helper returns list, document helper loads first and row helper returns its terms. Both latter helpers return nothing without match.

**Conditions**

- Public retrieval requires asset read.
- Select at most one schedule by asset below cancelled status with optional status membership (wrap string as singleton) and exact book or unset when omitted.
- Both latter helpers return nothing without match.
- Asset read denial blocks public lookup.

**Steps**

1. Public retrieval requires asset read.
2. Select at most one schedule by asset below cancelled status with optional status membership (wrap string as singleton) and exact book or unset when omitted.
3. Name helper returns list, document helper loads first and row helper returns its terms.
4. Both latter helpers return nothing without match.

**Refused when**

- Asset read denial blocks public lookup.

**Evidence** [asset_depreciation_schedule.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L355-L360) `get_asset_depreciation_schedule`; [asset_depreciation_schedule.py L363–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L363-L369) `get_depr_schedule`; [asset_depreciation_schedule.py L372–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L372-L380) `get_asset_depr_schedule_doc`; [asset_depreciation_schedule.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L383-L403) `get_asset_depr_schedule_name`

**Tests cited** `TestAssetDepreciationSchedule.test_schedule_is_read_only_with_asset_permission`

---

<a id="e-assets-168"></a>

### E-ASSETS-168 · Month opening

`calculation` · trigger `called-by:is_first_day_of_the_month` · applies to Asset Depreciation Schedule · confidence high

Compare parsed input with parsed first day of its month. Only equality identifies a month opening.

**Conditions**

- Compare parsed input with parsed first day of its month.
- Only equality identifies a month opening.

**Steps**

1. Compare parsed input with parsed first day of its month.
2. Only equality identifies a month opening.

**Formula**

Month opening = date equals first day

**Evidence** [asset_depreciation_schedule.py L406–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L406-L409) `is_first_day_of_the_month`

---

<a id="e-assets-169"></a>

### E-ASSETS-169 · Preserve posted prefix

`state` · trigger `called-by:DepreciationScheduleController.create_depreciation_schedule` · applies to Asset Depreciation Schedule · confidence high

Record disposal cutoff, load asset and book, snapshot inputs then retain all original terms for reference. Keep prefix before first missing journal or entire list if none. Reserve linked rows after gap separately. Generate from gap then recompute cumulative charges.

**Conditions**

- Keep prefix before first missing journal or entire list if none.
- Reserve linked rows after gap separately.

**Steps**

1. Record disposal cutoff, load asset and book, snapshot inputs then retain all original terms for reference.
2. Keep prefix before first missing journal or entire list if none.
3. Reserve linked rows after gap separately.
4. Generate from gap then recompute cumulative charges.

**Edge cases**

- Keep prefix before first missing journal or entire list if none.

**Evidence** [deppreciation_schedule_controller.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L29-L37) `DepreciationScheduleController.create_depreciation_schedule`; [deppreciation_schedule_controller.py L39–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L39-L48) `DepreciationScheduleController.clear`

**Tests cited** `TestDepreciationBasics.test_clear_depr_schedule`, `TestDepreciationBasics.test_clear_depr_schedule_for_multiple_finance_books`, `TestAssetDepreciationSchedule.test_reschedule_keeps_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-170"></a>

### E-ASSETS-170 · Generation loop

`automation` · trigger `called-by:DepreciationScheduleController.create` · applies to Asset Depreciation Schedule · confidence high

Initialize pending and yearly opening from book carrying, month-end flag from start, zero prior and current charges, no fiscal end and skipping off. Compute remaining months, count, proration and days or years. Iterate from gap to exclusive final count unless stopped. Refresh fiscal opening, prior charge and date. Reuse booked dates before calculating Straight Line or Manual via linear method and others via declining method. At or beyond disposal handle disposal then break, otherwise adjust first or final prorated term.

**Conditions**

- Initialize pending and yearly opening from book carrying, month-end flag from start, zero prior and current charges, no fiscal end and skipping off.
- Iterate from gap to exclusive final count unless stopped.
- Reuse booked dates before calculating Straight Line or Manual via linear method and others via declining method.
- At or beyond disposal handle disposal then break, otherwise adjust first or final prorated term.

**Steps**

1. Initialize pending and yearly opening from book carrying, month-end flag from start, zero prior and current charges, no fiscal end and skipping off.
2. Compute remaining months, count, proration and days or years.
3. Iterate from gap to exclusive final count unless stopped.
4. Refresh fiscal opening, prior charge and date.
5. Reuse booked dates before calculating Straight Line or Manual via linear method and others via declining method.
6. At or beyond disposal handle disposal then break, otherwise adjust first or final prorated term.

**Edge cases**

- Initialize pending and yearly opening from book carrying, month-end flag from start, zero prior and current charges, no fiscal end and skipping off.
- At or beyond disposal handle disposal then break, otherwise adjust first or final prorated term.

**Evidence** [deppreciation_schedule_controller.py L50–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L50-L79) `DepreciationScheduleController.create`; [deppreciation_schedule_controller.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L126-L138) `DepreciationScheduleController.initialize_variables`; [deppreciation_schedule_controller.py L508–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L508-L512) `DepreciationScheduleController.get_depreciation_amount`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_of_fully_booked_schedule_adds_no_rows`

---

<a id="e-assets-171"></a>

### E-ASSETS-171 · Residual correction

`calculation` · trigger `called-by:DepreciationScheduleController.create` · applies to Asset Depreciation Schedule · confidence high

Round charge at net precision and break on zero. Subtract and round pending at net precision. On final mismatch or any undershoot correct charge at schedule carrying precision and skip subsequent generated terms. Append only if positive at net precision. Always merge remaining booked rows.

**Conditions**

- On final mismatch or any undershoot correct charge at schedule carrying precision and skip subsequent generated terms.
- Append only if positive at net precision.

**Steps**

1. Round charge at net precision and break on zero.
2. Subtract and round pending at net precision.
3. On final mismatch or any undershoot correct charge at schedule carrying precision and skip subsequent generated terms.
4. Append only if positive at net precision.
5. Always merge remaining booked rows.

**Edge cases**

- Round charge at net precision and break on zero.
- On final mismatch or any undershoot correct charge at schedule carrying precision and skip subsequent generated terms.

**Formula**

Corrected charge = round(charge + (rounded pending − residual))

**Evidence** [deppreciation_schedule_controller.py L81–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L81-L97) `DepreciationScheduleController.create`; [deppreciation_schedule_controller.py L447–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L447-L461) `DepreciationScheduleController.adjust_depr_amount_for_salvage_value`

**Tests cited** `TestDepreciationBasics.test_asset_expected_value_after_useful_life`

---

<a id="e-assets-172"></a>

### E-ASSETS-172 · Keep rows booked after an unposted row

`state` · trigger `called-by:DepreciationScheduleController.add_booked_row` · applies to Asset Depreciation Schedule · confidence high

While a depreciation schedule is regenerated, a row that already carries a journal entry but sits after the first unposted row is reused as it is when the loop reaches the same schedule date, and no new charge is computed for that period. Reused rows do not change the pending amount. Any such row whose date the loop never produces is still kept: at the end it is merged with the generated rows and the whole list is re-ordered by date.

**Conditions**

- A row is reused only when its schedule date equals the date the loop computed, compared as calendar dates; only the first matching reserved row is taken, and it is removed from the reserved list.
- The final merge runs only when reserved rows remain.

**Steps**

1. For each period compute the regular schedule date.
2. If a reserved booked row has that date, append it unchanged and move to the next period.
3. After the loop, if reserved rows remain, clear the schedule, sort generated and reserved rows together by ascending date and append them again.

**Edge cases**

- A booked row dated off the regular cycle, or after the loop stopped early, survives through the final merge.

**Evidence** [deppreciation_schedule_controller.py L99–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L99-L114) `DepreciationScheduleController.add_booked_row`; [deppreciation_schedule_controller.py L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L116-L124) `DepreciationScheduleController.add_remaining_booked_rows`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_keeps_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-173"></a>

### E-ASSETS-173 · Number of periods to generate

`calculation` · trigger `called-by:DepreciationScheduleController.get_final_number_of_depreciations` · applies to Asset Depreciation Schedule · confidence high

The number of periods to generate is the total number of depreciations less the opening booked count. One extra period is added when the first period is partial. A further extension is added when the date reached by adding the whole life, including the extra months of life, to the available-for-use date is later than the depreciation start date moved forward by the remaining number of periods.

**Conditions**

- The extension step compares the two boundary dates even when no extra months of life are recorded, so a late available-for-use date alone can also add periods.
- For Written Down Value and Double Declining Balance with a frequency other than 12 months the partial-period check is run once more after the count is fixed; it refreshes the partial flag and first-period share but does not recount.

**Steps**

1. Start with total depreciations minus opening booked depreciations, both as whole numbers.
2. Run the partial first period check and add one when it applies.
3. Take the final boundary as availability date plus total depreciations times frequency plus increase in asset life, in months.
4. Take the comparison date as depreciation start date plus (total minus opening count) times frequency, in months.
5. If the final boundary is later, add the inclusive calendar month difference between them, integer divided by frequency, plus one.
6. Recheck proration for the non-annual declining methods.

**Porting notes**

- The boundary dates use plain calendar month addition with no month-end preservation.

**Formula**

count = total - opening + (1 if partial first period) + (floor(month difference / frequency) + 1, only if the final boundary is later); month difference = year difference x 12 + month number difference + 1

**Evidence** [deppreciation_schedule_controller.py L140–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L140-L149) `DepreciationScheduleController.get_final_number_of_depreciations`; [deppreciation_schedule_controller.py L151–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L151-L169) `DepreciationScheduleController.set_final_number_of_depreciations_considering_increase_in_asset_life`; [deppreciation_schedule_controller.py L171–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L171-L176) `DepreciationScheduleController.is_wdv_or_dd_non_yearly_pro_rata`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestAssetRepair.test_increase_in_asset_life`

---

<a id="e-assets-174"></a>

### E-ASSETS-174 · Detect a partial first period

`calculation` · trigger `called-by:DepreciationScheduleController._check_is_pro_rata` · applies to Asset Depreciation Schedule · confidence high

The first period is partial when the days from the start of use to the first posting date are fewer than the days of one full period. For Straight Line and Manual the posting date is first moved back by one frequency per opening booked period, and the days are counted from the available-for-use date. For other methods the days up to the depreciation start date are counted from the day after the preceding regular date when opening periods exist, otherwise from the available-for-use date. The share days divided by full days is remembered for shift weighting.

**Conditions**

- For Straight Line and Manual with a non-zero opening count the moved-back date is forced to the end of its month.
- A full period is the day difference between the chosen date and the same date one frequency earlier; that earlier date is forced to month end when the chosen date is a month end. The full period is not counted inclusively, while the used days add one.
- The partial flag is set only when used days are strictly fewer than full days.

**Steps**

1. Clear the partial flag.
2. Choose the period end date and the start of use according to the method.
3. Count used days inclusively and full days of one period.
4. Refuse when used days are zero or negative.
5. Store the share and set the partial flag when used days are fewer than full days.

**Refused when**

- Used days of zero or less: the message says the asset already has booked periods and the depreciation start date must be at least that many periods after the available-for-use date.

**Porting notes**

- A second indicator for non-annual declining proration is set here and never cleared by this check.

**Formula**

first period share = used days / full days

**Evidence** [deppreciation_schedule_controller.py L178–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L178-L215) `DepreciationScheduleController._check_is_pro_rata`; [deppreciation_schedule_controller.py L217–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L217-L228) `DepreciationScheduleController._get_modified_available_for_use_date_for_existing_assets`; [deppreciation_schedule_controller.py L230–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L230-L234) `DepreciationScheduleController.get_total_days`

**Tests cited** `TestDepreciationBasics.test_check_is_pro_rata`, `TestAssetDepreciationSchedule.test_complete_opening_periods`

---

<a id="e-assets-175"></a>

### E-ASSETS-175 · Scale a charge to part of a period

`calculation` · trigger `called-by:DepreciationScheduleController._get_pro_rata_amt` · applies to Asset Depreciation Schedule · confidence high

A charge for part of a period is the current full charge multiplied by the inclusive number of days in the interval and divided by the days of one full period. The full period is the one ending on the originally scheduled date when the caller supplies it, otherwise on the end of the interval. The helper also returns the inclusive day count and the inclusive calendar month difference.

**Edge cases**

- No rounding and no upper limit are applied here; callers round or cap the result.

**Formula**

scaled = charge x (to_date - from_date + 1) / full period days

**Evidence** [deppreciation_schedule_controller.py L236–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L236-L240) `DepreciationScheduleController._get_pro_rata_amt`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

---

<a id="e-assets-176"></a>

### E-ASSETS-176 · Months of life still to be depreciated

`calculation` · trigger `called-by:DepreciationScheduleController.get_number_of_pending_months` · applies to Asset Depreciation Schedule · confidence high

Pending months are the total life in months (total depreciations times frequency, plus any increase in asset life) less the months already covered: those of the retained posted prefix or opening periods, plus those of rows posted after an unposted gap.

**Conditions**

- A posted row after the gap counts one full frequency only when it and the preceding row are consecutive dates of the regular cycle: the month offset from the depreciation start date divides evenly by the frequency and both dates equal the regular dates for that index and the one before.
- Any other posted row counts the fraction of months from the day after the preceding original row through its own date.
- The first row of the gap itself is unposted and is never counted.

**Steps**

1. Compute total months of life including the extension.
2. Count months covered up to the last booked date.
3. Add months covered by each posted row after the gap.
4. Subtract both from total months.

**Formula**

pending_months = total x frequency + increase_in_asset_life - months covered by the prefix - months covered after the gap

**Evidence** [deppreciation_schedule_controller.py L242–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L242-L251) `DepreciationScheduleController.get_number_of_pending_months`; [deppreciation_schedule_controller.py L253–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L253-L263) `DepreciationScheduleController.get_months_booked_after_gap`; [deppreciation_schedule_controller.py L265–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L265-L270) `DepreciationScheduleController.get_months_covered`; [deppreciation_schedule_controller.py L272–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L272-L283) `DepreciationScheduleController.is_full_period`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_counts_booked_months_by_period`, `TestAssetDepreciationSchedule.test_reschedule_counts_partial_rows_booked_after_a_cancelled_entry`, `TestAssetDepreciationSchedule.test_reschedule_counts_short_month_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-177"></a>

### E-ASSETS-177 · Months covered by the retained prefix or opening periods

`calculation` · trigger `called-by:DepreciationScheduleController.get_last_booked_depreciation_date` · applies to Asset Depreciation Schedule · confidence high

The last booked date is the date of the last row in the retained posted prefix; without a prefix, an asset with opening booked depreciations uses the regular date one period before the depreciation start date; otherwise there is none and nothing is covered. Coverage in months is measured up to that date from the start of the first opening period.

**Conditions**

- When the opening periods are complete (Straight Line or Manual, neither daily pro rata nor shift based, a non-zero opening count, and the day after the regular date one period before the first opening period equals the available-for-use date), coverage is the inclusive month difference from the first opening period date to the last booked date, minus one, plus the frequency.
- Otherwise coverage is the fractional month count from the computed first opening day, moved forward to the available-for-use date if earlier, up to the last booked date.

**Formula**

complete case: covered = inclusive month difference (last booked date, first period end) - 1 + frequency

**Evidence** [deppreciation_schedule_controller.py L285–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L285-L291) `DepreciationScheduleController.get_last_booked_depreciation_date`; [deppreciation_schedule_controller.py L293–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L293-L311) `DepreciationScheduleController.get_booked_depr_for_months_count`; [deppreciation_schedule_controller.py L313–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L313-L325) `DepreciationScheduleController.has_complete_opening_periods`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestAssetDepreciationSchedule.test_complete_opening_periods`

---

<a id="e-assets-178"></a>

### E-ASSETS-178 · Divisor for daily pro rata

`calculation` · trigger `called-by:DepreciationScheduleController.get_total_pending_days_or_years` · applies to Asset Depreciation Schedule · confidence high

After the counts are known the schedule fixes the divisor used by daily pro rata. When the Accounts Settings option to calculate depreciation using total days is on, pending days run from the last booked date to the final schedule date less one day, or, with no booked date, from the available-for-use date to the final schedule date with no deduction. When it is off, pending years are the pending months divided by 12.

**Settings**

- Accounts Settings `calculate_depr_using_total_days` (off by default) chooses between days and years.

**Formula**

on: pending_days = final - last_booked - 1, or final - available_for_use; off: pending_years = pending_months / 12

**Evidence** [deppreciation_schedule_controller.py L327–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L327-L337) `DepreciationScheduleController.get_total_pending_days_or_years`; [accounts_settings.json L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L495-L501) `<module>`

**Tests cited** `TestAssetDepreciationSchedule.test_daily_prorata_based_depr_after_enabling_configuration`

---

<a id="e-assets-179"></a>

### E-ASSETS-179 · Fiscal year rollover during generation

`calculation` · trigger `called-by:DepreciationScheduleController.has_fiscal_year_changed` · applies to Asset Depreciation Schedule · confidence high

For each generated period the schedule checks whether a new fiscal year has started. On the first iteration it takes the end of the fiscal year containing the depreciation start date and treats this as a change. Later, a period whose month-end date lies after that end moves the end forward by one year and counts as a change. On each change the yearly opening value is reset to the pending amount. The previous charge is re-read from the preceding stored row only for periods after the second.

**Conditions**

- The date compared is always the month end of the start date plus index times frequency, whatever day the schedule itself posts on.
- The end moves by only one year per period, even if the period is further ahead.
- For a row index above one, the previous charge is cleared and then taken from the row at the preceding index when that row exists; for the first two indexes it is left unchanged.
- The regular posting date of a period is the start date plus index times frequency months, moved to month end when the start date is a month end.

**Edge cases**

- On regeneration that begins after posted rows, the end still starts from the depreciation start date, so several consecutive periods can each be treated as a new fiscal year until the end catches up.

**Formula**

regular date = start + index x frequency months

**Evidence** [deppreciation_schedule_controller.py L339–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L339-L353) `DepreciationScheduleController.has_fiscal_year_changed`; [deppreciation_schedule_controller.py L355–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L355-L361) `DepreciationScheduleController.get_prev_depreciation_amount`; [deppreciation_schedule_controller.py L363–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L363-L370) `DepreciationScheduleController.get_next_schedule_date`; [deppreciation_schedule_controller.py L57–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L57-L61) `DepreciationScheduleController.create`

**Tests cited** `TestAssetDepreciationSchedule.test_wdv_schedule_uses_asset_company_fiscal_year`, `TestDepreciationBasics.test_depreciation_on_final_day_of_the_month`

---

<a id="e-assets-180"></a>

### E-ASSETS-180 · Final charge on sale or scrap

`calculation` · trigger `called-by:DepreciationScheduleController.set_depreciation_amount_for_disposal` · applies to Asset Depreciation Schedule · confidence high

When a disposal date is given and the current period ends on or after it, the schedule writes one last row dated on the disposal date and stops. The interval starts the day after the last row already in the schedule, or, with no rows, at the start of use (adjusted for opening periods). The charge is a day-based share and never more than the pending amount less the salvage value.

**Conditions**

- In a partial final period the date of the normal last row is first applied, and the charge is the remaining depreciable amount times used days over interval days, with used days capped at the interval days.
- In any other period the normal charge is scaled by interval days over the days of the full period ending on the scheduled date.
- The row is added only when the rounded charge is positive.

**Steps**

1. Determine the start of the interval.
2. Remaining = pending amount minus expected value after useful life.
3. Compute the day-based charge for the final partial period or for a normal period.
4. Cap it at the remaining amount and round at net purchase amount precision.
5. If positive, set the date to the disposal date and add the row.

**Edge cases**

- The pending amount is not reduced and no salvage correction is applied to this row; booked rows after the gap are still merged afterwards.

**Formula**

final partial: remaining x min(disposal - from + 1, scheduled - from + 1) / (scheduled - from + 1)

**Evidence** [deppreciation_schedule_controller.py L372–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L372-L399) `DepreciationScheduleController.set_depreciation_amount_for_disposal`

**Tests cited** `TestAssetDepreciationSchedule.test_asset_sale_in_final_partial_period`

---

<a id="e-assets-181"></a>

### E-ASSETS-181 · Pro rata first period

`calculation` · trigger `called-by:DepreciationScheduleController.set_depreciation_amount_for_first_row` · applies to Asset Depreciation Schedule · confidence high

When the first period is partial, the first charge is scaled by the days from the start of use to the depreciation start date. Without opening accumulated depreciation the start of use is the available-for-use date, and this is skipped if the India income tax calculation has flagged the schedule. With opening accumulated depreciation the start is the day after the preceding regular date when opening periods exist, and the flag is not considered. The scaled charge must be positive at net purchase amount precision.

**Conditions**

- Nothing changes when the first period is full.
- Applies to the row with index zero only, so a schedule regenerated after posted rows does not revisit it.

**Refused when**

- Scaled charge rounding to zero or less: the net purchase amount cannot be depreciated over the total number of depreciations.

**Formula**

first charge = charge x used days / full period days

**Evidence** [deppreciation_schedule_controller.py L401–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L401-L423) `DepreciationScheduleController.set_depreciation_amount_for_first_row`; [deppreciation_schedule_controller.py L463–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L463-L474) `DepreciationScheduleController.validate_depreciation_amount_for_low_value_assets`

**Tests cited** `TestDepreciationMethods.test_schedule_for_prorated_straight_line_method`

---

<a id="e-assets-182"></a>

### E-ASSETS-182 · Last period after a partial first period

`calculation` · trigger `called-by:DepreciationScheduleController.set_depreciation_amount_for_last_row` · applies to Asset Depreciation Schedule · confidence high

When the first period was partial, the extra last period ends on the final schedule date. Without an increase in asset life that date is the available-for-use date plus (last index plus opening count) periods, moved to month end when availability is a month end; with an increase it is the boundary computed during counting. With opening accumulated depreciation the charge is scaled by the days from the scheduled date to the boundary. Otherwise, without a life increase, the charge is the normal charge less the first row of the schedule.

**Conditions**

- Runs only when the partial flag is set and the row is the last of the count.
- With a life increase and no opening accumulated depreciation the charge is not reduced here.
- The row date becomes the final boundary.
- The same subtraction applies to declining-balance and India income tax charges, because it does not depend on the method.

**Porting notes**

- The first row is taken by position in the stored schedule, so after regeneration it can be an old posted row.

**Formula**

no opening balance, no life increase: last = charge - first row charge; date = final boundary

**Evidence** [deppreciation_schedule_controller.py L425–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L425-L445) `DepreciationScheduleController.set_depreciation_amount_for_last_row`

**Tests cited** `TestAssetDepreciationSchedule.test_existing_asset_partial_first_period_with_month_end_posting_date`

---

<a id="e-assets-183"></a>

### E-ASSETS-183 · Shift recorded on each generated row

`defaulting` · trigger `called-by:DepreciationScheduleController.add_depr_schedule_row` · applies to Asset Depreciation Schedule · confidence high

Each generated row stores its date and charge, with a shift only for shift-based schedules. The shift of the row previously at the same position is reused; if there is none, a draft asset gets the default shift at lookup, and when a row is actually added a missing shift is replaced by the default for any asset. New rows carry no journal entry.

**Conditions**

- A submitted asset gets no default during lookup for positions beyond the old rows, which lets a shift allocation shorten the schedule.
- The default is the shift name of the Asset Shift Factor marked as default, read from cache.

**Refused when**

- No default Asset Shift Factor when one is needed: ask to set a default shift factor.

**Evidence** [deppreciation_schedule_controller.py L476–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L476-L488) `DepreciationScheduleController.add_depr_schedule_row`; [deppreciation_schedule_controller.py L490–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L490-L498) `DepreciationScheduleController.get_row_shift`; [deppreciation_schedule_controller.py L559–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L559-L563) `get_default_shift_name`

**Tests cited** `TestAssetShiftFactor.test_shift_based_depreciation_needs_a_default_factor`

---

<a id="e-assets-184"></a>

### E-ASSETS-184 · Running accumulated depreciation

`calculation` · trigger `called-by:DepreciationScheduleController.set_accumulated_depreciation` · applies to Asset Depreciation Schedule · confidence high

After generation the accumulated depreciation of every row, posted or new, is rebuilt: it starts from the opening accumulated depreciation and adds each row charge in list order. Only the value stored on each row is rounded at the precision of that field; the running total itself is not rounded.

**Formula**

row accumulated = round(opening + sum of charges up to the row)

**Evidence** [deppreciation_schedule_controller.py L500–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L500-L506) `DepreciationScheduleController.set_accumulated_depreciation`

**Tests cited** `TestDepreciationBasics.test_set_accumulated_depreciation`

---

<a id="e-assets-185"></a>

### E-ASSETS-185 · Days in a period for daily pro rata

`calculation` · trigger `called-by:DepreciationScheduleController._get_total_days` · applies to Asset Depreciation Schedule · confidence high

Daily pro rata counts the days of period number n from the depreciation start date: the window runs from the start date plus (n minus one) periods to one period later, both ends included. When the start date is a month end, the end is forced to month end and the window starts on the day after the month end of the earlier date, so periods do not overlap.

**Edge cases**

- When the start date is not a month end, the shared boundary day is counted in two adjacent periods.
- Index zero measures the window that ends on the depreciation start date.
- The fiscal year length used by daily pro rata also counts both its first and last day, for the fiscal year containing the schedule date.

**Porting notes**

- The frequency here is read from the schedule record itself.

**Formula**

days = to_date - from_date + 1

**Evidence** [deppreciation_schedule_controller.py L514–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L514-L520) `DepreciationScheduleController._get_total_days`; [deppreciation_schedule_controller.py L522–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L522-L524) `DepreciationScheduleController.get_total_days_in_current_depr_year`

**Tests cited** `TestAssetDepreciationSchedule.test_daily_prorata_based_depr_on_sl_method`

---

<a id="e-assets-186"></a>

### E-ASSETS-186 · Fiscal year of a date for the asset company

`calculation` · trigger `called-by:DepreciationScheduleController.get_fiscal_year` · applies to Asset Depreciation Schedule · confidence high

Fiscal year limits are those of the asset company record for the date. If no fiscal year covers the date, the company fiscal year containing today is shifted by whole years: the year offset is the inclusive month difference from its start divided by twelve, reduced by one when that difference is an exact multiple of 12, and the year ends the day before its next anniversary.

**Edge cases**

- Only the lookup for the date itself is allowed to fail silently; the lookup of the current fiscal year still raises when none exists.

**Formula**

m = inclusive month difference (date, current year start); offset = m // 12 if m % 12 else m // 12 - 1; end = start + one year - one day

**Evidence** [deppreciation_schedule_controller.py L526–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L526-L543) `DepreciationScheduleController.get_fiscal_year`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestAssetDepreciationSchedule.test_wdv_schedule_uses_asset_company_fiscal_year`

---

<a id="e-assets-187"></a>

### E-ASSETS-187 · Fractional months between two dates

`calculation` · trigger `called-by:get_elapsed_months` · applies to Asset Depreciation Schedule · confidence high

Elapsed months between two dates are counted backwards from the day after the end date: whole frequency periods are removed while the resulting date is not before the start date, and the remaining days are expressed as a fraction of the next earlier period. The result is in months.

**Formula**

months = (whole periods + remaining days / days of the earlier period) x frequency

**Evidence** [deppreciation_schedule_controller.py L546–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L546-L556) `get_elapsed_months`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_counts_partial_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-188"></a>

### E-ASSETS-188 · Straight line charge and method dispatch

`calculation` · trigger `called-by:StraightLineMethod.get_straight_line_depr_amount` · applies to Asset Depreciation Schedule · confidence high

Straight Line and Manual methods use the linear calculation; every other method goes to the declining-balance calculation. The linear basis is the finance book value after depreciation at the start of generation less the expected value after useful life. Shift-based books use shift weighting; otherwise daily pro rata books use a daily amount; otherwise the basis is divided by the pending number of periods, so each full period gets the same charge.

**Conditions**

- Shift based takes precedence over daily pro rata.
- The basis does not shrink as rows are generated.

**Edge cases**

- No rounding happens here and the divisor is not guarded against zero.

**Formula**

fixed charge = (value_after_depreciation - expected_value_after_useful_life) / (pending_months / frequency_of_depreciation)

**Evidence** [depreciation_methods.py L17–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L17-L28) `StraightLineMethod.get_straight_line_depr_amount`; [depreciation_methods.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L30-L32) `StraightLineMethod.get_fixed_depr_amount`; [deppreciation_schedule_controller.py L508–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L508-L512) `DepreciationScheduleController.get_depreciation_amount`

**Tests cited** `TestDepreciationMethods.test_schedule_for_straight_line_method`, `TestDepreciationMethods.test_schedule_for_straight_line_method_for_existing_asset`

---

<a id="e-assets-189"></a>

### E-ASSETS-189 · Daily pro rata linear charge

`calculation` · trigger `called-by:StraightLineMethod.get_daily_prorata_based_depr_amount` · applies to Asset Depreciation Schedule · confidence high

A daily pro rata linear charge is a daily amount times the days of the period. With the total-days option on, the daily amount is the depreciable value divided by pending days. With it off, the depreciable value divided by pending years gives a yearly amount, which is divided by the number of days in the fiscal year containing the schedule date, so the daily amount changes between fiscal years of different length.

**Settings**

- Accounts Settings `calculate_depr_using_total_days` selects the divisor.

**Formula**

charge = daily amount x period days; daily amount = depreciable / total_pending_days, or (depreciable / total_pending_years) / fiscal year days

**Evidence** [depreciation_methods.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L34-L38) `StraightLineMethod.get_daily_prorata_based_depr_amount`; [depreciation_methods.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L40-L46) `StraightLineMethod.get_daily_depr_amount`

**Tests cited** `TestDepreciationMethods.test_schedule_for_straight_line_method_with_daily_prorata_based`, `TestAssetDepreciationSchedule.test_daily_prorata_based_depr_after_enabling_configuration`

---

<a id="e-assets-190"></a>

### E-ASSETS-190 · Shift-weighted linear charge

`calculation` · trigger `called-by:StraightLineMethod.get_shift_depr_amount` · applies to Asset Depreciation Schedule · confidence high

A shift-based schedule spreads the depreciable value over the unposted positions in proportion to each position shift factor, and the current row gets its factor share. When there were no rows before regeneration, the plain fixed charge is used instead. A draft asset considers as many positions as the new period count, taking only shifts from the old rows; a submitted asset considers as many positions as it had rows.

**Conditions**

- Positions whose old row already has a journal entry are left out of the sum.
- Each position is weighted by its period share: 1 for every row when the first period is full; the first-period share for position zero without opening accumulated depreciation; one minus that share for the last position; otherwise 1.
- A position with no known shift contributes a factor of zero, and so produces a zero charge that ends generation.
- The period share affects only the sum; the current charge is not multiplied by it here (the first and last row adjustments do that).

**Edge cases**

- A zero factor sum is not guarded.

**Formula**

charge = depreciable / sum(factor x period share) x factor of the current row

**Evidence** [depreciation_methods.py L48–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L48-L64) `StraightLineMethod.get_shift_depr_amount`; [depreciation_methods.py L66–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L66-L77) `StraightLineMethod.get_period_share`; [depreciation_methods.py L79–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L79-L80) `StraightLineMethod.get_asset_shift_factors_map`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`, `TestAssetShiftAllocation.test_pro_rata_schedule_unchanged_on_resave`

---

<a id="e-assets-191"></a>

### E-ASSETS-191 · Declining-balance charge per fiscal year

`calculation` · trigger `called-by:WDVMethod.get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · confidence high

Written Down Value and Double Declining Balance charges that are not daily pro rata are recalculated only when the fiscal year of the schedule date differs from the one last seen: the pending amount times the rate, scaled from a year to the period length, becomes the charge. Within the same fiscal year the previously held charge is repeated. This function can be replaced by a regional override.

**Conditions**

- The held value is refreshed from the preceding stored row for rows after the second, so a repeat copies that row charge; the second row repeats the cached full-year-based charge, not the pro rata first row.

**Porting notes**

- The last seen fiscal year start is kept on the in-memory schedule object and is not reset when generation is initialised.

**Open questions**

- Can the same schedule object be regenerated twice in one request, so that the remembered fiscal year suppresses the recalculation for its first row?

**Formula**

charge = pending x rate_of_depreciation / 100 x frequency_of_depreciation / 12

**Evidence** [depreciation_methods.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L85-L86) `WDVMethod.get_wdv_or_dd_depr_amount`; [depreciation_methods.py L89–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L89-L93) `WDVMethod.calculate_wdv_or_dd_based_depreciation_amount`; [depreciation_methods.py L95–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L95-L106) `WDVMethod.get_wdv_depr_amount`; [depreciation_methods.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L108-L112) `WDVMethod.is_fiscal_year_changed`

**Tests cited** `TestDepreciationMethods.test_schedule_for_double_declining_method`, `TestDepreciationMethods.test_monthly_depreciation_by_wdv_method`

---

<a id="e-assets-192"></a>

### E-ASSETS-192 · Daily pro rata declining-balance charge

`calculation` · trigger `called-by:WDVMethod.is_fiscal_year_changed` · applies to Asset Depreciation Schedule · confidence high

For daily pro rata declining-balance books, a yearly amount equal to the pending amount times the rate is recalculated when the fiscal year of the schedule date changes. It is divided by the days of that fiscal year and multiplied by the days of the period.

**Formula**

charge = (pending x rate_of_depreciation / 100) / fiscal year days x period days

**Evidence** [depreciation_methods.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L108-L112) `WDVMethod.is_fiscal_year_changed`; [depreciation_methods.py L114–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L114-L118) `WDVMethod.get_daily_prorata_based_wdv_depr_amount`; [depreciation_methods.py L120–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L120-L127) `WDVMethod.get_daily_wdv_depr_amount`

**Tests cited** `TestAssetDepreciationSchedule.test_for_daily_prorata_based_depreciation_wdv_method_frequency_3_months`, `TestAssetDepreciationSchedule.test_for_daily_prorata_based_depreciation_wdv_method_frequency_6_months`, `TestAssetDepreciationSchedule.test_for_daily_prorata_based_depreciation_wdv_method_frequency_12_months`

---

<a id="e-assets-193"></a>

### E-ASSETS-193 · India income tax written down value, yearly and common rules

`calculation` · trigger `called-by:WDVMethod.get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

With the India Compliance regional override active, declining-balance charges of a finance book marked for income tax follow their own rules; books without a finance book name or without that mark use the standard calculation. The override marks the schedule as using the tax calculation. If the asset was in use for 180 days or fewer in the fiscal year of availability, the rate is halved for periods before the next fiscal year. For a 12-month frequency, a period dated before the next fiscal year charges the net purchase amount at that rate; later periods charge the yearly opening value at the original rate.

**Conditions**

- Days of use run from the available-for-use date to the first day of the following fiscal year; that fiscal year is looked up without a company.
- The first-year basis is the whole net purchase amount, not the pending amount, with no day-based proration.
- For later yearly periods of a daily pro rata book whose schedule date falls in a leap calendar year the charge is multiplied by 366 / 365.
- A leap year is divisible by 4 and not by 100, or divisible by 400.

**Settings**

- Finance Book `for_income_tax` enables the tax rules.

**Formula**

first year: net_purchase_amount x rate (halved if days &lt;= 180) / 100; later: yearly_opening_wdv x rate_of_depreciation / 100

**Evidence** [depreciation_methods.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L85-L86) `WDVMethod.get_wdv_or_dd_depr_amount`; [hooks.py L378–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L412) `<module>`; [asset_depreciation_schedule.py L23–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L82) `<module>`; [asset_depreciation_schedule.py L116–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L116-L117) `<module>`

---

<a id="e-assets-194"></a>

### E-ASSETS-194 · India income tax monthly written down value

`calculation` · trigger `called-by:WDVMethod.get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

Under the income tax override with a monthly frequency, the charge is a yearly amount times a fraction. Before the next fiscal year the basis is the net purchase amount at the possibly halved rate; afterwards it is the yearly opening value at the original rate. Daily pro rata books use days since the previous schedule date over the days of use in the first year, and over 365 afterwards. Other books use one over the inclusive number of months from availability to fiscal year end in the first year, and 1 / 12 afterwards. Any frequency other than 1 or 12 months is refused.

**Conditions**

- For the first row the previous date is the day before the available-for-use date; otherwise it is one frequency before the schedule date, kept at month end when the start date is a month end.
- The schedule date is the start date plus index times frequency, at month end when the start date is a month end.

**Refused when**

- A frequency other than monthly or yearly: only monthly and yearly depreciation is allowed.

**Formula**

charge = basis x rate / 100 x fraction

**Evidence** [depreciation_methods.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L85-L86) `WDVMethod.get_wdv_or_dd_depr_amount`; [hooks.py L378–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L412) `<module>`; [asset_depreciation_schedule.py L23–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L113) `<module>`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

---

<a id="e-assets-195"></a>

### E-ASSETS-195 · Maintenance plan dates on save

`validation` · trigger `validate` · applies to Asset Maintenance · confidence high

Saving an Asset Maintenance plan first requires the linked asset to be submitted. Then, for each task, the start date must be before the end date when one is given, the next due date is filled in or refreshed, it may not precede the start date, and the task status and assignee are checked.

**Conditions**

- A due date is recalculated for a task with a periodicity when it is empty, or when start date, periodicity, end date or last completion date differ from the saved task while the due date itself was not changed.
- Values are compared as text against the saved row with the same name; a new task is not treated as changed.
- A recalculation that yields nothing stores an empty due date.

**Steps**

1. Check the asset is submitted.
2. Load the member list of the maintenance team.
3. For each task: check dates, recalculate the due date, check the due date against the start date, set the status, validate the assignee.

**Refused when**

- Asset not submitted: the asset must be submitted.
- End date given and start date not earlier than it: start date should be less than end date for the task.
- Due date before start date: next due date cannot be before the start date (row number).

**Evidence** [asset_maintenance.py L34–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L34-L52) `AssetMaintenance.validate`; [asset_maintenance.py L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L54-L62) `AssetMaintenance.is_schedule_changed`; [asset_maintenance.py L76–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L76-L78) `AssetMaintenance.validate_asset`

**Tests cited** `TestAssetMaintenance.test_next_due_date_follows_a_changed_periodicity`, `TestAssetMaintenance.test_validations`, `TestAssetMaintenance.test_asset_must_be_submitted`

---

<a id="e-assets-196"></a>

### E-ASSETS-196 · Maintenance task status and assignee

`validation` · trigger `called-by:AssetMaintenance.validate_assignee` · applies to Asset Maintenance · confidence high

On save, a task that is not Cancelled becomes Overdue when its next due date is before today, and an Overdue task whose date is not past returns to Planned. It must be assigned, and the assignee must be a member of the plan maintenance team.

**Conditions**

- Cancelled tasks are skipped for both checks.
- A missing due date is read as today, so it never makes a task overdue and resets an Overdue task to Planned.
- The assignee picker on the form offers only members of the selected team whose user id contains the typed text, and requires select permission on that team.

**Refused when**

- No assignee on an unsubmitted plan: please assign the task to a member (row number).
- Assignee outside the team: the user is not a member of the maintenance team.

**Evidence** [asset_maintenance.py L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L64-L74) `AssetMaintenance.validate_assignee`; [asset_maintenance.py L80–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L80-L86) `AssetMaintenance.set_task_status`; [asset_maintenance.py L251–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L251-L259) `get_team_members`; [asset_maintenance.js L15–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.js#L15-L22) `<module>`

**Tests cited** `TestAssetMaintenance.test_cancelled_task_releases_its_log_and_assignee`

---

<a id="e-assets-197"></a>

### E-ASSETS-197 · Keep plan assignments in step with tasks

`automation` · trigger `on_update` · applies to Asset Maintenance · confidence high

After a plan is saved, every task that is not Cancelled gets a to-do assignment on the plan for its assignee, then open to-dos of users who no longer hold any such task are removed, and finally the maintenance logs are synchronised.

**Conditions**

- No new assignment is made when the user already has an open to-do on the plan, so a user holds one per plan and its text and date are not updated for later due dates or further tasks.
- The new to-do carries the task name as description and the next due date.

**Steps**

1. Assign each active task to its user.
2. Remove open plan to-dos whose user is not among the active assignees (all of them when there are none).
3. Synchronise maintenance logs.

**Evidence** [asset_maintenance.py L88–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L88-L92) `AssetMaintenance.on_update`; [asset_maintenance.py L106–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L106-L119) `AssetMaintenance.close_unassigned_todos`; [asset_maintenance.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L121-L122) `AssetMaintenance.get_active_tasks`; [asset_maintenance.py L149–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L149-L168) `assign_tasks`

**Tests cited** `TestAssetMaintenance.test_todo_of_an_unassigned_user_is_closed`, `TestAssetMaintenance.test_assign_task_to_user_whose_name_is_not_the_email`

---

<a id="e-assets-198"></a>

### E-ASSETS-198 · Deleting a maintenance plan

`state` · trigger `on_trash` · applies to Asset Maintenance · confidence high

Deleting a plan first deletes its draft maintenance logs, bypassing permissions. After the deletion the asset status is recalculated if the asset was In Maintenance.

**Conditions**

- Submitted and cancelled logs are not deleted by this step.

**Evidence** [asset_maintenance.py L94–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L94-L99) `AssetMaintenance.on_trash`; [asset_maintenance.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L101-L104) `AssetMaintenance.after_delete`

**Tests cited** `TestAssetMaintenance.test_delete_asset_maintenance_with_draft_logs`

---

<a id="e-assets-199"></a>

### E-ASSETS-199 · Cancel open logs of removed or cancelled tasks

`state` · trigger `called-by:AssetMaintenance.sync_maintenance_tasks` · applies to Asset Maintenance · confidence high

Synchronisation creates or updates the log of every task that is not Cancelled, and then marks as Cancelled every draft log of the plan in Planned or Overdue status whose task is no longer among those tasks.

**Conditions**

- The status is written directly to the database, without log validation or events.
- Submitted and completed logs are left as they are.

**Open questions**

- When a plan has no active task, does the not-in filter with an empty list select all open logs on every supported database?

**Evidence** [asset_maintenance.py L124–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L124-L146) `AssetMaintenance.sync_maintenance_tasks`

**Tests cited** `TestAssetMaintenance.test_removing_a_task_keeps_its_completed_logs`, `TestAssetMaintenance.test_cancelled_or_removed_task_cancels_only_its_open_logs`

---

<a id="e-assets-200"></a>

### E-ASSETS-200 · Next occurrence

`calculation` · trigger `api:erpnext.assets.doctype.asset_maintenance.asset_maintenance.calculate_next_due_date` · applies to Asset Maintenance · confidence high

Use later of start and completion or current timestamp if neither. Advance one day daily, seven days weekly, one, three or six months monthly, quarterly or half-yearly, and one, two or three years for respective yearly choices. Unknown interval keeps supplied next date. With end set return empty string if base or completion reaches end or proposed date exceeds end.

**Conditions**

- Use later of start and completion or current timestamp if neither.
- With end set return empty string if base or completion reaches end or proposed date exceeds end.

**Steps**

1. Use later of start and completion or current timestamp if neither.
2. Advance one day daily, seven days weekly, one, three or six months monthly, quarterly or half-yearly, and one, two or three years for respective yearly choices.
3. Unknown interval keeps supplied next date.
4. With end set return empty string if base or completion reaches end or proposed date exceeds end.

**Edge cases**

- With end set return empty string if base or completion reaches end or proposed date exceeds end.

**Formula**

Next = base plus selected calendar interval subject to end

**Evidence** [asset_maintenance.py L171–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L171-L204) `calculate_next_due_date`

**Tests cited** `TestAssetMaintenance.test_next_due_date_within_end_date`, `TestAssetMaintenance.test_completing_the_last_occurrence_schedules_no_more_maintenance`

---

<a id="e-assets-201"></a>

### E-ASSETS-201 · Create or update the open log of a task

`automation` · trigger `called-by:update_maintenance_log` · applies to Asset Maintenance · confidence high

For each active task one log in Planned or Overdue status is looked up by plan and task, whatever its document status. Without one, a new log is inserted only when the task has a next due date, carrying plan, item, task, certificate flag, description, assignee name and user, periodicity, maintenance type and due date. An existing log is updated with the assignee name, certificate flag, description, periodicity, type and due date and saved. Both writes bypass permissions.

**Conditions**

- The asset field of a new log is filled with the plan name.
- The assignee user (email) of an existing log is not updated.
- Saving runs the log validation, which sets Planned or Overdue from the due date.
- The update applies even when the task due date is empty.

**Evidence** [asset_maintenance.py L207–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L207-L246) `update_maintenance_log`

**Tests cited** `TestAssetMaintenance.test_create_asset_maintenance_with_log`

---

<a id="e-assets-202"></a>

### E-ASSETS-202 · Team member search

`permission` · trigger `api:erpnext.assets.doctype.asset_maintenance.asset_maintenance.get_team_members` · applies to Asset Maintenance · confidence high

Require team select and return member identifiers from that parent and team parent type matching substring on user identifier. Ignore supplied pagination.

**Conditions**

- Require team select and return member identifiers from that parent and team parent type matching substring on user identifier.
- Missing team select prevents lookup.

**Steps**

1. Require team select and return member identifiers from that parent and team parent type matching substring on user identifier.
2. Ignore supplied pagination.

**Refused when**

- Missing team select prevents lookup.

**Evidence** [asset_maintenance.py L250–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L250-L259) `get_team_members`

**Tests cited** `TestAssetMaintenance.test_lookups_need_read_permission`

---

<a id="e-assets-203"></a>

### E-ASSETS-203 · Maintenance counts

`report` · trigger `api:erpnext.assets.doctype.asset_maintenance.asset_maintenance.get_maintenance_log` · applies to Asset Maintenance · confidence high

Return permission-filtered log counts by status and asset for requested asset, with no document status restriction.

**Conditions**

- Return permission-filtered log counts by status and asset for requested asset, with no document status restriction.

**Edge cases**

- Return permission-filtered log counts by status and asset for requested asset, with no document status restriction.

**Evidence** [asset_maintenance.py L262–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L262-L269) `get_maintenance_log`

---

<a id="e-assets-204"></a>

### E-ASSETS-204 · Maintenance log validation

`validation` · trigger `validate` · applies to Asset Maintenance Log · confidence high

A maintenance log needs a task that belongs to its plan. A Planned or Overdue status is reset from the due date: Overdue when it is before today, otherwise Planned. A completion date is required exactly when the status is Completed and it may not be in the future.

**Conditions**

- The task picker on the log lists only tasks of the chosen plan, matching the typed text on the task id or name, after checking read permission on the plan.

**Refused when**

- No task selected.
- Task belongs to another plan.
- Completed status without completion date.
- Completion date after today.
- Completion date on a status other than Completed: set Completed or remove the date.

**Evidence** [asset_maintenance_log.py L45–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L45-L57) `AssetMaintenanceLog.validate`; [asset_maintenance_log.py L59–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L59-L67) `AssetMaintenanceLog.validate_task`; [asset_maintenance_log.py L159–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L159-L168) `get_maintenance_tasks`

**Tests cited** `TestAssetMaintenanceLog.test_task_and_completion_date_validations`, `TestAssetMaintenanceLog.test_overdue_status_follows_the_due_date`

---

<a id="e-assets-205"></a>

### E-ASSETS-205 · Submitting a maintenance log

`state` · trigger `on_submit` · applies to Asset Maintenance Log · confidence high

Only a Completed or Cancelled log can be submitted. A completion updates the task: the next due date is computed from the log periodicity, the task end date and the completion date, the last completion date is stored and the task returns to Planned. A cancelled occurrence sets the task to Cancelled. The plan is then saved in every case, and an asset that is In Maintenance has its status recalculated when it has no more due logs.

**Conditions**

- The task is updated for a completion only when its stored last completion date differs from the log completion date.
- When the end date is reached the computed due date is empty, so no further occurrence is scheduled.
- Saving the plan reruns plan validation and creates the next log; an error there blocks the submission.

**Refused when**

- Status other than Completed or Cancelled: it has to be Cancelled or Completed to submit.

**Open questions**

- The comparison of the stored date with the log value is not type-converted; does a text value from the form always count as different?

**Evidence** [asset_maintenance_log.py L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L69-L73) `AssetMaintenanceLog.on_submit`; [asset_maintenance_log.py L111–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L111-L128) `AssetMaintenanceLog.update_maintenance_task`; [asset_maintenance_log.py L130–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L130-L133) `AssetMaintenanceLog.update_asset_status`

**Tests cited** `TestAssetMaintenanceLog.test_cancelled_log_does_not_reschedule_the_task`, `TestAssetMaintenance.test_completing_the_last_occurrence_schedules_no_more_maintenance`

---

<a id="e-assets-206"></a>

### E-ASSETS-206 · Cancelling a completed maintenance log

`state` · trigger `on_cancel` · applies to Asset Maintenance Log · confidence high

Cancelling a Completed log restores the task schedule only if this log set it: the task last completion date equals the log completion date and no submitted Completed log of the same task and date was created later. The last completion date becomes the latest completion date of the other submitted Completed logs (or empty), the next due date returns to this log due date, and the task and plan are saved.

**Conditions**

- Cancelling a log with another status changes nothing.
- The plan save moves the open log of the task back to the restored due date.

**Edge cases**

- The task status is not set here; plan validation then recalculates Overdue from the restored date.

**Evidence** [asset_maintenance_log.py L75–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L75-L77) `AssetMaintenanceLog.on_cancel`; [asset_maintenance_log.py L79–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L79-L92) `AssetMaintenanceLog.revert_maintenance_task`; [asset_maintenance_log.py L94–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L94-L109) `AssetMaintenanceLog.drives_task_schedule`

**Tests cited** `TestAssetMaintenanceLog.test_cancelling_a_completed_log_reverts_the_task`, `TestAssetMaintenanceLog.test_cancelling_a_superseded_completed_log_keeps_the_schedule`

---

<a id="e-assets-207"></a>

### E-ASSETS-207 · Daily overdue marking

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset Maintenance Log · confidence high

The daily maintenance job changes Planned maintenance logs whose due date is before today to Overdue, and Planned maintenance tasks whose next due date is before today to Overdue.

**Conditions**

- Items due today stay Planned.
- Both updates are bulk database writes: no validation or events, no filter on document status, and the plan and asset are not saved.

**Evidence** [asset_maintenance_log.py L136–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L136-L154) `update_asset_maintenance_log_status`; [hooks.py L569–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L592) `<module>`

**Tests cited** `TestAssetMaintenanceLog.test_overdue_status_follows_the_due_date`

---

<a id="e-assets-208"></a>

### E-ASSETS-208 · Task search

`permission` · trigger `api:erpnext.assets.doctype.asset_maintenance_log.asset_maintenance_log.get_maintenance_tasks` · applies to Asset Maintenance Log · confidence high

Require plan read and return task identifier and label under requested maintenance parent and type with substring on either name or label, without applying page arguments.

**Conditions**

- Require plan read and return task identifier and label under requested maintenance parent and type with substring on either name or label, without applying page arguments.
- Plan read denial prevents search.

**Refused when**

- Plan read denial prevents search.

**Evidence** [asset_maintenance_log.py L158–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L158-L168) `get_maintenance_tasks`

**Tests cited** `TestAssetMaintenanceLog.test_task_query_returns_task_names`

---

<a id="e-assets-209"></a>

### E-ASSETS-209 · Team members and manager

`validation` · trigger `validate` · applies to Asset Maintenance Team · confidence high

A maintenance team may list each user only once. The maintenance manager, when set, must be one of the members; this is checked for a new team, when the manager changes, or when the manager was a member before and is removed. Membership of one user in several teams is not restricted.

**Conditions**

- Teams saved earlier with a manager outside the members can still be saved until the manager or that membership changes.

**Refused when**

- Same user twice: already a member of this team (row number).
- Manager not in the members: the manager must be a member of the team.

**Evidence** [asset_maintenance_team.py L29–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L29-L32) `AssetMaintenanceTeam.validate`; [asset_maintenance_team.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L34-L43) `AssetMaintenanceTeam.validate_unique_members`; [asset_maintenance_team.py L45–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L45-L57) `AssetMaintenanceTeam.validate_manager_is_member`; [asset_maintenance_team.py L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L83-L89) `AssetMaintenanceTeam.manager_left_members`; [asset_maintenance_team.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L91-L92) `AssetMaintenanceTeam.get_members`

**Tests cited** `TestAssetMaintenanceTeam.test_member_can_join_several_teams_but_only_once_per_team`, `TestAssetMaintenanceTeam.test_manager_must_be_a_member_and_assignees_cannot_be_removed`

---

<a id="e-assets-210"></a>

### E-ASSETS-210 · Members with tasks cannot be removed

`validation` · trigger `called-by:AssetMaintenanceTeam.validate_removed_members_have_no_tasks` · applies to Asset Maintenance Team · confidence high

Removing members from a team is refused while any of them is assigned a task that is not Cancelled in any maintenance plan that uses the team.

**Conditions**

- Only users present before the save and absent now are checked; a new team is not checked.

**Refused when**

- Removed user still assigned: reassign the maintenance tasks of the listed users first.

**Evidence** [asset_maintenance_team.py L59–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L59-L81) `AssetMaintenanceTeam.validate_removed_members_have_no_tasks`; [asset_maintenance_team.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L91-L92) `AssetMaintenanceTeam.get_members`; [asset_maintenance_team.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L94-L95) `AssetMaintenanceTeam.get_asset_maintenances`

**Tests cited** `TestAssetMaintenanceTeam.test_manager_must_be_a_member_and_assignees_cannot_be_removed`

---

<a id="e-assets-211"></a>

### E-ASSETS-211 · Which assets a movement may contain

`validation` · trigger `validate` · applies to Asset Movement · confidence high

A movement may list an asset only once. Each row asset must be submitted and not Scrapped, Sold or Capitalized, and must belong to the movement company. The purpose then decides the checks: Transfer and Issue checks location and then employee, Receipt and Transfer check location, and any other purpose, including a blank one, checks the employee. The date order is checked last for each row.

**Refused when**

- Asset repeated in another row.
- Asset unsubmitted or in a disposed status: it cannot be moved.
- Asset of another company.

**Evidence** [asset_movement.py L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L37-L42) `AssetMovement.validate`; [asset_movement.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L44-L49) `AssetMovement.validate_duplicate_assets`; [asset_movement.py L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L51-L57) `AssetMovement.validate_asset`; [asset_movement.py L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L59-L65) `AssetMovement.validate_movement`; [asset_movement.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L79-L81) `AssetMovement.validate_location_and_employee`; [asset_movement.py L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L59-L65) `AssetMovement.validate_movement`

**Tests cited** `TestAssetMovement.test_movement_of_disposed_asset_is_refused`, `TestAssetMovement.test_same_asset_twice_is_refused`

---

<a id="e-assets-212"></a>

### E-ASSETS-212 · Movement date order

`validation` · trigger `called-by:AssetMovement.validate_transaction_date` · applies to Asset Movement · confidence high

For each asset the movement date and time may not be earlier than that of the latest submitted movement of the asset, of any company. Equal times and first movements are allowed.

**Refused when**

- Earlier transaction date: it cannot be earlier than the previous movement date.

**Evidence** [asset_movement.py L67–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L67-L77) `AssetMovement.validate_transaction_date`

**Tests cited** `TestAssetMovement.test_movement_transaction_date`

---

<a id="e-assets-213"></a>

### E-ASSETS-213 · Location checks on movements

`validation` · trigger `called-by:AssetMovement.validate_location` · applies to Asset Movement · confidence high

For Transfer and for Transfer and Issue the source location defaults to the asset current location, and if entered must equal it; a target location is required and must differ from the source. For Receipt only the target location is required, and a receiving employee, if given, must belong to the movement company.

**Conditions**

- Receipt does not check the asset current location or custodian.

**Refused when**

- Entered source differs from the current location.
- No target location on a transfer.
- Source and target are the same.
- No target location on a receipt.
- Receiving employee of another company.

**Evidence** [asset_movement.py L83–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L83-L105) `AssetMovement.validate_location`

**Tests cited** `TestAssetMovement.test_movement`

---

<a id="e-assets-214"></a>

### E-ASSETS-214 · Employee checks on movements

`validation` · trigger `called-by:AssetMovement.validate_employee` · applies to Asset Movement · confidence high

For Issue (and a blank purpose) a receiving employee is required and must belong to the movement company. Transfer and Issue also requires the handing-over employee. Whenever a handing-over employee is given it must be the asset current custodian.

**Refused when**

- Transfer and Issue without From Employee.
- From Employee is not the current custodian.
- No receiving employee.
- Receiving employee of another company.

**Evidence** [asset_movement.py L107–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L107-L126) `AssetMovement.validate_employee`

**Tests cited** `TestAssetMovement.test_movement`

---

<a id="e-assets-215"></a>

### E-ASSETS-215 · Current location and custodian come from movement history

`state` · trigger `on_submit` · applies to Asset Movement · confidence high

On submit and on cancel of a movement, every listed asset gets its location and custodian recomputed separately from all submitted movements of the company. The latest one by transaction date, then by name, is used. Location comes from the target of Receipt, Transfer, or Transfer and Issue movements. Custodian comes from the receiving employee of Issue, Receipt, or Transfer and Issue movements, or of any movement that names one.

**Conditions**

- With no qualifying movement the value is blank.

**Edge cases**

- A latest Receipt or Issue without a receiving employee yields a blank custodian even if an older movement had one.
- Cancelling the only movement leaves the location as it is but clears the custodian.

**Evidence** [asset_movement.py L128–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L128-L129) `AssetMovement.on_submit`; [asset_movement.py L131–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L131-L132) `AssetMovement.on_cancel`; [asset_movement.py L134–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L134-L141) `AssetMovement.set_latest_location_and_custodian_in_asset`; [asset_movement.py L143–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L143-L155) `AssetMovement.get_latest_location_and_custodian`; [asset_movement.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L157-L172) `AssetMovement.get_latest_movement_value`; [asset_movement.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L13-L14) `<module>`

**Tests cited** `TestAssetMovement.test_last_movement_cancellation`, `TestAssetMovement.test_location_and_custodian_are_resolved_separately`

---

<a id="e-assets-216"></a>

### E-ASSETS-216 · Applying movement results and recording activity

`state` · trigger `called-by:AssetMovement.set_latest_location_and_custodian_in_asset` · applies to Asset Movement · confidence high

The custodian is written directly to the asset whenever it differs from the stored one, including clearing it. The location is written only when the movement history gives a non-blank value that differs. One asset activity entry is then recorded for the change.

**Conditions**

- New location and new custodian together: received at location and issued to employee.
- Only location changed: transferred to location.
- Only custodian changed to a person: issued to employee.
- Custodian cleared and location unchanged: returned by the former employee.
- Nothing changed: no entry.

**Edge cases**

- When the location changes and the custodian is cleared at the same time, only the location entry is written.

**Evidence** [asset_movement.py L134–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L134-L141) `AssetMovement.set_latest_location_and_custodian_in_asset`; [asset_movement.py L174–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L174-L186) `AssetMovement.update_asset_location_and_custodian`; [asset_movement.py L188–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L188-L211) `AssetMovement.log_asset_activity`

**Tests cited** `TestAssetMovement.test_return_to_current_location_logs_custodian_removal`

---

<a id="e-assets-217"></a>

### E-ASSETS-217 · Which assets can be repaired

`validation` · trigger `validate` · applies to Asset Repair · confidence high

An Asset Repair is allowed only for a submitted asset whose status is not Sold, Scrapped or Capitalized. If the status computed from its values is Fully Depreciated, capitalising the repair cost and the increase in asset life are silently switched off.

**Conditions**

- Validation order: asset, dates, purchase invoices, consumed items cost, invoice repair cost, total cost, repair status, downtime.

**Refused when**

- Asset not submitted.
- Asset sold, scrapped or capitalized: it cannot be repaired.

**Evidence** [asset_repair.py L63–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L63-L72) `AssetRepair.validate`; [asset_repair.py L82–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L82-L93) `AssetRepair.validate_asset`

**Tests cited** `TestAssetRepair.test_draft_asset_cannot_be_repaired`, `TestAssetRepair.test_capitalized_asset_cannot_be_repaired`

---

<a id="e-assets-218"></a>

### E-ASSETS-218 · Repair status, dates and downtime

`validation` · trigger `called-by:AssetRepair.validate_dates` · applies to Asset Repair · confidence high

A repair can be submitted only with status Completed. A Completed repair needs a completion date. Whenever a completion date is present its calendar day may not precede the failure date. Downtime is stored as hours followed by Hrs for a Completed repair with both dates, and cleared otherwise.

**Refused when**

- Completed without completion date.
- Completion date before failure date.
- Submitting with a status other than Completed.

**Evidence** [asset_repair.py L95–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L95-L102) `AssetRepair.validate_dates`; [asset_repair.py L282–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L282-L284) `AssetRepair.check_repair_status`; [asset_repair.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L286-L291) `AssetRepair.set_downtime`

**Tests cited** `TestAssetRepair.test_repair_with_cancelled_status_cannot_be_submitted`, `TestAssetRepair.test_completed_repair_requires_completion_date`

---

<a id="e-assets-219"></a>

### E-ASSETS-219 · Downtime

`calculation` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_downtime` · applies to Asset Repair · confidence high

`get_downtime` returns the time from the failure date and time to the completion date and time in hours, rounded to two decimals by the runtime built-in rounding. A completion earlier than the failure gives a negative figure, which is not clamped.

**Formula**

downtime = round(hours between completion_date and failure_date, 2)

**Evidence** [asset_repair.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L569-L572) `get_downtime`

**Tests cited** `TestAssetRepair.test_downtime_stays_in_sync_with_dates`

---

<a id="e-assets-220"></a>

### E-ASSETS-220 · Purchase invoices on a repair

`validation` · trigger `called-by:AssetRepair.validate_purchase_invoices` · applies to Asset Repair · confidence high

A repair may not list the same purchase invoice with the same expense account twice, and every listed invoice must be submitted. After these two checks each row is checked for a valid expense account and for its repair cost.

**Conditions**

- These checks run on every save, whether or not the cost is capitalised.
- All offending rows are listed together in one message.

**Refused when**

- Duplicate rows of invoice and expense account.
- Listed invoices that are not submitted.

**Evidence** [asset_repair.py L104–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L104-L110) `AssetRepair.validate_purchase_invoices`; [asset_repair.py L112–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L112-L131) `AssetRepair.validate_duplicate_purchase_invoices`; [asset_repair.py L133–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L133-L157) `AssetRepair.validate_purchase_invoice_status`

**Tests cited** `TestAssetRepair.test_purchase_invoice`

---

<a id="e-assets-221"></a>

### E-ASSETS-221 · Invoice expense account and amount ceiling

`validation` · trigger `called-by:AssetRepair.validate_expense_account` · applies to Asset Repair · confidence high

The expense account of a row must be one used on that invoice by a line that is neither a stock item nor a fixed asset. The row repair cost is rounded to its field precision and may not exceed the invoice expense on that account less what other submitted repairs have already allocated; the current repair is excluded from that total.

**Conditions**

- An amount equal to the available amount is accepted; no lower bound is checked here.

**Refused when**

- Expense account not from a non-stock line of the invoice.
- Repair cost above the available amount.

**Formula**

available = round(total expense on account - allocated by other repairs, repair cost precision)

**Evidence** [asset_repair.py L159–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L159-L172) `AssetRepair.validate_expense_account`; [asset_repair.py L174–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L174-L192) `AssetRepair.validate_purchase_invoice_repair_cost`; [asset_repair.py L634–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L634-L672) `_get_expense_accounts_for_purchase_invoice`; [asset_repair.py L690–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L690-L697) `_get_unallocated_repair_cost`

**Tests cited** `TestAssetRepair.test_repair_cost_exceeds_available_amount`, `TestAssetRepair.test_repair_cost_uses_exact_remaining_available_amount`

---

<a id="e-assets-222"></a>

### E-ASSETS-222 · Repair activity log and asset status refresh

`automation` · trigger `on_update` · applies to Asset Repair · confidence high

Every save in which the repair status changes (including the first) records an asset activity at once. Saving a draft, deleting or discarding a repair also queues a background refresh of the asset status after commit; deletion or discard of a Pending repair records a closing activity first. The job locks the asset row and recalculates its status.

**Conditions**

- A submitted save does not queue the refresh from here; submission queues it itself.
- In tests the job runs immediately.

**Porting notes**

- The activity is written during the save because the delayed job sees only the latest state.

**Evidence** [asset_repair.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L74-L80) `AssetRepair.on_update`; [asset_repair.py L194–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L194-L202) `AssetRepair.add_repair_activity`; [asset_repair.py L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L204-L210) `AssetRepair.update_status`; [asset_repair.py L270–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L270-L272) `AssetRepair.after_delete`; [asset_repair.py L274–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L274-L276) `AssetRepair.on_discard`; [asset_repair.py L278–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L278-L280) `AssetRepair.close_pending_repair_activity`; [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`; [asset_repair.py L546–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L546-L552) `update_asset_status_after_repair`

**Tests cited** `TestAssetRepair.test_resaving_pending_repair_does_not_log_again`, `TestAssetRepair.test_repair_events_are_logged_when_completed_before_status_jobs_run`, `TestAssetRepair.test_discarding_or_deleting_pending_repair_logs_closing_entry`

---

<a id="e-assets-223"></a>

### E-ASSETS-223 · Repair cost totals

`calculation` · trigger `called-by:AssetRepair.calculate_consumed_items_cost` · applies to Asset Repair · confidence high

Each consumed item value is valuation rate times consumed quantity, and their sum is the consumed items cost. The repair cost is the sum of the invoice row amounts. The total repair cost is the repair cost plus the consumed items cost.

**Edge cases**

- No explicit rounding is applied to the item values or the totals.
- The entered rate is replaced by the stock entry value at submission.

**Formula**

total_repair_cost = sum(invoice repair_cost) + sum(valuation_rate x consumed_quantity)

**Evidence** [asset_repair.py L212–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L212-L217) `AssetRepair.calculate_consumed_items_cost`; [asset_repair.py L219–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L219-L220) `AssetRepair.calculate_repair_cost`; [asset_repair.py L222–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L222-L223) `AssetRepair.calculate_total_repair_cost`

**Tests cited** `TestAssetRepair.test_stock_item_total_value`, `TestAssetRepair.test_total_repair_cost`

---

<a id="e-assets-224"></a>

### E-ASSETS-224 · Effects of submitting a repair

`state` · trigger `on_submit` · applies to Asset Repair · confidence high

Submitting a repair first issues the consumed stock and takes over the actual stock value. If the repair cost is capitalised it then raises the asset values, extends the life, rebuilds the depreciation schedules with a note naming the asset and repair, and posts the ledger entries. In all cases an activity is recorded and the asset status refresh is queued.

**Conditions**

- Without capitalisation no value, life, schedule or ledger change is made.

**Evidence** [asset_repair.py L225–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L225-L239) `AssetRepair.on_submit`; [asset_repair.py L530–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L530-L534) `AssetRepair.get_depreciation_note`; [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`

**Tests cited** `TestAssetRepair.test_no_increase_in_asset_value_when_not_capitalized`, `TestAssetRepair.test_increase_in_asset_value_due_to_repair_cost_capitalisation`

---

<a id="e-assets-225"></a>

### E-ASSETS-225 · Effects of cancelling a repair

`state` · trigger `called-by:AssetRepair.cancel_sabb` · applies to Asset Repair · confidence high

Cancelling a repair cancels its submitted stock entry without permission checks. If the cost was capitalised it reloads the asset, takes the value back, reverses the ledger entries, removes the life extension and rebuilds the schedules. It then records an activity and, for each consumed item row with a serial and batch bundle, unlinks and cancels that bundle.

**Conditions**

- No asset status refresh is queued by the cancel step itself.

**Steps**

1. Cancel the stock entry.
2. Reverse value, ledger, life and schedule if capitalised.
3. Record the activity.
4. Unlink and cancel bundles.

**Evidence** [asset_repair.py L241–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L241-L246) `AssetRepair.cancel_sabb`; [asset_repair.py L248–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L248-L261) `AssetRepair.on_cancel`; [asset_repair.py L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L263-L268) `AssetRepair.cancel_stock_entry`; [asset_repair.py L530–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L530-L534) `AssetRepair.get_depreciation_note`; [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`

**Tests cited** `TestAssetRepair.test_stock_entry_is_cancelled_only_with_its_repair`

---

<a id="e-assets-226"></a>

### E-ASSETS-226 · Asset value change from a capitalised repair

`state` · trigger `called-by:AssetRepair.update_asset_value` · applies to Asset Repair · confidence high

The total repair cost, positive on submission and negative on cancellation, is added to the asset total cost and additional cost. For a depreciating asset it is added to the value after depreciation of every finance book; for others it is added to the asset own value after depreciation. The asset is saved ignoring submitted-document and permission checks, and a depreciating asset then takes its header value from the default finance book.

**Conditions**

- For a non-depreciating asset a cancellation is ignored when the repair never recorded that it had raised the value; a submission records that flag.

**Evidence** [asset_repair.py L293–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L293-L308) `AssetRepair.update_asset_value`; [asset_repair.py L310–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L310-L317) `AssetRepair.update_value_after_depreciation`

**Tests cited** `TestAssetRepair.test_capitalized_repair_raises_value_of_asset_without_depreciation`, `TestAssetRepair.test_cancelling_old_repair_does_not_lower_value_of_asset_without_depreciation`

---

<a id="e-assets-227"></a>

### E-ASSETS-227 · Issue consumed spare parts from stock

`posting` · trigger `on_submit` · applies to Asset Repair · confidence high

When an Asset Repair with rows in `stock_items` is submitted, the system creates one Stock Entry of type Material Issue for the repair's company, linked to the repair through `asset_repair`. Its posting date and time are taken from the repair's `completion_date`, with `set_posting_time` set. Each consumed row is first checked for its serial bundle and then becomes one item line with the row's warehouse as source warehouse, the item, `consumed_quantity`, the row's `valuation_rate` as `basic_rate` and the serial and batch bundle. The Stock Entry is inserted and submitted with permission checks switched off.

**Conditions**

- The repair has at least one row in `stock_items`; otherwise nothing is created.

**Steps**

1. Prepare the Material Issue header from the repair.
2. Collect the repair's `cost_center`, `project` and every configured accounting dimension, taking each dimension value from the repair header even when it is empty.
3. For each consumed row, validate the serial bundle and append an item line carrying those same accounting values.
4. Insert and submit the Stock Entry.

**Edge cases**

- The rate entered on the repair is only a starting value; the stock ledger's rate is read back afterwards (see [E-ASSETS-228](/kb/rules/e-assets-2/#e-assets-228)).
- A failure in the serial check or in Stock Entry validation stops the repair submission.

**Porting notes**

- The repair submission and the stock issue run in the same database transaction.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | repair consumption | warehouse | consumed units at stock valuation | Cancel submitted issue |

**Evidence** [asset_repair.py L322–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L322-L361) `AssetRepair.decrease_stock_quantity`

**Tests cited** `TestAssetRepair.test_decrease_stock_quantity`, `TestAssetRepair.test_stock_entry_is_posted_on_the_completion_date`

---

<a id="e-assets-228"></a>

### E-ASSETS-228 · Take consumed item cost from the submitted stock entry

`calculation` · trigger `on_submit` · applies to Asset Repair · confidence high

After issuing the parts, the repair replaces its entered rates with the stock ledger's values. It finds the submitted Stock Entry linked through `asset_repair`, reads that entry's item lines in row order (`idx`) and pairs them one to one with the repair's `stock_items`. Each repair row receives the line's `valuation_rate` as its rate and the line's `amount` as `total_value`, written directly to the database. The repair then stores `consumed_items_cost` as the sum of those values and `total_repair_cost` as `repair_cost` plus that sum. No rounding is applied to either total.

**Conditions**

- The repair has at least one row in `stock_items`; otherwise nothing changes.

**Refused when**

- The submission fails with a pairing error when the number of stock entry lines differs from the number of consumed rows.

**Edge cases**

- The updated totals are the ones later used to capitalize the repair and to decide whether ledger entries are made.

**Formula**

consumed_items_cost = sum of flt(total_value); total_repair_cost = flt(repair_cost) + consumed_items_cost

**Evidence** [asset_repair.py L363–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L363-L386) `AssetRepair.set_consumed_items_cost_from_stock_entry`; [asset_repair.py L319–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L319-L320) `AssetRepair.get_total_value_of_stock_consumed`

**Tests cited** `TestAssetRepair.test_capitalized_stock_items_are_valued_at_the_stock_ledger_rate`

---

<a id="e-assets-229"></a>

### E-ASSETS-229 · Serial bundle required and re-labelled for consumed items

`validation` · trigger `on_submit` · applies to Asset Repair · confidence high

Before each consumed row is added to the Material Issue, a serial-tracked item (`has_serial_no` on the cached Item) must have a `serial_and_batch_bundle`. When the row has a bundle, whether or not the item is serial tracked, the bundle is updated directly to transaction type Outward with voucher type Stock Entry.

**Conditions**

- Runs once per row of `stock_items` while the stock issue is being prepared.

**Refused when**

- Submission is refused when a row's item is serial tracked and the row has no serial and batch bundle; the message names the item.

**Edge cases**

- A batch-only item without a bundle is not refused by this check.

**Evidence** [asset_repair.py L388–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L388-L403) `AssetRepair.validate_serial_no`; [asset_repair.py L344–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L344-L345) `AssetRepair.decrease_stock_quantity`

**Tests cited** `TestAssetRepair.test_serialized_item_consumption`

---

<a id="e-assets-230"></a>

### E-ASSETS-230 · Ledger entries for capitalized service cost

`posting` · trigger `on_submit, on_cancel` · applies to Asset Repair · confidence high

A capitalized repair posts to the general ledger only when `total_repair_cost` is greater than zero. The fixed asset account is resolved for the repaired asset and its company (asset category account first, then company), then the invoice cost entries and the consumed part entries are built. When `repair_cost` is greater than zero, each row of `invoices` credits its `expense_account` with the row's `repair_cost`, and one debit of the header `repair_cost` goes to the fixed asset account with the asset recorded as the against voucher. All these entries are dated on `completion_date` and carry the repair's `cost_center`.

**Conditions**

- The caller posts only when `capitalize_repair_cost` is set (see [E-ASSETS-224](/kb/rules/e-assets-2/#e-assets-224) and [E-ASSETS-225](/kb/rules/e-assets-2/#e-assets-225)).
- `total_repair_cost` is greater than zero.
- The invoice entries also require `repair_cost` greater than zero.

**Steps**

1. Resolve `fixed_asset_account`.
2. Add one credit per invoice row against the fixed asset account.
3. Add the single debit to the fixed asset account, naming the distinct expense accounts as the against accounts.
4. Add the consumed part entries ([E-ASSETS-231](/kb/rules/e-assets-2/#e-assets-231)) and post everything.

**Refused when**

- Posting is refused when no fixed asset account can be found in the asset category or the company.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed asset | invoice expenses | same repair allocations in base and account currency | Dispatch cancellation |

**Evidence** [asset_repair.py L405–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L405-L411) `AssetRepair.make_gl_entries`; [asset_repair.py L413–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L413-L420) `AssetRepair.get_gl_entries`; [asset_repair.py L422–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L422-L464) `AssetRepair.get_gl_entries_for_repair_cost`; [asset_repair.py L229–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L229-L236) `AssetRepair.on_submit`; [asset.py L1486–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1486-L1509) `get_asset_account`

**Tests cited** `TestAssetRepair.test_gl_entries_with_capitalized_asset_repair`

---

<a id="e-assets-231"></a>

### E-ASSETS-231 · Ledger entries for capitalized spare parts

`posting` · trigger `on_submit, on_cancel` · applies to Asset Repair · confidence high

When a capitalized repair has consumed parts, its ledger entries also move their value to the fixed asset account. The system takes the Stock Entry linked to the repair (without filtering on document status) and, for every line whose `amount` is greater than zero, credits the line's `expense_account` and debits the fixed asset account with that amount. The debit records the Stock Entry as its against voucher. When perpetual inventory is off for the company, `default_expense_account` of the company is required and replaces a missing line account.

**Conditions**

- The repair has rows in `stock_items`.
- The posting as a whole requires `total_repair_cost` greater than zero.

**Settings**

- Company perpetual inventory: when disabled, Company `default_expense_account` must be set.
- Company `default_expense_account` is the fallback expense account only when perpetual inventory is disabled.

**Refused when**

- With perpetual inventory disabled, posting is refused when the company has no default expense account.

**Edge cases**

- Lines with a zero or negative amount post nothing.
- A Material Issue line takes its expense account from the item default, then the item group default, then the company's `stock_adjustment_account`.

**Porting notes**

- With perpetual inventory on, the stock entry itself has already debited the line's expense account, so the repair's credit clears it. With it off, the repair still credits the expense account although the stock issue may not have posted to it.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed asset | detail expense or default | positive issue detail amount in both currencies | Reverse repair |

**Evidence** [asset_repair.py L466–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L466-L520) `AssetRepair.get_gl_entries_for_consumed_items`; [stock_entry.py L4178–4188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4178-L4188) `StockEntry.get_item_details`; [asset_repair.py L409–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L409-L411) `AssetRepair.make_gl_entries`

**Tests cited** `TestAssetRepair.test_gl_entries_with_perpetual_inventory`, `TestAssetRepair.test_gl_entries_with_periodical_inventory`

---

<a id="e-assets-232"></a>

### E-ASSETS-232 · Extend or restore asset life on every finance book

`state` · trigger `on_submit, on_cancel` · applies to Asset Repair, Asset · confidence high

When a capitalized repair is submitted and the asset calculates depreciation, the whole-number `increase_in_asset_life` (labelled in months on the form) is added to `increase_in_asset_life` of every finance book row of the asset. On cancellation the same number is subtracted. Each row is written directly to the database.

**Conditions**

- The asset has `calculate_depreciation` set.
- The repair's `increase_in_asset_life`, converted to a whole number, is greater than zero.

**Edge cases**

- A zero or negative value changes nothing.
- Assets without depreciation are not affected.

**Formula**

book increase_in_asset_life = current value + repair value when docstatus is 1, otherwise current value - repair value

**Evidence** [asset_repair.py L522–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L522-L528) `AssetRepair.set_increase_in_asset_life`

**Tests cited** `TestAssetRepair.test_increase_in_asset_life`

---

<a id="e-assets-233"></a>

### E-ASSETS-233 · Access check for the repair form pickers

`permission` · trigger `called-by:get_purchase_invoice, get_expense_accounts` · applies to Asset Repair · confidence high

The two search functions used on the Asset Repair form require permission on Asset Repair, not on Purchase Invoice. When a company is supplied as a non-empty string and the user's Company user permissions restrict Asset Repair to certain companies, that company must be one of them.

**Steps**

1. Refuse users without Asset Repair permission.
2. Stop when the company is missing or not a string.
3. Compare the company with the user's allowed companies, if any.

**Refused when**

- The request is refused when the user has no permission on Asset Repair.
- The request is refused when the company is outside the user's non-empty list of allowed companies.

**Edge cases**

- A user with no Company user permission applicable to Asset Repair may use any company.

**Evidence** [asset_repair.py L555–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L555-L566) `check_asset_repair_access`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [asset_repair.py L582–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L582-L582) `get_purchase_invoice`; [asset_repair.py L627–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L627-L627) `get_expense_accounts`

**Tests cited** `TestAssetRepair.test_repair_roles_use_invoices_and_capitalize_spares`

---

<a id="e-assets-234"></a>

### E-ASSETS-234 · Invoice search

`integration` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_purchase_invoice` · applies to Asset Repair · confidence high

After repair access select distinct submitted invoice names in requested company joined to details and left joined to item. Require nonfixed detail, nonempty nonnull expense and null code or nonstock item. Apply optional invoice name substring without pagination.

**Conditions**

- After repair access select distinct submitted invoice names in requested company joined to details and left joined to item.
- Require nonfixed detail, nonempty nonnull expense and null code or nonstock item.
- Apply optional invoice name substring without pagination.

**Steps**

1. After repair access select distinct submitted invoice names in requested company joined to details and left joined to item.
2. Require nonfixed detail, nonempty nonnull expense and null code or nonstock item.
3. Apply optional invoice name substring without pagination.

**Evidence** [asset_repair.py L576–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L576-L609) `get_purchase_invoice`

**Tests cited** `TestAssetRepair.test_repair_roles_use_invoices_and_capitalize_spares`

---

<a id="e-assets-235"></a>

### E-ASSETS-235 · Expense account choices for a repair invoice row

`integration` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_expense_accounts` · applies to Asset Repair, Purchase Invoice · confidence high

The expense account picker returns the distinct expense accounts of one Purchase Invoice's lines that are neither stock items nor fixed asset lines. Lines without an item code qualify, lines without an expense account add nothing, and each account is returned once in no defined order. The typed search text and the paging values are ignored. The result is empty when the invoice name is missing or not a string, or when no company is found for it; otherwise the caller must pass the repair access check for the invoice's company ([E-ASSETS-233](/kb/rules/e-assets-2/#e-assets-233)).

**Conditions**

- `purchase_invoice` is supplied in the filters as a non-empty string.

**Edge cases**

- The invoice's submission status is not checked here.
- The same account list is used on the server to validate each repair invoice row.

**Evidence** [asset_repair.py L613–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L613-L631) `get_expense_accounts`; [asset_repair.py L634–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L634-L672) `_get_expense_accounts_for_purchase_invoice`; [asset_repair.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L161-L162) `AssetRepair.validate_expense_account`

**Tests cited** `TestAssetRepair.test_repair_roles_use_invoices_and_capitalize_spares`

---

<a id="e-assets-236"></a>

### E-ASSETS-236 · Unallocated repair amount of an invoice account

`calculation` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_unallocated_repair_cost` · applies to Asset Repair, Purchase Invoice · confidence high

The amount still available for repairs from one Purchase Invoice and expense account is the net ledger amount of that account on the invoice minus the repair cost already allocated by submitted repairs. It is rounded to the precision of `repair_cost` on Asset Repair Purchase Invoice. It is not limited to zero, so it can be negative. The callable method returns zero when the invoice or the account is missing, and otherwise requires read permission on that Purchase Invoice.

**Refused when**

- The callable method is refused when the user cannot read the Purchase Invoice.

**Edge cases**

- An optional repair name can be excluded from the allocated amount; the server validation passes the repair's own name.

**Formula**

available = flt(net expense - allocated, precision of repair_cost)

**Evidence** [asset_repair.py L675–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L675-L687) `get_unallocated_repair_cost`; [asset_repair.py L690–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L690-L697) `_get_unallocated_repair_cost`; [asset_repair.py L176–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L176-L178) `AssetRepair.validate_purchase_invoice_repair_cost`

**Tests cited** `TestAssetRepair.test_repair_cost_uses_exact_remaining_available_amount`

---

<a id="e-assets-237"></a>

### E-ASSETS-237 · Where allocated and billed repair amounts come from

`calculation` · trigger `called-by:_get_unallocated_repair_cost` · applies to Asset Repair, Purchase Invoice · confidence high

The allocated amount is the sum of `repair_cost` over submitted Asset Repair Purchase Invoice rows with the same Purchase Invoice and expense account, optionally leaving out one repair. The billed amount is the sum of debits minus the sum of credits of GL Entry rows that are not cancelled, have voucher type Purchase Invoice, that invoice as voucher number and that account. Each result is zero when there are no matching rows.

**Porting notes**

- No row is locked, so two repairs submitted at the same time could both pass the availability check.

**Formula**

allocated = sum(repair_cost); billed = sum(debit) - sum(credit)

**Evidence** [asset_repair.py L700–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L700-L721) `get_allocated_repair_cost`; [asset_repair.py L724–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L724-L739) `get_total_expense_amount`

**Tests cited** `TestAssetRepair.test_repair_cost_uses_exact_remaining_available_amount`

---

<a id="e-assets-238"></a>

### E-ASSETS-238 · Load the depreciation rows into a new shift allocation

`defaulting` · trigger `validate, after_insert` · applies to Asset Shift Allocation · confidence high

On validation the allocation looks up the asset's Active depreciation schedule for its `finance_book`. Immediately after the first insert, the schedule's rows (date, amount, accumulated amount, journal entry and shift) are appended to the allocation and it is saved again with validation skipped. This is allowed only when the schedule is `shift_based`.

**Refused when**

- The insert is refused when no Active schedule exists for the asset and finance book.
- The insert is refused when the schedule is not shift based.

**Edge cases**

- The append does not first clear the table, so a document inserted with rows already filled would end up with those rows followed by a second copy.
- With no `finance_book` chosen, only a schedule without a finance book is found.

**Evidence** [asset_shift_allocation.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L44-L49) `AssetShiftAllocation.validate`; [asset_shift_allocation.py L51–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L51-L52) `AssetShiftAllocation.after_insert`; [asset_shift_allocation.py L196–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L196-L207) `AssetShiftAllocation.modify_depr_schedule`; [asset_shift_allocation.py L209–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L209-L227) `AssetShiftAllocation.fetch_and_set_depr_schedule`; [asset_depreciation_schedule.py L394–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L394-L397) `get_asset_depr_schedule_name`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-239"></a>

### E-ASSETS-239 · Re-check and recompute the schedule when an allocation is saved

`validation` · trigger `validate` · applies to Asset Shift Allocation · confidence high

When an allocation that has schedule rows is validated, each row's `journal_entry` is first replaced by the one on the Active schedule row with the same date, and cleared when that date has none, so entries posted since the last save are respected. A row that has a journal entry may not have a shift different from the Active schedule row in the same position. Shifts are then balanced ([E-ASSETS-240](/kb/rules/e-assets-2/#e-assets-240) to [E-ASSETS-242](/kb/rules/e-assets-3/#e-assets-242)), a temporary schedule is calculated from the edited rows for the finance book row of the asset, and the allocation's rows are replaced by the calculated dates, amounts, accumulated amounts, journal entries and shifts.

**Conditions**

- The `depreciation_schedule` table is not empty.

**Steps**

1. Refresh journal entry links by date.
2. Refuse shift changes on booked rows.
3. Balance the shift factors.
4. Pick the asset finance book row whose `finance_book` equals the allocation's; if none matches, the last row is used.
5. Recalculate the schedule and replace the rows.

**Refused when**

- Saving or submitting is refused when the shift of an already depreciated row was changed; the row number in the message is counted from zero.

**Edge cases**

- Because submission validates first, amounts are recalculated again at submit time.

**Evidence** [asset_shift_allocation.py L46–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L46-L49) `AssetShiftAllocation.validate`; [asset_shift_allocation.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L65-L72) `AssetShiftAllocation.set_booked_journal_entries`; [asset_shift_allocation.py L74–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L74-L81) `AssetShiftAllocation.validate_invalid_shift_change`; [asset_shift_allocation.py L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L187-L194) `AssetShiftAllocation.get_finance_book_row`; [asset_shift_allocation.py L196–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L196-L207) `AssetShiftAllocation.modify_depr_schedule`; [asset_shift_allocation.py L83–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L83-L95) `AssetShiftAllocation.update_depr_schedule`

**Tests cited** `TestAssetShiftAllocation.test_submit_uses_entries_posted_after_save`, `TestAssetShiftAllocation.test_pro_rata_schedule_unchanged_on_resave`

---

<a id="e-assets-240"></a>

### E-ASSETS-240 · Compare total shift factors before and after editing

`calculation` · trigger `called-by:AssetShiftAllocation.update_depr_schedule` · applies to Asset Shift Allocation · confidence high

The allocation keeps the total of shift factors equal to that of the Active schedule. It maps each Asset Shift Factor's `shift_name` to its `shift_factor`, and the reverse map from factor to name, where the last of two equal factors wins. The difference is the sum over the allocation rows minus the sum over the Active rows; an empty or unknown shift counts as zero. A positive difference removes or lowers later shifts, a negative one appends rows, and zero changes nothing.

**Edge cases**

- The sums are compared as floating point numbers without rounding, so fractional factors could leave a tiny non-zero difference.

**Formula**

difference = sum(factor of allocation rows) - sum(factor of active rows)

**Evidence** [asset_shift_allocation.py L97–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L97-L111) `AssetShiftAllocation.adjust_depr_shifts`; [asset_shift_allocation.py L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L113-L121) `AssetShiftAllocation.calculate_shift_factor_diff`; [asset_depreciation_schedule.py L351–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L351-L352) `get_asset_shift_factors_map`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---
