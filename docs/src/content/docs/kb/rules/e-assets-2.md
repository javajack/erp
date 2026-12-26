---
title: "E-ASSETS: rules 121 to 240"
description: "Rule catalogue for Fixed assets, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Fixed assets](/kb/assets-projects/e-assets/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

### E-ASSETS-124 · Warehouse refresh

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.AssetCapitalization.set_warehouse_details` · applies to Asset Capitalization · confidence high

Require capitalization write. For stock rows with item and warehouse merge warehouse results using negative numeric quantity, posting timestamp, serial, batch, bundle, voucher identity, company and integer zero valuation allowance. Then redistribute grouped rates.

**Conditions**

- Require capitalization write.
- For stock rows with item and warehouse merge warehouse results using negative numeric quantity, posting timestamp, serial, batch, bundle, voucher identity, company and integer zero valuation allowance.
- Write denial blocks refresh.

**Steps**

1. Require capitalization write.
2. For stock rows with item and warehouse merge warehouse results using negative numeric quantity, posting timestamp, serial, batch, bundle, voucher identity, company and integer zero valuation allowance.
3. Then redistribute grouped rates.

**Refused when**

- Write denial blocks refresh.

**Edge cases**

- For stock rows with item and warehouse merge warehouse results using negative numeric quantity, posting timestamp, serial, batch, bundle, voucher identity, company and integer zero valuation allowance.

**Evidence** [asset_capitalization.py L378–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L378-L388) `AssetCapitalization.set_warehouse_details`; [asset_capitalization.py L404–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L404-L420) `AssetCapitalization.get_args_for_incoming_rate`

---

<a id="e-assets-125"></a>

### E-ASSETS-125 · Refresh sources

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.AssetCapitalization.set_asset_values` · applies to Asset Capitalization · confidence high

Require write then for each named source asset replace current numeric value and posting-date disposal preview using row book or parent book.

**Conditions**

- Require write then for each named source asset replace current numeric value and posting-date disposal preview using row book or parent book.
- Without capitalization write refuse refresh.

**Refused when**

- Without capitalization write refuse refresh.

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

**Evidence** [asset_capitalization.py L500–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L500-L512) `AssetCapitalization.get_target_account`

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

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | accumulated depreciation and loss | fixed gross and gain | disposal amounts in base and account currencies | Reverse capitalization |

**Evidence** [asset_capitalization.py L544–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L544-L563) `AssetCapitalization.get_gl_entries_for_consumed_asset_items`; [depreciation.py L699–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L699-L737) `get_gl_entries_on_asset_disposal`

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

**Evidence** [asset_capitalization.py L605–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L605-L616) `AssetCapitalization.update_target_asset`; [asset_capitalization.py L618–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L618-L626) `AssetCapitalization.add_to_target_asset_cost`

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

On cancellation recompute status and log restoration before clearing disposal. If depreciation is calculated reverse disposal depreciation and reset schedules with restoration notes. Clear disposal date last.

**Conditions**

- On cancellation recompute status and log restoration before clearing disposal.
- If depreciation is calculated reverse disposal depreciation and reset schedules with restoration notes.

**Steps**

1. On cancellation recompute status and log restoration before clearing disposal.
2. If depreciation is calculated reverse disposal depreciation and reset schedules with restoration notes.
3. Clear disposal date last.

**Evidence** [asset_capitalization.py L672–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L672-L685) `AssetCapitalization.restore_consumed_asset_items`; [asset_capitalization.py L687–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L687-L703) `AssetCapitalization.set_consumed_asset_status`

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

After form permission return cached item name when supplied and determine center from item and company context. General center lookup prefers project then, with all three defaults present, selling for customer else buying in item, group, brand order. With incomplete defaults and item and company, fetch each in order and immediately return first available center preferring customer selling or supplier buying then selling before buying. Otherwise try context center, reject foreign center by returning nothing, then default to company center.

**Conditions**

- After form permission return cached item name when supplied and determine center from item and company context.
- General center lookup prefers project then, with all three defaults present, selling for customer else buying in item, group, brand order.
- With incomplete defaults and item and company, fetch each in order and immediately return first available center preferring customer selling or supplier buying then selling before buying.
- Otherwise try context center, reject foreign center by returning nothing, then default to company center.

**Steps**

1. After form permission return cached item name when supplied and determine center from item and company context.
2. General center lookup prefers project then, with all three defaults present, selling for customer else buying in item, group, brand order.
3. With incomplete defaults and item and company, fetch each in order and immediately return first available center preferring customer selling or supplier buying then selling before buying.
4. Otherwise try context center, reject foreign center by returning nothing, then default to company center.

**Edge cases**

- Otherwise try context center, reject foreign center by returning nothing, then default to company center.

**Evidence** [asset_capitalization.py L715–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L715-L739) `get_target_item_details`; [get_item_details.py L1239–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1239-L1285) `<module>`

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

Check capitalization access. With asset require select if select-only else read and separately select, read asset and item labels, item and company and recheck form access. Return numeric current and disposal-date values for context book or zeros without asset. With item resolve fixed account and default center for supplied company, otherwise return null account.

**Conditions**

- With asset require select if select-only else read and separately select, read asset and item labels, item and company and recheck form access.
- Return numeric current and disposal-date values for context book or zeros without asset.
- With item resolve fixed account and default center for supplied company, otherwise return null account.
- Insufficient asset read or select denies details.

**Steps**

1. Check capitalization access.
2. With asset require select if select-only else read and separately select, read asset and item labels, item and company and recheck form access.
3. Return numeric current and disposal-date values for context book or zeros without asset.
4. With item resolve fixed account and default center for supplied company, otherwise return null account.

**Refused when**

- Insufficient asset read or select denies details.

**Edge cases**

- With item resolve fixed account and default center for supplied company, otherwise return null account.

**Evidence** [asset_capitalization.py L860–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L860-L910) `get_consumed_asset_details`

---

<a id="e-assets-145"></a>

### E-ASSETS-145 · Service defaults

`defaulting` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_service_item_details` · applies to Asset Capitalization · confidence high

After form access return cached name, numeric quantity default one, purchase unit or stock unit and default center. In capitalization context select expense by item then group then brand then context.

**Conditions**

- After form access return cached name, numeric quantity default one, purchase unit or stock unit and default center.

**Steps**

1. After form access return cached name, numeric quantity default one, purchase unit or stock unit and default center.
2. In capitalization context select expense by item then group then brand then context.

**Evidence** [asset_capitalization.py L914–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L914-L935) `get_service_item_details`; [get_item_details.py L1199–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1199-L1204) `<module>`

---

<a id="e-assets-146"></a>

### E-ASSETS-146 · Tagged receipt items

`integration` · trigger `api:erpnext.assets.doctype.asset_capitalization.asset_capitalization.get_items_tagged_to_wip_composite_asset` · applies to Asset Capitalization · confidence high

Decode string parameters, require target select and form permission. Fetch submitted receipt rows tagged to target with item details, tracking, quantities, unit, warehouse, center, rate, amount, fixed flag and parent and detail identifiers. Check every distinct receipt before partitioning accepted results into stock then asset lists.

**Conditions**

- Decode string parameters, require target select and form permission.
- Fetch submitted receipt rows tagged to target with item details, tracking, quantities, unit, warehouse, center, rate, amount, fixed flag and parent and detail identifiers.
- Check every distinct receipt before partitioning accepted results into stock then asset lists.
- Denied target select blocks import.
- Any inaccessible receipt denies import.

**Steps**

1. Decode string parameters, require target select and form permission.
2. Fetch submitted receipt rows tagged to target with item details, tracking, quantities, unit, warehouse, center, rate, amount, fixed flag and parent and detail identifiers.
3. Check every distinct receipt before partitioning accepted results into stock then asset lists.

**Refused when**

- Denied target select blocks import.
- Any inaccessible receipt denies import.

**Evidence** [asset_capitalization.py L938–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L938-L986) `get_items_tagged_to_wip_composite_asset`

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

**Evidence** [asset_capitalization.py L989–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L989-L1005) `process_stock_item`; [asset_capitalization.py L1008–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L1008-L1026) `process_fixed_asset`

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

The draft helper allocates a new schedule, passes asset and row positionally to creation then inserts and returns its name. The controller expects book then disposal and loads by schedule asset.

**Steps**

1. The draft helper allocates a new schedule, passes asset and row positionally to creation then inserts and returns its name.
2. The controller expects book then disposal and loads by schedule asset.

**Open questions**

- Is this mismatched helper invoked anywhere.

**Evidence** [asset_depreciation_schedule.py L213–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L213-L220) `make_draft_asset_depr_schedule`; [deppreciation_schedule_controller.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L29-L37) `DepreciationScheduleController.create_depreciation_schedule`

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

**Evidence** [asset_depreciation_schedule.py L243–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L243-L271) `reschedule_depreciation`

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

**Evidence** [asset_depreciation_schedule.py L313–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L313-L321) `get_temp_depr_schedule_doc`; [asset_depreciation_schedule.py L324–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L324-L332) `get_current_asset_depr`; [asset_depreciation_schedule.py L335–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L335-L348) `modify_depreciation_dchedule`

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

### E-ASSETS-172 · Recover later bookings

`state` · trigger `called-by:DepreciationScheduleController.add_booked_row` · applies to Asset Depreciation Schedule · confidence high

Remove and append first reserved term with equal parsed date in place of calculation. If any reserved rows remain after generation clear reservation and rebuild combined list sorted ascending by parsed date.

**Conditions**

- Remove and append first reserved term with equal parsed date in place of calculation.
- If any reserved rows remain after generation clear reservation and rebuild combined list sorted ascending by parsed date.

**Steps**

1. Remove and append first reserved term with equal parsed date in place of calculation.
2. If any reserved rows remain after generation clear reservation and rebuild combined list sorted ascending by parsed date.

**Evidence** [deppreciation_schedule_controller.py L99–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L99-L114) `DepreciationScheduleController.add_booked_row`; [deppreciation_schedule_controller.py L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L116-L124) `DepreciationScheduleController.add_remaining_booked_rows`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_keeps_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-173"></a>

### E-ASSETS-173 · Schedule length

`calculation` · trigger `called-by:DepreciationScheduleController.get_final_number_of_depreciations` · applies to Asset Depreciation Schedule · confidence high

Use integer total less opening count plus one for partial first interval. Final boundary is availability plus total times integer frequency plus integer extra months. Compare with start plus (total less opening) periods. If later extend count by floor of inclusive calendar month difference divided by frequency plus one. Recheck proration for declining methods with frequency other than twelve.

**Conditions**

- Compare with start plus (total less opening) periods.
- If later extend count by floor of inclusive calendar month difference divided by frequency plus one.
- Recheck proration for declining methods with frequency other than twelve.

**Steps**

1. Use integer total less opening count plus one for partial first interval.
2. Final boundary is availability plus total times integer frequency plus integer extra months.
3. Compare with start plus (total less opening) periods.
4. If later extend count by floor of inclusive calendar month difference divided by frequency plus one.
5. Recheck proration for declining methods with frequency other than twelve.

**Formula**

Inclusive months = year difference × 12 + month difference + one

**Evidence** [deppreciation_schedule_controller.py L140–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L140-L149) `DepreciationScheduleController.get_final_number_of_depreciations`; [deppreciation_schedule_controller.py L151–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L151-L169) `DepreciationScheduleController.set_final_number_of_depreciations_considering_increase_in_asset_life`; [deppreciation_schedule_controller.py L171–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L171-L176) `DepreciationScheduleController.is_wdv_or_dd_non_yearly_pro_rata`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestAssetRepair.test_increase_in_asset_life`

---

<a id="e-assets-174"></a>

### E-ASSETS-174 · Partial first period

`calculation` · trigger `called-by:DepreciationScheduleController._check_is_pro_rata` · applies to Asset Depreciation Schedule · confidence high

For linear and manual shift start back opening count periods, forcing month end for nonzero opening count. Count days inclusive from availability. For other methods use start and count from day after preceding regular date if opening count positive else availability. Full days are endpoint minus one-frequency-earlier date preserving month end. Set both partial indicators only when inclusive days are fewer than full.

**Conditions**

- For other methods use start and count from day after preceding regular date if opening count positive else availability.
- Set both partial indicators only when inclusive days are fewer than full.
- Nonpositive days require moving start far enough past opening periods.

**Steps**

1. For linear and manual shift start back opening count periods, forcing month end for nonzero opening count.
2. Count days inclusive from availability.
3. For other methods use start and count from day after preceding regular date if opening count positive else availability.
4. Full days are endpoint minus one-frequency-earlier date preserving month end.
5. Set both partial indicators only when inclusive days are fewer than full.

**Refused when**

- Nonpositive days require moving start far enough past opening periods.

**Formula**

First share = inclusive days / full days

**Evidence** [deppreciation_schedule_controller.py L178–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L178-L215) `DepreciationScheduleController._check_is_pro_rata`; [deppreciation_schedule_controller.py L217–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L217-L228) `DepreciationScheduleController._get_modified_available_for_use_date_for_existing_assets`; [deppreciation_schedule_controller.py L230–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L230-L234) `DepreciationScheduleController.get_total_days`

**Tests cited** `TestDepreciationBasics.test_check_is_pro_rata`, `TestAssetDepreciationSchedule.test_complete_opening_periods`

---

<a id="e-assets-175"></a>

### E-ASSETS-175 · Interval allocation

`calculation` · trigger `called-by:DepreciationScheduleController._get_pro_rata_amt` · applies to Asset Depreciation Schedule · confidence high

Return scaled charge, inclusive elapsed days and inclusive calendar months. Use full period length ending at original scheduled date if supplied, otherwise interval end.

**Conditions**

- Use full period length ending at original scheduled date if supplied, otherwise interval end.

**Steps**

1. Return scaled charge, inclusive elapsed days and inclusive calendar months.
2. Use full period length ending at original scheduled date if supplied, otherwise interval end.

**Edge cases**

- Use full period length ending at original scheduled date if supplied, otherwise interval end.

**Formula**

Amount = charge × (end − start + one day) / full days

**Evidence** [deppreciation_schedule_controller.py L236–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L236-L240) `DepreciationScheduleController._get_pro_rata_amt`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

---

<a id="e-assets-176"></a>

### E-ASSETS-176 · Remaining life

`calculation` · trigger `called-by:DepreciationScheduleController.get_number_of_pending_months` · applies to Asset Depreciation Schedule · confidence high

Compute integer months of life including extension less booked prefix and later posted months. For each linked row after gap use full frequency when calendar month offset from start divides evenly by frequency and this and preceding dates match consecutive regular dates. Otherwise measure fractional months from day after preceding original row through current row.

**Conditions**

- For each linked row after gap use full frequency when calendar month offset from start divides evenly by frequency and this and preceding dates match consecutive regular dates.
- Otherwise measure fractional months from day after preceding original row through current row.

**Steps**

1. Compute integer months of life including extension less booked prefix and later posted months.
2. For each linked row after gap use full frequency when calendar month offset from start divides evenly by frequency and this and preceding dates match consecutive regular dates.
3. Otherwise measure fractional months from day after preceding original row through current row.

**Edge cases**

- Otherwise measure fractional months from day after preceding original row through current row.

**Formula**

Pending months = total count × frequency + extension − prefix − later coverage

**Evidence** [deppreciation_schedule_controller.py L242–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L242-L251) `DepreciationScheduleController.get_number_of_pending_months`; [deppreciation_schedule_controller.py L253–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L253-L263) `DepreciationScheduleController.get_months_booked_after_gap`; [deppreciation_schedule_controller.py L265–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L265-L270) `DepreciationScheduleController.get_months_covered`; [deppreciation_schedule_controller.py L272–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L272-L283) `DepreciationScheduleController.is_full_period`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_counts_booked_months_by_period`, `TestAssetDepreciationSchedule.test_reschedule_counts_partial_rows_booked_after_a_cancelled_entry`, `TestAssetDepreciationSchedule.test_reschedule_counts_short_month_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-177"></a>

### E-ASSETS-177 · Prefix coverage

`calculation` · trigger `called-by:DepreciationScheduleController.get_last_booked_depreciation_date` · applies to Asset Depreciation Schedule · confidence high

Use last retained date or regular index minus one for positive opening count, else zero coverage. Starting day is day after regular index negative opening count minus one. If exactly availability with nonzero opening count, linear or manual, neither daily nor shift, use calendar month distance from regular index negative opening count plus frequency. Otherwise use fractional months from later of starting day and availability.

**Conditions**

- Starting day is day after regular index negative opening count minus one.
- If exactly availability with nonzero opening count, linear or manual, neither daily nor shift, use calendar month distance from regular index negative opening count plus frequency.
- Otherwise use fractional months from later of starting day and availability.

**Steps**

1. Use last retained date or regular index minus one for positive opening count, else zero coverage.
2. Starting day is day after regular index negative opening count minus one.
3. If exactly availability with nonzero opening count, linear or manual, neither daily nor shift, use calendar month distance from regular index negative opening count plus frequency.
4. Otherwise use fractional months from later of starting day and availability.

**Edge cases**

- Use last retained date or regular index minus one for positive opening count, else zero coverage.
- Starting day is day after regular index negative opening count minus one.
- If exactly availability with nonzero opening count, linear or manual, neither daily nor shift, use calendar month distance from regular index negative opening count plus frequency.
- Otherwise use fractional months from later of starting day and availability.

**Formula**

Complete months = inclusive month difference − one + frequency

**Evidence** [deppreciation_schedule_controller.py L285–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L285-L291) `DepreciationScheduleController.get_last_booked_depreciation_date`; [deppreciation_schedule_controller.py L293–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L293-L311) `DepreciationScheduleController.get_booked_depr_for_months_count`; [deppreciation_schedule_controller.py L313–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L313-L325) `DepreciationScheduleController.has_complete_opening_periods`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestAssetDepreciationSchedule.test_complete_opening_periods`

---

<a id="e-assets-178"></a>

### E-ASSETS-178 · Pending denominator

`calculation` · trigger `called-by:DepreciationScheduleController.get_total_pending_days_or_years` · applies to Asset Depreciation Schedule · confidence high

When total-day setting is enabled use final boundary minus last booked date minus one day or final boundary minus availability without prior date. Otherwise derive years.

**Conditions**

- When total-day setting is enabled use final boundary minus last booked date minus one day or final boundary minus availability without prior date.
- Otherwise derive years.

**Steps**

1. When total-day setting is enabled use final boundary minus last booked date minus one day or final boundary minus availability without prior date.
2. Otherwise derive years.

**Settings**

- Accounts Settings `calculate_depr_using_total_days` defaults off.

**Edge cases**

- Otherwise derive years.

**Formula**

Pending years = pending months / 12

**Evidence** [deppreciation_schedule_controller.py L327–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L327-L337) `DepreciationScheduleController.get_total_pending_days_or_years`; [accounts_settings.json L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L495-L501) `<module>`

**Tests cited** `TestAssetDepreciationSchedule.test_daily_prorata_based_depr_after_enabling_configuration`

---

<a id="e-assets-179"></a>

### E-ASSETS-179 · Fiscal rollover

`calculation` · trigger `called-by:DepreciationScheduleController.has_fiscal_year_changed` · applies to Asset Depreciation Schedule · confidence high

Regular date is start plus zero-based index times integer frequency months preserving start month end. For rollover compare month end regardless of start day. Initialize fiscal end from start year then advance by one year whenever comparison exceeds end, resetting yearly opening to pending on initialization and changes. Only above index one reset prior charge to previous stored row or zero if absent.

**Conditions**

- Only above index one reset prior charge to previous stored row or zero if absent.

**Steps**

1. Regular date is start plus zero-based index times integer frequency months preserving start month end.
2. For rollover compare month end regardless of start day.
3. Initialize fiscal end from start year then advance by one year whenever comparison exceeds end, resetting yearly opening to pending on initialization and changes.
4. Only above index one reset prior charge to previous stored row or zero if absent.

**Edge cases**

- Regular date is start plus zero-based index times integer frequency months preserving start month end.
- Only above index one reset prior charge to previous stored row or zero if absent.

**Formula**

Offset months = index × integer frequency

**Evidence** [deppreciation_schedule_controller.py L339–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L339-L353) `DepreciationScheduleController.has_fiscal_year_changed`; [deppreciation_schedule_controller.py L355–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L355-L361) `DepreciationScheduleController.get_prev_depreciation_amount`; [deppreciation_schedule_controller.py L363–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L363-L370) `DepreciationScheduleController.get_next_schedule_date`; [deppreciation_schedule_controller.py L57–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L57-L61) `DepreciationScheduleController.create`

**Tests cited** `TestAssetDepreciationSchedule.test_wdv_schedule_uses_asset_company_fiscal_year`, `TestDepreciationBasics.test_depreciation_on_final_day_of_the_month`

---

<a id="e-assets-180"></a>

### E-ASSETS-180 · Disposal stub

`calculation` · trigger `called-by:DepreciationScheduleController.set_depreciation_amount_for_disposal` · applies to Asset Depreciation Schedule · confidence high

Start after last retained or generated row else use modified availability. Remaining is pending less residual. On final partial interval apply last-date adjustment and prorate remaining by inclusive days to disposal capped at inclusive adjusted interval length. Otherwise prorate ordinary charge through disposal using original schedule period length. Cap at remaining and round at net precision. Append only positive result dated disposal.

**Conditions**

- Start after last retained or generated row else use modified availability.
- Otherwise prorate ordinary charge through disposal using original schedule period length.
- Append only positive result dated disposal.

**Steps**

1. Start after last retained or generated row else use modified availability.
2. Remaining is pending less residual.
3. On final partial interval apply last-date adjustment and prorate remaining by inclusive days to disposal capped at inclusive adjusted interval length.
4. Otherwise prorate ordinary charge through disposal using original schedule period length.
5. Cap at remaining and round at net precision.
6. Append only positive result dated disposal.

**Edge cases**

- Otherwise prorate ordinary charge through disposal using original schedule period length.

**Formula**

Final partial amount = remaining × min(used days, interval days) / interval days

**Evidence** [deppreciation_schedule_controller.py L372–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L372-L399) `DepreciationScheduleController.set_depreciation_amount_for_disposal`

**Tests cited** `TestAssetDepreciationSchedule.test_asset_sale_in_final_partial_period`

---

<a id="e-assets-181"></a>

### E-ASSETS-181 · First charge

`calculation` · trigger `called-by:DepreciationScheduleController.set_depreciation_amount_for_first_row` · applies to Asset Depreciation Schedule · confidence high

Only on partial first period prorate through posting start from availability if no opening balance and tax override flag off. With opening balance use modified availability even under override. Test result at net precision.

**Conditions**

- Only on partial first period prorate through posting start from availability if no opening balance and tax override flag off.
- With opening balance use modified availability even under override.
- Nonpositive rounded prorated charge reports cost too small for cycle count.

**Steps**

1. Only on partial first period prorate through posting start from availability if no opening balance and tax override flag off.
2. With opening balance use modified availability even under override.
3. Test result at net precision.

**Refused when**

- Nonpositive rounded prorated charge reports cost too small for cycle count.

**Edge cases**

- Only on partial first period prorate through posting start from availability if no opening balance and tax override flag off.

**Formula**

Adjusted charge = ordinary charge × inclusive days / full days

**Evidence** [deppreciation_schedule_controller.py L401–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L401-L423) `DepreciationScheduleController.set_depreciation_amount_for_first_row`; [deppreciation_schedule_controller.py L463–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L463-L474) `DepreciationScheduleController.validate_depreciation_amount_for_low_value_assets`

**Tests cited** `TestDepreciationMethods.test_schedule_for_prorated_straight_line_method`

---

<a id="e-assets-182"></a>

### E-ASSETS-182 · Last partial date

`calculation` · trigger `called-by:DepreciationScheduleController.set_depreciation_amount_for_last_row` · applies to Asset Depreciation Schedule · confidence high

Without life extension recompute final boundary from availability plus index and opening count together times frequency months preserving availability month end. With opening balance prorate charge from scheduled date through boundary. Otherwise subtract first stored charge only without extension. Move posting by inclusive days minus one.

**Conditions**

- Without life extension recompute final boundary from availability plus index and opening count together times frequency months preserving availability month end.
- With opening balance prorate charge from scheduled date through boundary.
- Otherwise subtract first stored charge only without extension.

**Steps**

1. Without life extension recompute final boundary from availability plus index and opening count together times frequency months preserving availability month end.
2. With opening balance prorate charge from scheduled date through boundary.
3. Otherwise subtract first stored charge only without extension.
4. Move posting by inclusive days minus one.

**Edge cases**

- Otherwise subtract first stored charge only without extension.

**Formula**

Adjusted date = final boundary

**Evidence** [deppreciation_schedule_controller.py L425–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L425-L445) `DepreciationScheduleController.set_depreciation_amount_for_last_row`

**Tests cited** `TestAssetDepreciationSchedule.test_existing_asset_partial_first_period_with_month_end_posting_date`

---

<a id="e-assets-183"></a>

### E-ASSETS-183 · Shift selection

`defaulting` · trigger `called-by:DepreciationScheduleController.add_depr_schedule_row` · applies to Asset Depreciation Schedule · confidence high

Append schedule date and charge with no shift unless shift based. Use prior row shift at index when available. Missing shifts default during lookup for drafts and during append for all assets from cached default factor.

**Conditions**

- Append schedule date and charge with no shift unless shift based.
- Use prior row shift at index when available.
- Missing shifts default during lookup for drafts and during append for all assets from cached default factor.
- No default name requires a default shift factor.

**Steps**

1. Append schedule date and charge with no shift unless shift based.
2. Use prior row shift at index when available.
3. Missing shifts default during lookup for drafts and during append for all assets from cached default factor.

**Refused when**

- No default name requires a default shift factor.

**Edge cases**

- Append schedule date and charge with no shift unless shift based.
- Missing shifts default during lookup for drafts and during append for all assets from cached default factor.

**Evidence** [deppreciation_schedule_controller.py L476–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L476-L488) `DepreciationScheduleController.add_depr_schedule_row`; [deppreciation_schedule_controller.py L490–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L490-L498) `DepreciationScheduleController.get_row_shift`; [deppreciation_schedule_controller.py L559–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L559-L563) `get_default_shift_name`

**Tests cited** `TestAssetShiftFactor.test_shift_based_depreciation_needs_a_default_factor`

---

<a id="e-assets-184"></a>

### E-ASSETS-184 · Accumulation

`calculation` · trigger `called-by:DepreciationScheduleController.set_accumulated_depreciation` · applies to Asset Depreciation Schedule · confidence high

Begin with numeric opening balance and add each charge in order. Round only the stored result per row at accumulated field precision, leaving running sum unrounded.

**Conditions**

- Begin with numeric opening balance and add each charge in order.
- Round only the stored result per row at accumulated field precision, leaving running sum unrounded.

**Steps**

1. Begin with numeric opening balance and add each charge in order.
2. Round only the stored result per row at accumulated field precision, leaving running sum unrounded.

**Formula**

Stored cumulative = round(opening + sum through row)

**Evidence** [deppreciation_schedule_controller.py L500–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L500-L506) `DepreciationScheduleController.set_accumulated_depreciation`

**Tests cited** `TestDepreciationBasics.test_set_accumulated_depreciation`

---

<a id="e-assets-185"></a>

### E-ASSETS-185 · Daily period length

`calculation` · trigger `called-by:DepreciationScheduleController._get_total_days` · applies to Asset Depreciation Schedule · confidence high

Take start plus index minus one intervals then advance that date one interval. For month-end start force both to month ends then advance lower endpoint one day. Return lower endpoint and inclusive length. Fiscal year length likewise counts both endpoints.

**Steps**

1. Take start plus index minus one intervals then advance that date one interval.
2. For month-end start force both to month ends then advance lower endpoint one day.
3. Return lower endpoint and inclusive length.
4. Fiscal year length likewise counts both endpoints.

**Formula**

Days = upper − lower + one

**Evidence** [deppreciation_schedule_controller.py L514–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L514-L520) `DepreciationScheduleController._get_total_days`; [deppreciation_schedule_controller.py L522–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L522-L524) `DepreciationScheduleController.get_total_days_in_current_depr_year`

**Tests cited** `TestAssetDepreciationSchedule.test_daily_prorata_based_depr_on_sl_method`

---

<a id="e-assets-186"></a>

### E-ASSETS-186 · Company fiscal dates

`calculation` · trigger `called-by:DepreciationScheduleController.get_fiscal_year` · applies to Asset Depreciation Schedule · confidence high

Request asset company fiscal boundaries without raising on missing. If absent use current company fiscal start shifted by whole years from inclusive month distance, subtracting one year at exact multiples of twelve. End one day before next anniversary.

**Conditions**

- Request asset company fiscal boundaries without raising on missing.
- If absent use current company fiscal start shifted by whole years from inclusive month distance, subtracting one year at exact multiples of twelve.
- End one day before next anniversary.

**Steps**

1. Request asset company fiscal boundaries without raising on missing.
2. If absent use current company fiscal start shifted by whole years from inclusive month distance, subtracting one year at exact multiples of twelve.
3. End one day before next anniversary.

**Edge cases**

- Request asset company fiscal boundaries without raising on missing.
- If absent use current company fiscal start shifted by whole years from inclusive month distance, subtracting one year at exact multiples of twelve.

**Formula**

Year offset = floor((inclusive months − one) / 12)

**Evidence** [deppreciation_schedule_controller.py L526–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L526-L543) `DepreciationScheduleController.get_fiscal_year`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestAssetDepreciationSchedule.test_wdv_schedule_uses_asset_company_fiscal_year`

---

<a id="e-assets-187"></a>

### E-ASSETS-187 · Fractional coverage

`calculation` · trigger `called-by:get_elapsed_months` · applies to Asset Depreciation Schedule · confidence high

Count whole periods stepping back from day after end by multiples of frequency while result is at least start. At remaining boundary divide days since start by days back one more frequency.

**Conditions**

- Count whole periods stepping back from day after end by multiples of frequency while result is at least start.

**Steps**

1. Count whole periods stepping back from day after end by multiples of frequency while result is at least start.
2. At remaining boundary divide days since start by days back one more frequency.

**Formula**

Elapsed months = (whole periods + fractional remainder) × frequency

**Evidence** [deppreciation_schedule_controller.py L546–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L546-L556) `get_elapsed_months`

**Tests cited** `TestAssetDepreciationSchedule.test_reschedule_counts_partial_rows_booked_after_a_cancelled_entry`

---

<a id="e-assets-188"></a>

### E-ASSETS-188 · Fixed charge

`calculation` · trigger `called-by:StraightLineMethod.get_straight_line_depr_amount` · applies to Asset Depreciation Schedule · confidence high

For linear or manual compute numeric book carrying less numeric residual. Prefer shift calculation then daily, otherwise divide by pending periods without intermediate rounding or denominator guard.

**Conditions**

- Prefer shift calculation then daily, otherwise divide by pending periods without intermediate rounding or denominator guard.

**Steps**

1. For linear or manual compute numeric book carrying less numeric residual.
2. Prefer shift calculation then daily, otherwise divide by pending periods without intermediate rounding or denominator guard.

**Edge cases**

- Prefer shift calculation then daily, otherwise divide by pending periods without intermediate rounding or denominator guard.

**Formula**

Fixed amount = depreciable value / (pending months / frequency)

**Evidence** [depreciation_methods.py L17–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L17-L28) `StraightLineMethod.get_straight_line_depr_amount`; [depreciation_methods.py L30–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L30-L32) `StraightLineMethod.get_fixed_depr_amount`

**Tests cited** `TestDepreciationMethods.test_schedule_for_straight_line_method`, `TestDepreciationMethods.test_schedule_for_straight_line_method_for_existing_asset`

---

<a id="e-assets-189"></a>

### E-ASSETS-189 · Daily linear

`calculation` · trigger `called-by:StraightLineMethod.get_daily_prorata_based_depr_amount` · applies to Asset Depreciation Schedule · confidence high

Multiply daily amount by inclusive term days. Under total days divide depreciable value by pending days. Otherwise divide by pending years then inclusive current fiscal year days.

**Conditions**

- Otherwise divide by pending years then inclusive current fiscal year days.

**Steps**

1. Multiply daily amount by inclusive term days.
2. Under total days divide depreciable value by pending days.
3. Otherwise divide by pending years then inclusive current fiscal year days.

**Settings**

- Accounts Settings `calculate_depr_using_total_days` selects the pending day divisor.

**Edge cases**

- Otherwise divide by pending years then inclusive current fiscal year days.

**Formula**

Term = daily amount × term days

**Evidence** [depreciation_methods.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L34-L38) `StraightLineMethod.get_daily_prorata_based_depr_amount`; [depreciation_methods.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L40-L46) `StraightLineMethod.get_daily_depr_amount`

**Tests cited** `TestDepreciationMethods.test_schedule_for_straight_line_method_with_daily_prorata_based`, `TestAssetDepreciationSchedule.test_daily_prorata_based_depr_after_enabling_configuration`

---

<a id="e-assets-190"></a>

### E-ASSETS-190 · Weighted shifts

`calculation` · trigger `called-by:StraightLineMethod.get_shift_depr_amount` · applies to Asset Depreciation Schedule · confidence high

Without previous terms use fixed calculation. Otherwise map all shift names to factors. Sum numeric factors weighted by period shares excluding linked rows, using final count for draft asset and old length otherwise. Include new indices and treat missing factors as zero. Share is one except prorated first without opening balance uses first share and prorated last uses its complement. Do not weight numerator here.

**Conditions**

- Without previous terms use fixed calculation.
- Otherwise map all shift names to factors.
- Sum numeric factors weighted by period shares excluding linked rows, using final count for draft asset and old length otherwise.
- Share is one except prorated first without opening balance uses first share and prorated last uses its complement.

**Steps**

1. Without previous terms use fixed calculation.
2. Otherwise map all shift names to factors.
3. Sum numeric factors weighted by period shares excluding linked rows, using final count for draft asset and old length otherwise.
4. Include new indices and treat missing factors as zero.
5. Share is one except prorated first without opening balance uses first share and prorated last uses its complement.
6. Do not weight numerator here.

**Edge cases**

- Otherwise map all shift names to factors.
- Sum numeric factors weighted by period shares excluding linked rows, using final count for draft asset and old length otherwise.
- Include new indices and treat missing factors as zero.

**Formula**

Charge = depreciable value / weighted factor sum × current factor

**Evidence** [depreciation_methods.py L48–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L48-L64) `StraightLineMethod.get_shift_depr_amount`; [depreciation_methods.py L66–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L66-L77) `StraightLineMethod.get_period_share`; [depreciation_methods.py L79–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L79-L80) `StraightLineMethod.get_asset_shift_factors_map`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`, `TestAssetShiftAllocation.test_pro_rata_schedule_unchanged_on_resave`

---

<a id="e-assets-191"></a>

### E-ASSETS-191 · Declining charge

`calculation` · trigger `called-by:WDVMethod.get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · confidence high

Outside regional overrides, for nondaily declining methods compare current fiscal start to remembered start. On change remember start and compute and retain charge. Otherwise reuse previous charge.

**Conditions**

- Otherwise reuse previous charge.

**Steps**

1. Outside regional overrides, for nondaily declining methods compare current fiscal start to remembered start.
2. On change remember start and compute and retain charge.
3. Otherwise reuse previous charge.

**Edge cases**

- Otherwise reuse previous charge.

**Formula**

Charge = (numeric pending × numeric rate / 100) × frequency / 12

**Evidence** [depreciation_methods.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L85-L86) `WDVMethod.get_wdv_or_dd_depr_amount`; [depreciation_methods.py L89–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L89-L93) `WDVMethod.calculate_wdv_or_dd_based_depreciation_amount`; [depreciation_methods.py L95–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L95-L106) `WDVMethod.get_wdv_depr_amount`; [depreciation_methods.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L108-L112) `WDVMethod.is_fiscal_year_changed`

**Tests cited** `TestDepreciationMethods.test_schedule_for_double_declining_method`, `TestDepreciationMethods.test_monthly_depreciation_by_wdv_method`

---

<a id="e-assets-192"></a>

### E-ASSETS-192 · Daily declining

`calculation` · trigger `called-by:WDVMethod.is_fiscal_year_changed` · applies to Asset Depreciation Schedule · confidence high

On changed fiscal start remember it and cache pending times percentage divided by a hundred. Divide cached annual amount by current fiscal days then multiply by period days.

**Steps**

1. On changed fiscal start remember it and cache pending times percentage divided by a hundred.
2. Divide cached annual amount by current fiscal days then multiply by period days.

**Formula**

Charge = (annual amount / fiscal days) × period days

**Evidence** [depreciation_methods.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L108-L112) `WDVMethod.is_fiscal_year_changed`; [depreciation_methods.py L114–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L114-L118) `WDVMethod.get_daily_prorata_based_wdv_depr_amount`; [depreciation_methods.py L120–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L120-L127) `WDVMethod.get_daily_wdv_depr_amount`

**Tests cited** `TestAssetDepreciationSchedule.test_for_daily_prorata_based_depreciation_wdv_method_frequency_3_months`, `TestAssetDepreciationSchedule.test_for_daily_prorata_based_depreciation_wdv_method_frequency_6_months`, `TestAssetDepreciationSchedule.test_for_daily_prorata_based_depreciation_wdv_method_frequency_12_months`

---

<a id="e-assets-193"></a>

### E-ASSETS-193 · India annual tax charge

`calculation` · trigger `called-by:WDVMethod.get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

Under India override unnamed books or books without tax flag use ordinary declining calculation. Otherwise set tax flag on schedule. Count days from availability to day after fiscal end without company filter. Halve rate when at most 180 days. Derive date from start plus index periods preserving month end. For twelve-month frequency before next fiscal year use net with adjusted rate. Later use yearly opening with original rate, multiplying by 366 / 365 only for daily proration and leap posting year.

**Conditions**

- Under India override unnamed books or books without tax flag use ordinary declining calculation.
- Otherwise set tax flag on schedule.
- Count days from availability to day after fiscal end without company filter.
- Halve rate when at most 180 days.
- For twelve-month frequency before next fiscal year use net with adjusted rate.
- Later use yearly opening with original rate, multiplying by 366 / 365 only for daily proration and leap posting year.

**Steps**

1. Under India override unnamed books or books without tax flag use ordinary declining calculation.
2. Otherwise set tax flag on schedule.
3. Count days from availability to day after fiscal end without company filter.
4. Halve rate when at most 180 days.
5. Derive date from start plus index periods preserving month end.
6. For twelve-month frequency before next fiscal year use net with adjusted rate.
7. Later use yearly opening with original rate, multiplying by 366 / 365 only for daily proration and leap posting year.

**Settings**

- Finance Book `for_income_tax` enables special treatment.

**Edge cases**

- Otherwise set tax flag on schedule.

**Formula**

Charge = basis × (rate / 100). Leap years divide by four except centuries unless divisible by 400

**Evidence** [depreciation_methods.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L85-L86) `WDVMethod.get_wdv_or_dd_depr_amount`; [hooks.py L378–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L412) `<module>`; [asset_depreciation_schedule.py L23–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L82) `<module>`; [asset_depreciation_schedule.py L116–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L116-L117) `<module>`

---

<a id="e-assets-194"></a>

### E-ASSETS-194 · India monthly tax charge

`calculation` · trigger `called-by:WDVMethod.get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

For India tax books with monthly frequency use initial net and possibly halved rate before next fiscal start then yearly opening and original rate. Daily fraction uses days since previous scheduled date (one frequency back preserving month end, or day before availability for first) divided by initial use days then 365 in later years. Otherwise use reciprocal inclusive months from availability through fiscal end then one twelfth.

**Conditions**

- For India tax books with monthly frequency use initial net and possibly halved rate before next fiscal start then yearly opening and original rate.
- Daily fraction uses days since previous scheduled date (one frequency back preserving month end, or day before availability for first) divided by initial use days then 365 in later years.
- Otherwise use reciprocal inclusive months from availability through fiscal end then one twelfth.
- Tax frequency other than monthly or annual requires one of those intervals.

**Steps**

1. For India tax books with monthly frequency use initial net and possibly halved rate before next fiscal start then yearly opening and original rate.
2. Daily fraction uses days since previous scheduled date (one frequency back preserving month end, or day before availability for first) divided by initial use days then 365 in later years.
3. Otherwise use reciprocal inclusive months from availability through fiscal end then one twelfth.

**Refused when**

- Tax frequency other than monthly or annual requires one of those intervals.

**Edge cases**

- Otherwise use reciprocal inclusive months from availability through fiscal end then one twelfth.

**Formula**

Amount = basis × (rate / 100) × fraction

**Evidence** [depreciation_methods.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L85-L86) `WDVMethod.get_wdv_or_dd_depr_amount`; [hooks.py L378–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L412) `<module>`; [asset_depreciation_schedule.py L23–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L113) `<module>`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

---

<a id="e-assets-195"></a>

### E-ASSETS-195 · Plan dates

`validation` · trigger `validate` · applies to Asset Maintenance · confidence high

Require submitted asset then fetch all members by team parent. For periodic tasks recalculate missing due date or one unchanged as text from same named prior row while start, frequency, end or last completion changed as text. Convert empty result to null. Preserve explicit edits. Check dates before status and assignment.

**Conditions**

- Require submitted asset then fetch all members by team parent.
- For periodic tasks recalculate missing due date or one unchanged as text from same named prior row while start, frequency, end or last completion changed as text.
- Check dates before status and assignment.
- Unsubmitted asset requires submission.
- Start at or beyond supplied end requires earlier start.
- Due before start requires correction.

**Steps**

1. Require submitted asset then fetch all members by team parent.
2. For periodic tasks recalculate missing due date or one unchanged as text from same named prior row while start, frequency, end or last completion changed as text.
3. Convert empty result to null.
4. Preserve explicit edits.
5. Check dates before status and assignment.

**Refused when**

- Unsubmitted asset requires submission.
- Start at or beyond supplied end requires earlier start.
- Due before start requires correction.

**Edge cases**

- For periodic tasks recalculate missing due date or one unchanged as text from same named prior row while start, frequency, end or last completion changed as text.
- Convert empty result to null.

**Evidence** [asset_maintenance.py L34–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L34-L52) `AssetMaintenance.validate`; [asset_maintenance.py L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L54-L62) `AssetMaintenance.is_schedule_changed`; [asset_maintenance.py L76–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L76-L78) `AssetMaintenance.validate_asset`

**Tests cited** `TestAssetMaintenance.test_next_due_date_follows_a_changed_periodicity`, `TestAssetMaintenance.test_validations`, `TestAssetMaintenance.test_asset_must_be_submitted`

---

<a id="e-assets-196"></a>

### E-ASSETS-196 · Active assignments

`validation` · trigger `called-by:AssetMaintenance.validate_assignee` · applies to Asset Maintenance · confidence high

Leave cancelled tasks unchanged. Otherwise past parsed due date sets Overdue and a nonpast Overdue reverts to Planned. Validate assignment against team.

**Conditions**

- Otherwise past parsed due date sets Overdue and a nonpast Overdue reverts to Planned.
- Draft task without assignee requires member selection.
- Specified nonmember cannot take the task.

**Steps**

1. Leave cancelled tasks unchanged.
2. Otherwise past parsed due date sets Overdue and a nonpast Overdue reverts to Planned.
3. Validate assignment against team.

**Refused when**

- Draft task without assignee requires member selection.
- Specified nonmember cannot take the task.

**Edge cases**

- Leave cancelled tasks unchanged.
- Otherwise past parsed due date sets Overdue and a nonpast Overdue reverts to Planned.

**Evidence** [asset_maintenance.py L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L64-L74) `AssetMaintenance.validate_assignee`; [asset_maintenance.py L80–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L80-L86) `AssetMaintenance.set_task_status`

**Tests cited** `TestAssetMaintenance.test_cancelled_task_releases_its_log_and_assignee`

---

<a id="e-assets-197"></a>

### E-ASSETS-197 · Plan assignments

`automation` · trigger `on_update` · applies to Asset Maintenance · confidence high

For each noncancelled task add assignment with task label and due date only without an open ToDo for that plan and user. Supply user as singleton list. Remove open plan assignments outside active users using blank sentinel when empty. Then synchronize tasks.

**Conditions**

- For each noncancelled task add assignment with task label and due date only without an open ToDo for that plan and user.
- Remove open plan assignments outside active users using blank sentinel when empty.

**Steps**

1. For each noncancelled task add assignment with task label and due date only without an open ToDo for that plan and user.
2. Supply user as singleton list.
3. Remove open plan assignments outside active users using blank sentinel when empty.
4. Then synchronize tasks.

**Edge cases**

- Remove open plan assignments outside active users using blank sentinel when empty.

**Evidence** [asset_maintenance.py L88–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L88-L92) `AssetMaintenance.on_update`; [asset_maintenance.py L106–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L106-L119) `AssetMaintenance.close_unassigned_todos`; [asset_maintenance.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L121-L122) `AssetMaintenance.get_active_tasks`; [asset_maintenance.py L149–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L149-L168) `assign_tasks`

**Tests cited** `TestAssetMaintenance.test_todo_of_an_unassigned_user_is_closed`, `TestAssetMaintenance.test_assign_task_to_user_whose_name_is_not_the_email`

---

<a id="e-assets-198"></a>

### E-ASSETS-198 · Plan deletion

`state` · trigger `on_trash` · applies to Asset Maintenance · confidence high

Delete all linked draft logs ignoring permissions during trash. After deletion recompute status only if asset was In Maintenance.

**Conditions**

- Delete all linked draft logs ignoring permissions during trash.
- After deletion recompute status only if asset was In Maintenance.

**Steps**

1. Delete all linked draft logs ignoring permissions during trash.
2. After deletion recompute status only if asset was In Maintenance.

**Evidence** [asset_maintenance.py L94–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L94-L99) `AssetMaintenance.on_trash`; [asset_maintenance.py L101–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L101-L104) `AssetMaintenance.after_delete`

**Tests cited** `TestAssetMaintenance.test_delete_asset_maintenance_with_draft_logs`

---

<a id="e-assets-199"></a>

### E-ASSETS-199 · Log retirement

`state` · trigger `called-by:AssetMaintenance.sync_maintenance_tasks` · applies to Asset Maintenance · confidence high

Update logs for every noncancelled task. For plan draft logs outside those identifiers with Planned or Overdue state directly set Cancelled. Leave submitted history intact.

**Conditions**

- For plan draft logs outside those identifiers with Planned or Overdue state directly set Cancelled.

**Steps**

1. Update logs for every noncancelled task.
2. For plan draft logs outside those identifiers with Planned or Overdue state directly set Cancelled.
3. Leave submitted history intact.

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

### E-ASSETS-201 · Log upsert

`automation` · trigger `called-by:update_maintenance_log` · applies to Asset Maintenance · confidence high

Find one Planned or Overdue log by plan and task without document status filter. If absent skip without next date else insert using plan name as asset and plan, item identifiers, task and assignee user. On either insert or update set assignee label, certificate flag, description, string frequency, type and due date ignoring permissions. Existing log keeps stored email.

**Conditions**

- Find one Planned or Overdue log by plan and task without document status filter.
- If absent skip without next date else insert using plan name as asset and plan, item identifiers, task and assignee user.

**Steps**

1. Find one Planned or Overdue log by plan and task without document status filter.
2. If absent skip without next date else insert using plan name as asset and plan, item identifiers, task and assignee user.
3. On either insert or update set assignee label, certificate flag, description, string frequency, type and due date ignoring permissions.
4. Existing log keeps stored email.

**Edge cases**

- If absent skip without next date else insert using plan name as asset and plan, item identifiers, task and assignee user.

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

### E-ASSETS-204 · Completion dates

`validation` · trigger `validate` · applies to Asset Maintenance Log · confidence high

Require a task belonging to this plan. Reclassify Planned and Overdue by due date strictly before today as Overdue else Planned. Require completion date exactly for Completed.

**Conditions**

- Require a task belonging to this plan.
- Reclassify Planned and Overdue by due date strictly before today as Overdue else Planned.
- Require completion date exactly for Completed.
- Missing task requires selection.
- Different parent rejects task.
- Completed without date requires date.
- Future completion is refused.
- Date on any other status requires completion or date removal.

**Steps**

1. Require a task belonging to this plan.
2. Reclassify Planned and Overdue by due date strictly before today as Overdue else Planned.
3. Require completion date exactly for Completed.

**Refused when**

- Missing task requires selection.
- Different parent rejects task.
- Completed without date requires date.
- Future completion is refused.
- Date on any other status requires completion or date removal.

**Evidence** [asset_maintenance_log.py L45–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L45-L57) `AssetMaintenanceLog.validate`; [asset_maintenance_log.py L59–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L59-L67) `AssetMaintenanceLog.validate_task`

**Tests cited** `TestAssetMaintenanceLog.test_task_and_completion_date_validations`, `TestAssetMaintenanceLog.test_overdue_status_follows_the_due_date`

---

<a id="e-assets-205"></a>

### E-ASSETS-205 · Finish occurrence

`state` · trigger `on_submit` · applies to Asset Maintenance Log · confidence high

On Completed with different last completion compute next from log frequency, task end and completion, write both dates and Planned then save task. On Cancelled set task Cancelled and save. Always save parent and recompute asset only when In Maintenance with no due logs.

**Conditions**

- On Completed with different last completion compute next from log frequency, task end and completion, write both dates and Planned then save task.
- Always save parent and recompute asset only when In Maintenance with no due logs.
- Other statuses require completion or cancellation before submission.

**Steps**

1. On Completed with different last completion compute next from log frequency, task end and completion, write both dates and Planned then save task.
2. On Cancelled set task Cancelled and save.
3. Always save parent and recompute asset only when In Maintenance with no due logs.

**Refused when**

- Other statuses require completion or cancellation before submission.

**Edge cases**

- Always save parent and recompute asset only when In Maintenance with no due logs.

**Evidence** [asset_maintenance_log.py L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L69-L73) `AssetMaintenanceLog.on_submit`; [asset_maintenance_log.py L111–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L111-L128) `AssetMaintenanceLog.update_maintenance_task`; [asset_maintenance_log.py L130–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L130-L133) `AssetMaintenanceLog.update_asset_status`

**Tests cited** `TestAssetMaintenanceLog.test_cancelled_log_does_not_reschedule_the_task`, `TestAssetMaintenance.test_completing_the_last_occurrence_schedules_no_more_maintenance`

---

<a id="e-assets-206"></a>

### E-ASSETS-206 · Undo latest completion

`state` · trigger `on_cancel` · applies to Asset Maintenance Log · confidence high

Only revert Completed when task last date exists and matches and no later-created submitted completion for same task and date exists. Set last date to highest completion date of other submitted completed logs for task or null. Restore cancelled occurrence due date as next and save task then plan.

**Conditions**

- Only revert Completed when task last date exists and matches and no later-created submitted completion for same task and date exists.

**Steps**

1. Only revert Completed when task last date exists and matches and no later-created submitted completion for same task and date exists.
2. Set last date to highest completion date of other submitted completed logs for task or null.
3. Restore cancelled occurrence due date as next and save task then plan.

**Edge cases**

- Only revert Completed when task last date exists and matches and no later-created submitted completion for same task and date exists.

**Evidence** [asset_maintenance_log.py L75–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L75-L77) `AssetMaintenanceLog.on_cancel`; [asset_maintenance_log.py L79–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L79-L92) `AssetMaintenanceLog.revert_maintenance_task`; [asset_maintenance_log.py L94–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.py#L94-L109) `AssetMaintenanceLog.drives_task_schedule`

**Tests cited** `TestAssetMaintenanceLog.test_cancelling_a_completed_log_reverts_the_task`, `TestAssetMaintenanceLog.test_cancelling_a_superseded_completed_log_keeps_the_schedule`

---

<a id="e-assets-207"></a>

### E-ASSETS-207 · Overdue sweep

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset Maintenance Log · confidence high

Bulk set Planned logs to Overdue where due date precedes today then Planned tasks where next date precedes today without document state filter. Today is excluded.

**Conditions**

- Bulk set Planned logs to Overdue where due date precedes today then Planned tasks where next date precedes today without document state filter.

**Steps**

1. Bulk set Planned logs to Overdue where due date precedes today then Planned tasks where next date precedes today without document state filter.
2. Today is excluded.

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

### E-ASSETS-209 · Team composition

`validation` · trigger `validate` · applies to Asset Maintenance Team · confidence high

Check duplicate users within team only. Require any selected manager among current members for new team, changed manager or removal of previously included manager. Unchanged legacy outsiders pass.

**Conditions**

- Check duplicate users within team only.
- Require any selected manager among current members for new team, changed manager or removal of previously included manager.
- Repeated member requires distinct users.
- Manager outside membership under those conditions must join.

**Steps**

1. Check duplicate users within team only.
2. Require any selected manager among current members for new team, changed manager or removal of previously included manager.
3. Unchanged legacy outsiders pass.

**Refused when**

- Repeated member requires distinct users.
- Manager outside membership under those conditions must join.

**Edge cases**

- Unchanged legacy outsiders pass.

**Evidence** [asset_maintenance_team.py L29–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L29-L32) `AssetMaintenanceTeam.validate`; [asset_maintenance_team.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L34-L43) `AssetMaintenanceTeam.validate_unique_members`; [asset_maintenance_team.py L45–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L45-L57) `AssetMaintenanceTeam.validate_manager_is_member`; [asset_maintenance_team.py L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L83-L89) `AssetMaintenanceTeam.manager_left_members`; [asset_maintenance_team.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L91-L92) `AssetMaintenanceTeam.get_members`

**Tests cited** `TestAssetMaintenanceTeam.test_member_can_join_several_teams_but_only_once_per_team`, `TestAssetMaintenanceTeam.test_manager_must_be_a_member_and_assignees_cannot_be_removed`

---

<a id="e-assets-210"></a>

### E-ASSETS-210 · Removal protection

`validation` · trigger `called-by:AssetMaintenanceTeam.validate_removed_members_have_no_tasks` · applies to Asset Maintenance Team · confidence high

Subtract current members from previous and skip empty difference. Find distinct removed assignees on noncancelled tasks with maintenance parent type under any plan for this team.

**Conditions**

- Subtract current members from previous and skip empty difference.
- Find distinct removed assignees on noncancelled tasks with maintenance parent type under any plan for this team.
- Matches require reassignment before removal.

**Steps**

1. Subtract current members from previous and skip empty difference.
2. Find distinct removed assignees on noncancelled tasks with maintenance parent type under any plan for this team.

**Refused when**

- Matches require reassignment before removal.

**Edge cases**

- Subtract current members from previous and skip empty difference.

**Evidence** [asset_maintenance_team.py L59–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L59-L81) `AssetMaintenanceTeam.validate_removed_members_have_no_tasks`; [asset_maintenance_team.py L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L91-L92) `AssetMaintenanceTeam.get_members`; [asset_maintenance_team.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_team/asset_maintenance_team.py#L94-L95) `AssetMaintenanceTeam.get_asset_maintenances`

**Tests cited** `TestAssetMaintenanceTeam.test_manager_must_be_a_member_and_assignees_cannot_be_removed`

---

<a id="e-assets-211"></a>

### E-ASSETS-211 · Movement eligibility

`validation` · trigger `validate` · applies to Asset Movement · confidence high

Check duplicates first. Per row verify status and company then location followed by employee for Transfer and Issue, location only for Receipt or Transfer, otherwise employee. Check timestamp last.

**Conditions**

- Per row verify status and company then location followed by employee for Transfer and Issue, location only for Receipt or Transfer, otherwise employee.
- Repeated asset fails across rows.
- Unsubmitted or Scrapped, Sold or Capitalized asset cannot move.
- Foreign company asset cannot move.

**Steps**

1. Check duplicates first.
2. Per row verify status and company then location followed by employee for Transfer and Issue, location only for Receipt or Transfer, otherwise employee.
3. Check timestamp last.

**Refused when**

- Repeated asset fails across rows.
- Unsubmitted or Scrapped, Sold or Capitalized asset cannot move.
- Foreign company asset cannot move.

**Edge cases**

- Per row verify status and company then location followed by employee for Transfer and Issue, location only for Receipt or Transfer, otherwise employee.

**Evidence** [asset_movement.py L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L37-L42) `AssetMovement.validate`; [asset_movement.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L44-L49) `AssetMovement.validate_duplicate_assets`; [asset_movement.py L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L51-L57) `AssetMovement.validate_asset`; [asset_movement.py L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L59-L65) `AssetMovement.validate_movement`; [asset_movement.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L79-L81) `AssetMovement.validate_location_and_employee`

**Tests cited** `TestAssetMovement.test_movement_of_disposed_asset_is_refused`, `TestAssetMovement.test_same_asset_twice_is_refused`

---

<a id="e-assets-212"></a>

### E-ASSETS-212 · Movement chronology

`validation` · trigger `called-by:AssetMovement.validate_transaction_date` · applies to Asset Movement · confidence high

Fetch most recent submitted movement timestamp for asset by child link descending without company filter. Permit ties and first movements.

**Conditions**

- Fetch most recent submitted movement timestamp for asset by child link descending without company filter.
- Earlier timestamp requires chronological movement.

**Steps**

1. Fetch most recent submitted movement timestamp for asset by child link descending without company filter.
2. Permit ties and first movements.

**Refused when**

- Earlier timestamp requires chronological movement.

**Evidence** [asset_movement.py L67–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L67-L77) `AssetMovement.validate_transaction_date`

**Tests cited** `TestAssetMovement.test_movement_transaction_date`

---

<a id="e-assets-213"></a>

### E-ASSETS-213 · Location requirements

`validation` · trigger `called-by:AssetMovement.validate_location` · applies to Asset Movement · confidence high

For Transfer and Transfer and Issue default missing source to current location. Require a different destination. Receipt requires destination but permits current location and optional employee.

**Conditions**

- Require a different destination.
- Receipt requires destination but permits current location and optional employee.
- Explicit mismatched transfer source fails ownership.
- Missing transfer destination requires one.
- Equal endpoints block transfer.
- Missing receipt destination blocks receipt.
- Foreign receiving employee requires company match.

**Steps**

1. For Transfer and Transfer and Issue default missing source to current location.
2. Require a different destination.
3. Receipt requires destination but permits current location and optional employee.

**Refused when**

- Explicit mismatched transfer source fails ownership.
- Missing transfer destination requires one.
- Equal endpoints block transfer.
- Missing receipt destination blocks receipt.
- Foreign receiving employee requires company match.

**Edge cases**

- For Transfer and Transfer and Issue default missing source to current location.

**Evidence** [asset_movement.py L83–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L83-L105) `AssetMovement.validate_location`

**Tests cited** `TestAssetMovement.test_movement`

---

<a id="e-assets-214"></a>

### E-ASSETS-214 · Custody requirements

`validation` · trigger `called-by:AssetMovement.validate_employee` · applies to Asset Movement · confidence high

Issue requires recipient. Combined transfer and issue additionally requires sender. Compare any supplied sender against stored custodian.

**Conditions**

- Issue requires recipient.
- Combined transfer and issue additionally requires sender.
- Combined movement without sender requires one.
- Different sender fails custody check.
- Missing recipient prevents issue.
- Recipient outside company is refused.

**Steps**

1. Issue requires recipient.
2. Combined transfer and issue additionally requires sender.
3. Compare any supplied sender against stored custodian.

**Refused when**

- Combined movement without sender requires one.
- Different sender fails custody check.
- Missing recipient prevents issue.
- Recipient outside company is refused.

**Evidence** [asset_movement.py L107–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L107-L126) `AssetMovement.validate_employee`

**Tests cited** `TestAssetMovement.test_movement`

---

<a id="e-assets-215"></a>

### E-ASSETS-215 · Reconstruct movement

`state` · trigger `on_submit` · applies to Asset Movement · confidence high

On submission and cancellation independently resolve location and custodian per asset by latest submitted company movement joined by parent, timestamp then name descending limit one, empty on no hit. Location uses Receipt, Transfer or combined. Custodian uses Issue, Receipt, combined or any nonblank recipient.

**Steps**

1. On submission and cancellation independently resolve location and custodian per asset by latest submitted company movement joined by parent, timestamp then name descending limit one, empty on no hit.
2. Location uses Receipt, Transfer or combined.
3. Custodian uses Issue, Receipt, combined or any nonblank recipient.

**Edge cases**

- On submission and cancellation independently resolve location and custodian per asset by latest submitted company movement joined by parent, timestamp then name descending limit one, empty on no hit.

**Evidence** [asset_movement.py L128–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L128-L129) `AssetMovement.on_submit`; [asset_movement.py L131–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L131-L132) `AssetMovement.on_cancel`; [asset_movement.py L134–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L134-L141) `AssetMovement.set_latest_location_and_custodian_in_asset`; [asset_movement.py L143–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L143-L155) `AssetMovement.get_latest_location_and_custodian`; [asset_movement.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L157-L172) `AssetMovement.get_latest_movement_value`; [asset_movement.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L13-L14) `<module>`

**Tests cited** `TestAssetMovement.test_last_movement_cancellation`, `TestAssetMovement.test_location_and_custodian_are_resolved_separately`

---

<a id="e-assets-216"></a>

### E-ASSETS-216 · Movement history

`state` · trigger `called-by:AssetMovement.set_latest_location_and_custodian_in_asset` · applies to Asset Movement · confidence high

Directly write changed string custodian including clearing and changed nonempty location only. Log combined receipt and issue when both changed to populated values, else location alone first, then new employee alone, then return by former employee when cleared. No changes produce no activity.

**Conditions**

- Directly write changed string custodian including clearing and changed nonempty location only.
- Log combined receipt and issue when both changed to populated values, else location alone first, then new employee alone, then return by former employee when cleared.

**Steps**

1. Directly write changed string custodian including clearing and changed nonempty location only.
2. Log combined receipt and issue when both changed to populated values, else location alone first, then new employee alone, then return by former employee when cleared.
3. No changes produce no activity.

**Edge cases**

- No changes produce no activity.

**Evidence** [asset_movement.py L134–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L134-L141) `AssetMovement.set_latest_location_and_custodian_in_asset`; [asset_movement.py L174–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L174-L186) `AssetMovement.update_asset_location_and_custodian`; [asset_movement.py L188–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L188-L211) `AssetMovement.log_asset_activity`

**Tests cited** `TestAssetMovement.test_return_to_current_location_logs_custodian_removal`

---

<a id="e-assets-217"></a>

### E-ASSETS-217 · Repair eligibility

`validation` · trigger `validate` · applies to Asset Repair · confidence high

Lazy load asset. Clear capitalization and life increase when computed base state is Fully Depreciated. Then validate dates and invoices, compute parts, invoiced and total cost, check repair state and set downtime.

**Conditions**

- Clear capitalization and life increase when computed base state is Fully Depreciated.
- Asset without submission requires submission.
- Sold, Scrapped or Capitalized asset blocks repair.

**Steps**

1. Lazy load asset.
2. Clear capitalization and life increase when computed base state is Fully Depreciated.
3. Then validate dates and invoices, compute parts, invoiced and total cost, check repair state and set downtime.

**Refused when**

- Asset without submission requires submission.
- Sold, Scrapped or Capitalized asset blocks repair.

**Evidence** [asset_repair.py L63–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L63-L72) `AssetRepair.validate`; [asset_repair.py L82–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L82-L93) `AssetRepair.validate_asset`

**Tests cited** `TestAssetRepair.test_draft_asset_cannot_be_repaired`, `TestAssetRepair.test_capitalized_asset_cannot_be_repaired`

---

<a id="e-assets-218"></a>

### E-ASSETS-218 · Completion requirements

`validation` · trigger `called-by:AssetRepair.validate_dates` · applies to Asset Repair · confidence high

Require Completed for submission. Require date for Completed and compare calendar dates whenever completion supplied. Store downtime with hours suffix only for Completed with both timestamps else clear it.

**Conditions**

- Require Completed for submission.
- Require date for Completed and compare calendar dates whenever completion supplied.
- Store downtime with hours suffix only for Completed with both timestamps else clear it.
- Missing completion date blocks Completed.
- Completion day before failure requires correction.
- Submission outside Completed requires finishing repair.

**Steps**

1. Require Completed for submission.
2. Require date for Completed and compare calendar dates whenever completion supplied.
3. Store downtime with hours suffix only for Completed with both timestamps else clear it.

**Refused when**

- Missing completion date blocks Completed.
- Completion day before failure requires correction.
- Submission outside Completed requires finishing repair.

**Evidence** [asset_repair.py L95–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L95-L102) `AssetRepair.validate_dates`; [asset_repair.py L282–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L282-L284) `AssetRepair.check_repair_status`; [asset_repair.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L286-L291) `AssetRepair.set_downtime`

**Tests cited** `TestAssetRepair.test_repair_with_cancelled_status_cannot_be_submitted`, `TestAssetRepair.test_completed_repair_requires_completion_date`

---

<a id="e-assets-219"></a>

### E-ASSETS-219 · Downtime

`calculation` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_downtime` · applies to Asset Repair · confidence high

Return hours from failure timestamp to completion rounded to two decimals with native nearest-even rounding. Same-day negative intervals are not clamped.

**Conditions**

- Return hours from failure timestamp to completion rounded to two decimals with native nearest-even rounding.

**Steps**

1. Return hours from failure timestamp to completion rounded to two decimals with native nearest-even rounding.
2. Same-day negative intervals are not clamped.

**Edge cases**

- Same-day negative intervals are not clamped.

**Formula**

Hours = round(elapsed hours, two decimals)

**Evidence** [asset_repair.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L569-L572) `get_downtime`

**Tests cited** `TestAssetRepair.test_downtime_stays_in_sync_with_dates`

---

<a id="e-assets-220"></a>

### E-ASSETS-220 · Invoice pairs

`validation` · trigger `called-by:AssetRepair.validate_purchase_invoices` · applies to Asset Repair · confidence high

Collect duplicates by invoice and expense account before bulk fetching document status for all invoice names. Require submitted status then check each account and cost.

**Conditions**

- Collect duplicates by invoice and expense account before bulk fetching document status for all invoice names.
- Require submitted status then check each account and cost.
- Repeated pairs report all later row numbers and pairs.
- Missing or unsubmitted invoices report all affected rows.

**Steps**

1. Collect duplicates by invoice and expense account before bulk fetching document status for all invoice names.
2. Require submitted status then check each account and cost.

**Refused when**

- Repeated pairs report all later row numbers and pairs.
- Missing or unsubmitted invoices report all affected rows.

**Evidence** [asset_repair.py L104–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L104-L110) `AssetRepair.validate_purchase_invoices`; [asset_repair.py L112–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L112-L131) `AssetRepair.validate_duplicate_purchase_invoices`; [asset_repair.py L133–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L133-L157) `AssetRepair.validate_purchase_invoice_status`

**Tests cited** `TestAssetRepair.test_purchase_invoice`

---

<a id="e-assets-221"></a>

### E-ASSETS-221 · Expense ceiling

`validation` · trigger `called-by:AssetRepair.validate_expense_account` · applies to Asset Repair · confidence high

Require membership in invoice service expense accounts then compute availability excluding this repair. Round and store row repair amount to its field precision. Equality passes without a separate positive check.

**Conditions**

- Require membership in invoice service expense accounts then compute availability excluding this repair.
- Equality passes without a separate positive check.
- Ineligible account requires nonstock expense.
- Excess allocation reports invoice, account and available amount.

**Steps**

1. Require membership in invoice service expense accounts then compute availability excluding this repair.
2. Round and store row repair amount to its field precision.
3. Equality passes without a separate positive check.

**Refused when**

- Ineligible account requires nonstock expense.
- Excess allocation reports invoice, account and available amount.

**Evidence** [asset_repair.py L159–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L159-L172) `AssetRepair.validate_expense_account`; [asset_repair.py L174–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L174-L192) `AssetRepair.validate_purchase_invoice_repair_cost`

**Tests cited** `TestAssetRepair.test_repair_cost_exceeds_available_amount`, `TestAssetRepair.test_repair_cost_uses_exact_remaining_available_amount`

---

<a id="e-assets-222"></a>

### E-ASSETS-222 · Status reconciliation

`automation` · trigger `on_update` · applies to Asset Repair · confidence high

Log changed Pending, Completed or Cancelled immediately with repair link. Draft saves queue status refresh. Delete and discard log closure only for Pending but always request refresh. Enqueue after commit, running immediately in tests. Worker locks and reloads asset for status recomputation.

**Conditions**

- Log changed Pending, Completed or Cancelled immediately with repair link.
- Delete and discard log closure only for Pending but always request refresh.
- Enqueue after commit, running immediately in tests.

**Steps**

1. Log changed Pending, Completed or Cancelled immediately with repair link.
2. Draft saves queue status refresh.
3. Delete and discard log closure only for Pending but always request refresh.
4. Enqueue after commit, running immediately in tests.
5. Worker locks and reloads asset for status recomputation.

**Porting notes**

- Delayed jobs read current state, so log events during save.

**Evidence** [asset_repair.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L74-L80) `AssetRepair.on_update`; [asset_repair.py L194–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L194-L202) `AssetRepair.add_repair_activity`; [asset_repair.py L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L204-L210) `AssetRepair.update_status`; [asset_repair.py L270–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L270-L272) `AssetRepair.after_delete`; [asset_repair.py L274–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L274-L276) `AssetRepair.on_discard`; [asset_repair.py L278–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L278-L280) `AssetRepair.close_pending_repair_activity`; [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`; [asset_repair.py L546–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L546-L552) `update_asset_status_after_repair`

**Tests cited** `TestAssetRepair.test_resaving_pending_repair_does_not_log_again`, `TestAssetRepair.test_repair_events_are_logged_when_completed_before_status_jobs_run`, `TestAssetRepair.test_discarding_or_deleting_pending_repair_logs_closing_entry`

---

<a id="e-assets-223"></a>

### E-ASSETS-223 · Repair estimate

`calculation` · trigger `called-by:AssetRepair.calculate_consumed_items_cost` · applies to Asset Repair · confidence high

Set each parts value from numeric rate times consumed quantity and sum without explicit rounding. Sum numeric invoice allocations separately. Add both numeric totals.

**Conditions**

- Set each parts value from numeric rate times consumed quantity and sum without explicit rounding.

**Steps**

1. Set each parts value from numeric rate times consumed quantity and sum without explicit rounding.
2. Sum numeric invoice allocations separately.
3. Add both numeric totals.

**Formula**

Total = sum(rate × quantity) + sum(invoice repair costs)

**Evidence** [asset_repair.py L212–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L212-L217) `AssetRepair.calculate_consumed_items_cost`; [asset_repair.py L219–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L219-L220) `AssetRepair.calculate_repair_cost`; [asset_repair.py L222–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L222-L223) `AssetRepair.calculate_total_repair_cost`

**Tests cited** `TestAssetRepair.test_stock_item_total_value`, `TestAssetRepair.test_total_repair_cost`

---

<a id="e-assets-224"></a>

### E-ASSETS-224 · Repair submission

`state` · trigger `on_submit` · applies to Asset Repair · confidence high

Issue stock then refresh actual cost. Only when capitalizing update value, apply life extension, reschedule with asset and repair links and make ledger entries. Always log submission and queue status.

**Conditions**

- Only when capitalizing update value, apply life extension, reschedule with asset and repair links and make ledger entries.

**Steps**

1. Issue stock then refresh actual cost.
2. Only when capitalizing update value, apply life extension, reschedule with asset and repair links and make ledger entries.
3. Always log submission and queue status.

**Evidence** [asset_repair.py L225–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L225-L239) `AssetRepair.on_submit`; [asset_repair.py L530–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L530-L534) `AssetRepair.get_depreciation_note`; [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`

**Tests cited** `TestAssetRepair.test_no_increase_in_asset_value_when_not_capitalized`, `TestAssetRepair.test_increase_in_asset_value_due_to_repair_cost_capitalisation`

---

<a id="e-assets-225"></a>

### E-ASSETS-225 · Repair cancellation

`state` · trigger `called-by:AssetRepair.cancel_sabb` · applies to Asset Repair · confidence high

Cancel one submitted stock entry linked by repair bypassing permissions. Reload asset. If capitalizing reverse value, reverse ledger, reverse life and regenerate schedules with repair note. Log cancellation then clear each bundle link before cancelling its bundle.

**Conditions**

- If capitalizing reverse value, reverse ledger, reverse life and regenerate schedules with repair note.
- Log cancellation then clear each bundle link before cancelling its bundle.

**Steps**

1. Cancel one submitted stock entry linked by repair bypassing permissions.
2. Reload asset.
3. If capitalizing reverse value, reverse ledger, reverse life and regenerate schedules with repair note.
4. Log cancellation then clear each bundle link before cancelling its bundle.

**Evidence** [asset_repair.py L241–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L241-L246) `AssetRepair.cancel_sabb`; [asset_repair.py L248–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L248-L261) `AssetRepair.on_cancel`; [asset_repair.py L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L263-L268) `AssetRepair.cancel_stock_entry`; [asset_repair.py L530–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L530-L534) `AssetRepair.get_depreciation_note`; [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`

**Tests cited** `TestAssetRepair.test_stock_entry_is_cancelled_only_with_its_repair`

---

<a id="e-assets-226"></a>

### E-ASSETS-226 · Capitalized value

`state` · trigger `called-by:AssetRepair.update_asset_value` · applies to Asset Repair · confidence high

Add total on submission or subtract otherwise from asset total and additional cost. For calculated assets adjust every book carrying amount similarly. Otherwise adjust header except cancellation without prior value update flag, setting that flag on submission. Save bypassing submitted checks and permissions and synchronize header.

**Conditions**

- Add total on submission or subtract otherwise from asset total and additional cost.
- Otherwise adjust header except cancellation without prior value update flag, setting that flag on submission.

**Steps**

1. Add total on submission or subtract otherwise from asset total and additional cost.
2. For calculated assets adjust every book carrying amount similarly.
3. Otherwise adjust header except cancellation without prior value update flag, setting that flag on submission.
4. Save bypassing submitted checks and permissions and synchronize header.

**Edge cases**

- Add total on submission or subtract otherwise from asset total and additional cost.
- Otherwise adjust header except cancellation without prior value update flag, setting that flag on submission.

**Evidence** [asset_repair.py L293–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L293-L308) `AssetRepair.update_asset_value`; [asset_repair.py L310–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L310-L317) `AssetRepair.update_value_after_depreciation`

**Tests cited** `TestAssetRepair.test_capitalized_repair_raises_value_of_asset_without_depreciation`, `TestAssetRepair.test_cancelling_old_repair_does_not_lower_value_of_asset_without_depreciation`

---

<a id="e-assets-227"></a>

### E-ASSETS-227 · Issue parts

`posting` · trigger `called-by:AssetRepair.decrease_stock_quantity` · applies to Asset Repair · confidence high

Skip without stock. Insert and submit a Material Issue ignoring permissions with repair link, company and fixed completion timestamp. After serial validation append each source warehouse, item, consumed quantity, basic valuation rate, bundle, center, project and accounting dimensions.

**Conditions**

- Skip without stock.
- Insert and submit a Material Issue ignoring permissions with repair link, company and fixed completion timestamp.
- After serial validation append each source warehouse, item, consumed quantity, basic valuation rate, bundle, center, project and accounting dimensions.

**Steps**

1. Skip without stock.
2. Insert and submit a Material Issue ignoring permissions with repair link, company and fixed completion timestamp.
3. After serial validation append each source warehouse, item, consumed quantity, basic valuation rate, bundle, center, project and accounting dimensions.

**Edge cases**

- Skip without stock.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | repair consumption | warehouse | consumed units at stock valuation | Cancel submitted issue |

**Evidence** [asset_repair.py L322–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L322-L361) `AssetRepair.decrease_stock_quantity`

**Tests cited** `TestAssetRepair.test_decrease_stock_quantity`, `TestAssetRepair.test_stock_entry_is_posted_on_the_completion_date`

---

<a id="e-assets-228"></a>

### E-ASSETS-228 · Actual stock value

`calculation` · trigger `called-by:AssetRepair.set_consumed_items_cost_from_stock_entry` · applies to Asset Repair · confidence high

Only with parts find one submitted repair issue and pair its details by ascending index with parts strictly in order. Write detail valuation rate and amount to each row directly then persist consumed and grand totals.

**Conditions**

- Only with parts find one submitted repair issue and pair its details by ascending index with parts strictly in order.
- Unequal list lengths raise a pairing failure.

**Steps**

1. Only with parts find one submitted repair issue and pair its details by ascending index with parts strictly in order.
2. Write detail valuation rate and amount to each row directly then persist consumed and grand totals.

**Refused when**

- Unequal list lengths raise a pairing failure.

**Formula**

Consumed = sum(numeric detail amounts). Total = numeric repair cost + consumed

**Evidence** [asset_repair.py L363–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L363-L386) `AssetRepair.set_consumed_items_cost_from_stock_entry`; [asset_repair.py L319–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L319-L320) `AssetRepair.get_total_value_of_stock_consumed`

**Tests cited** `TestAssetRepair.test_capitalized_stock_items_are_valued_at_the_stock_ledger_rate`

---

<a id="e-assets-229"></a>

### E-ASSETS-229 · Repair tracking

`validation` · trigger `called-by:AssetRepair.validate_serial_no` · applies to Asset Repair · confidence high

Check cached serial requirement without bundle. Mark every supplied bundle Outward and set its voucher type to Stock Entry.

**Conditions**

- Check cached serial requirement without bundle.
- Serialized item without bundle requires one.

**Steps**

1. Check cached serial requirement without bundle.
2. Mark every supplied bundle Outward and set its voucher type to Stock Entry.

**Refused when**

- Serialized item without bundle requires one.

**Evidence** [asset_repair.py L388–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L388-L403) `AssetRepair.validate_serial_no`

**Tests cited** `TestAssetRepair.test_serialized_item_consumption`

---

<a id="e-assets-230"></a>

### E-ASSETS-230 · Capitalize services

`posting` · trigger `called-by:AssetRepair.make_gl_entries` · applies to Asset Repair · confidence high

Ignore general and stock ledger links on cancellation. Only for positive total resolve asset fixed account and post invoice then parts entries with cancellation flag. For positive aggregate invoice cost credit each allocated expense and debit fixed for aggregate against distinct expense names and asset reference, all on completion with repair identity, company and center.

**Conditions**

- Only for positive total resolve asset fixed account and post invoice then parts entries with cancellation flag.
- For positive aggregate invoice cost credit each allocated expense and debit fixed for aggregate against distinct expense names and asset reference, all on completion with repair identity, company and center.

**Steps**

1. Ignore general and stock ledger links on cancellation.
2. Only for positive total resolve asset fixed account and post invoice then parts entries with cancellation flag.
3. For positive aggregate invoice cost credit each allocated expense and debit fixed for aggregate against distinct expense names and asset reference, all on completion with repair identity, company and center.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed asset | invoice expenses | same repair allocations in base and account currency | Dispatch cancellation |

**Evidence** [asset_repair.py L405–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L405-L411) `AssetRepair.make_gl_entries`; [asset_repair.py L413–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L413-L420) `AssetRepair.get_gl_entries`; [asset_repair.py L422–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L422-L464) `AssetRepair.get_gl_entries_for_repair_cost`

**Tests cited** `TestAssetRepair.test_gl_entries_with_capitalized_asset_repair`

---

<a id="e-assets-231"></a>

### E-ASSETS-231 · Capitalize parts

`posting` · trigger `called-by:AssetRepair.get_gl_entries_for_consumed_items` · applies to Asset Repair · confidence high

Only with stock fetch one linked issue without status restriction and all its detail expenses and amounts. Without perpetual inventory require cached default expense. For each positive amount credit detail expense or default and debit fixed against stock entry on completion using repair company and center.

**Conditions**

- Only with stock fetch one linked issue without status restriction and all its detail expenses and amounts.
- Without perpetual inventory require cached default expense.
- For each positive amount credit detail expense or default and debit fixed against stock entry on completion using repair company and center.
- Periodic inventory without default expense requires company setup.

**Steps**

1. Only with stock fetch one linked issue without status restriction and all its detail expenses and amounts.
2. Without perpetual inventory require cached default expense.
3. For each positive amount credit detail expense or default and debit fixed against stock entry on completion using repair company and center.

**Refused when**

- Periodic inventory without default expense requires company setup.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed asset | detail expense or default | positive issue detail amount in both currencies | Reverse repair |

**Evidence** [asset_repair.py L466–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L466-L520) `AssetRepair.get_gl_entries_for_consumed_items`

**Tests cited** `TestAssetRepair.test_gl_entries_with_perpetual_inventory`, `TestAssetRepair.test_gl_entries_with_periodical_inventory`

---

<a id="e-assets-232"></a>

### E-ASSETS-232 · Life extension

`state` · trigger `called-by:AssetRepair.set_increase_in_asset_life` · applies to Asset Repair · confidence high

For calculated assets with positive integer increase update every book directly by adding that integer to existing integer extension on submission or subtracting otherwise. Skip nonpositive changes.

**Conditions**

- For calculated assets with positive integer increase update every book directly by adding that integer to existing integer extension on submission or subtracting otherwise.
- Skip nonpositive changes.

**Steps**

1. For calculated assets with positive integer increase update every book directly by adding that integer to existing integer extension on submission or subtracting otherwise.
2. Skip nonpositive changes.

**Edge cases**

- For calculated assets with positive integer increase update every book directly by adding that integer to existing integer extension on submission or subtracting otherwise.
- Skip nonpositive changes.

**Evidence** [asset_repair.py L522–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L522-L528) `AssetRepair.set_increase_in_asset_life`

**Tests cited** `TestAssetRepair.test_increase_in_asset_life`

---

<a id="e-assets-233"></a>

### E-ASSETS-233 · Repair picker access

`permission` · trigger `called-by:check_asset_repair_access` · applies to Asset Repair · confidence high

Require repair permission then for a nonempty string company check any company restrictions for this user on Asset Repair. No restriction list allows all.

**Conditions**

- Require repair permission then for a nonempty string company check any company restrictions for this user on Asset Repair.
- Repair access denial blocks picker.
- Company outside nonempty allowed list is refused.

**Steps**

1. Require repair permission then for a nonempty string company check any company restrictions for this user on Asset Repair.
2. No restriction list allows all.

**Refused when**

- Repair access denial blocks picker.
- Company outside nonempty allowed list is refused.

**Edge cases**

- No restriction list allows all.

**Evidence** [asset_repair.py L555–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L555-L566) `check_asset_repair_access`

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

### E-ASSETS-235 · Expense search

`integration` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_expense_accounts` · applies to Asset Repair · confidence high

Return empty for missing or nonstring invoice or unresolved company. After repair access return singleton rows of distinct truthy expenses from all invoice details excluding fixed rows and codes found in stock item lookup. Ignore text and pagination. Missing item codes are eligible.

**Conditions**

- After repair access return singleton rows of distinct truthy expenses from all invoice details excluding fixed rows and codes found in stock item lookup.

**Steps**

1. Return empty for missing or nonstring invoice or unresolved company.
2. After repair access return singleton rows of distinct truthy expenses from all invoice details excluding fixed rows and codes found in stock item lookup.
3. Ignore text and pagination.
4. Missing item codes are eligible.

**Edge cases**

- Return empty for missing or nonstring invoice or unresolved company.
- Missing item codes are eligible.

**Evidence** [asset_repair.py L613–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L613-L631) `get_expense_accounts`; [asset_repair.py L634–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L634-L672) `_get_expense_accounts_for_purchase_invoice`

**Tests cited** `TestAssetRepair.test_repair_roles_use_invoices_and_capitalize_spares`

---

<a id="e-assets-236"></a>

### E-ASSETS-236 · Available repair amount

`calculation` · trigger `api:erpnext.assets.doctype.asset_repair.asset_repair.get_unallocated_repair_cost` · applies to Asset Repair · confidence high

Public access returns zero without invoice or expense, otherwise requires invoice read. Internally subtract allocations from net ledger expense and round at repair invoice child cost precision without clamping.

**Conditions**

- Public access returns zero without invoice or expense, otherwise requires invoice read.
- Internally subtract allocations from net ledger expense and round at repair invoice child cost precision without clamping.
- Invoice read denial blocks public lookup.

**Steps**

1. Public access returns zero without invoice or expense, otherwise requires invoice read.
2. Internally subtract allocations from net ledger expense and round at repair invoice child cost precision without clamping.

**Refused when**

- Invoice read denial blocks public lookup.

**Edge cases**

- Public access returns zero without invoice or expense, otherwise requires invoice read.

**Formula**

Available = round(net expense − used)

**Evidence** [asset_repair.py L675–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L675-L687) `get_unallocated_repair_cost`; [asset_repair.py L690–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L690-L697) `_get_unallocated_repair_cost`

**Tests cited** `TestAssetRepair.test_repair_cost_uses_exact_remaining_available_amount`

---

<a id="e-assets-237"></a>

### E-ASSETS-237 · Allocation sources

`calculation` · trigger `called-by:get_allocated_repair_cost` · applies to Asset Repair · confidence high

Sum submitted repair invoice child costs by invoice and expense excluding optional repair parent. Separately total uncancelled Purchase Invoice ledger debits less credits by voucher number and account. Return numeric zero on absent totals.

**Steps**

1. Sum submitted repair invoice child costs by invoice and expense excluding optional repair parent.
2. Separately total uncancelled Purchase Invoice ledger debits less credits by voucher number and account.
3. Return numeric zero on absent totals.

**Edge cases**

- Return numeric zero on absent totals.

**Porting notes**

- Concurrent allocation checks show no explicit locking.

**Formula**

Used = sum(allocated costs). Expense = sum(debits) − sum(credits)

**Evidence** [asset_repair.py L700–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L700-L721) `get_allocated_repair_cost`; [asset_repair.py L724–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L724-L739) `get_total_expense_amount`

**Tests cited** `TestAssetRepair.test_repair_cost_uses_exact_remaining_available_amount`

---

<a id="e-assets-238"></a>

### E-ASSETS-238 · Initialize allocation

`defaulting` · trigger `validate` · applies to Asset Shift Allocation · confidence high

Load active asset and book schedule. After insert append its dates, charges, accumulated balances, journal links and shifts then save skipping validation.

**Conditions**

- After insert append its dates, charges, accumulated balances, journal links and shifts then save skipping validation.
- Existing schedule without shift calculation requires shift mode.
- Missing active schedule requires matching asset and book.

**Steps**

1. Load active asset and book schedule.
2. After insert append its dates, charges, accumulated balances, journal links and shifts then save skipping validation.

**Refused when**

- Existing schedule without shift calculation requires shift mode.
- Missing active schedule requires matching asset and book.

**Edge cases**

- After insert append its dates, charges, accumulated balances, journal links and shifts then save skipping validation.

**Evidence** [asset_shift_allocation.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L44-L49) `AssetShiftAllocation.validate`; [asset_shift_allocation.py L51–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L51-L52) `AssetShiftAllocation.after_insert`; [asset_shift_allocation.py L196–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L196-L207) `AssetShiftAllocation.modify_depr_schedule`; [asset_shift_allocation.py L209–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L209-L227) `AssetShiftAllocation.fetch_and_set_depr_schedule`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---

<a id="e-assets-239"></a>

### E-ASSETS-239 · Refresh bookings

`validation` · trigger `validate` · applies to Asset Shift Allocation · confidence high

With terms replace journal links by parsed active date, clearing unmatched. Compare booked shifts by position. Balance shifts then rebuild a temporary schedule using first matching book index or last row when unmatched. Replace rows with projected dates, charges, cumulative values, journals and shifts.

**Conditions**

- With terms replace journal links by parsed active date, clearing unmatched.
- Balance shifts then rebuild a temporary schedule using first matching book index or last row when unmatched.
- Replace rows with projected dates, charges, cumulative values, journals and shifts.
- Changed booked shift reports zero-based position and blocks edit.

**Steps**

1. With terms replace journal links by parsed active date, clearing unmatched.
2. Compare booked shifts by position.
3. Balance shifts then rebuild a temporary schedule using first matching book index or last row when unmatched.
4. Replace rows with projected dates, charges, cumulative values, journals and shifts.

**Refused when**

- Changed booked shift reports zero-based position and blocks edit.

**Evidence** [asset_shift_allocation.py L46–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L46-L49) `AssetShiftAllocation.validate`; [asset_shift_allocation.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L65-L72) `AssetShiftAllocation.set_booked_journal_entries`; [asset_shift_allocation.py L74–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L74-L81) `AssetShiftAllocation.validate_invalid_shift_change`; [asset_shift_allocation.py L83–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L83-L95) `AssetShiftAllocation.update_depr_schedule`; [asset_shift_allocation.py L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L187-L194) `AssetShiftAllocation.get_finance_book_row`; [asset_shift_allocation.py L196–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L196-L207) `AssetShiftAllocation.modify_depr_schedule`

**Tests cited** `TestAssetShiftAllocation.test_submit_uses_entries_posted_after_save`

---

<a id="e-assets-240"></a>

### E-ASSETS-240 · Factor imbalance

`calculation` · trigger `called-by:AssetShiftAllocation.adjust_depr_shifts` · applies to Asset Shift Allocation · confidence high

Map shift names to factors and invert with last duplicate winning. Include every row with unknown shift worth zero. Positive difference reduces shifts, negative appends, zero leaves intact.

**Conditions**

- Map shift names to factors and invert with last duplicate winning.
- Include every row with unknown shift worth zero.

**Steps**

1. Map shift names to factors and invert with last duplicate winning.
2. Include every row with unknown shift worth zero.
3. Positive difference reduces shifts, negative appends, zero leaves intact.

**Edge cases**

- Include every row with unknown shift worth zero.
- Positive difference reduces shifts, negative appends, zero leaves intact.

**Formula**

Difference = proposed factor sum − active factor sum

**Evidence** [asset_shift_allocation.py L97–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L97-L111) `AssetShiftAllocation.adjust_depr_shifts`; [asset_shift_allocation.py L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.py#L113-L121) `AssetShiftAllocation.calculate_shift_factor_diff`

**Tests cited** `TestAssetShiftAllocation.test_asset_shift_allocation`

---
