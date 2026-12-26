---
title: "E-ASSETS: rules 001 to 120"
description: "Rule catalogue for Fixed assets, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Fixed assets](/kb/assets-projects/e-assets/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-assets-001"></a>

### E-ASSETS-001 · Purchase and opening precision

`calculation` · trigger `called-by:Asset.validate_precision` · applies to Asset · confidence high

During validation the asset rounds each truthy net purchase amount and opening accumulated depreciation to its own field precision. Throughout these rules server numeric conversion (flt) removes string commas and substitutes zero for null or conversion failure. Integer conversion tries integer then truncated float then the supplied default or zero. Without precision, float conversion does no rounding. With precision, use the specified method or system choice.

**Conditions**

- During validation the asset rounds each truthy net purchase amount and opening accumulated depreciation to its own field precision.
- Without precision, float conversion does no rounding.
- With precision, use the specified method or system choice.
- An unknown method stops rounding with a configuration error.

**Steps**

1. Legacy multiplies by ten to the precision and rounds to eight decimal places before nearest integer. Exact halves go to even at zero precision and toward positive infinity otherwise. Undo scaling.
2. Modern bankers scales absolute value, rounds to twelve places and chooses even for distance from half strictly below two raised to log base two of scaled magnitude minus fifty-two when that tolerance is below half. Otherwise round to nearest even and restore sign and scale. Zero stays zero.
3. Commercial adds one signed unit of floating point spacing before rounding except for zero or finite spacing at least a quarter step, where zero remains zero and large values use exact decimal quantization with halves away from zero.

**Settings**

- System Settings `rounding_method` falls back to legacy bankers rounding.

**Refused when**

- An unknown method stops rounding with a configuration error.

**Edge cases**

- Throughout these rules server numeric conversion (flt) removes string commas and substitutes zero for null or conversion failure.
- Integer conversion tries integer then truncated float then the supplied default or zero.
- Without precision, float conversion does no rounding.

**Formula**

Rounded field = configured rounding of input to field precision

**Evidence** [asset.py L509–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L509-L516) `Asset.validate_precision`; [data.py L1123–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1192) `<module>`; [data.py L1242–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1337) `<module>`

---

<a id="e-assets-002"></a>

### E-ASSETS-002 · Validation order

`validation` · trigger `validate` · applies to Asset · confidence high

When an asset is validated, the checks run in a fixed order and the first failure stops the save. The order is: category restriction, amount precision, linked purchase documents, purchase row selection, asset values, opening accumulated depreciation, company and reference match, item eligibility, cost center, missing-value defaults (with the category access check switched on), single-asset cost comparison, finance book uniqueness, and salvage value synchronization. Finally, if `calculate_depreciation` is on, the manual marker `is_fully_depreciated` is set to zero. The method does not call the validation of its parent controller class.

**Conditions**

- Frappe runs validate on both save and submit of the asset, and not for an update after submission.
- Validation is skipped when the caller sets the `ignore_validate` flag, as the automatic asset creation from purchase documents does.

**Steps**

1. Run the thirteen checks and defaulting steps in the order given in the statement.
2. If `calculate_depreciation` is on, clear `is_fully_depreciated`.

**Refused when**

- An asset marked fully depreciated cannot also calculate depreciation; this is refused by the asset value step before the marker is cleared.

**Edge cases**

- A calculating asset marked fully depreciated is already refused earlier by the asset value checks, so the final clearing normally changes nothing.

**Evidence** [asset.py L129–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L129-L146) `Asset.validate`; [document.py L1745–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1757) `Document.run_before_save_methods`; [buying_controller.py L2046–2047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2046-L2047) `BuyingController.make_asset`; [asset.py L554–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L554-L555) `Asset.validate_asset_values`

---

<a id="e-assets-003"></a>

### E-ASSETS-003 · Total cost and draft status on save

`calculation` · trigger `before_save` · applies to Asset · confidence high

On a draft save, after validation, the asset sets `total_asset_cost` to `net_purchase_amount` plus `additional_asset_cost` and sets `status` from the base status calculation, without the repair and maintenance overlay. Because the document is still a draft at this point, the status is Work In Progress for a Composite Asset and Draft for every other type.

**Conditions**

- The step runs only on the save action. Frappe does not run it on submit, cancel or update after submission, so `total_asset_cost` is not recalculated there.
- It does not run for assets inserted directly into the database by the automatic creation from a purchase document.

**Edge cases**

- The addition uses the raw field values with no rounding and no substitution for a missing value.

**Formula**

Total cost = net purchase amount + additional cost

**Evidence** [asset.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L148-L150) `Asset.before_save`; [asset.py L938–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L938-L944) `Asset.get_status`; [document.py L1752–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1757) `Document.run_before_save_methods`; [buying_controller.py L2048–2049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2048-L2049) `BuyingController.make_asset`

---

<a id="e-assets-004"></a>

### E-ASSETS-004 · Category restriction

`validation` · trigger `called-by:Asset.validate_category` · applies to Asset · confidence high

The asset reads the `non_depreciable_category` flag of the category currently named in `asset_category` and refuses to continue when the asset calculates depreciation and the flag is set. `asset_category` is a read-only field that the framework fetches from the item when link fields are checked on a new or draft document, so on a normal save the item's category is the one tested.

**Conditions**

- `calculate_depreciation` is on and the category is non-depreciable.

**Refused when**

- When depreciation calculation is selected for a non-depreciable category, the save is refused and the user is told to switch calculation off or choose another category.

**Edge cases**

- If `asset_category` is still empty when this check runs (for example because link checking was skipped), the check finds no flag and passes; the default from the item is filled in only by a later step, which does not repeat this check.

**Open questions**

- The fetch behaviour comes from the field definition of `asset_category` (fetched from the item, read only) and the framework link check.

**Evidence** [asset.py L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L498-L507) `Asset.validate_category`; [asset.py L519–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L519-L520) `Asset.validate_asset_values`

---

<a id="e-assets-005"></a>

### E-ASSETS-005 · Linked purchases

`validation` · trigger `called-by:Asset.validate_linked_purchase_documents` · applies to Asset · confidence high

Except during a flagged split, inspect receipt then invoice if present and check quantity for each after the draft check. Cancelled references do not fail this specific draft test.

**Conditions**

- Except during a flagged split, inspect receipt then invoice if present and check quantity for each after the draft check.
- A linked draft blocks creation until submitted.

**Steps**

1. Except during a flagged split, inspect receipt then invoice if present and check quantity for each after the draft check.
2. Cancelled references do not fail this specific draft test.

**Refused when**

- A linked draft blocks creation until submitted.

**Evidence** [asset.py L578–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L578-L598) `Asset.validate_linked_purchase_documents`

**Tests cited** `TestAsset.test_pr_or_pi_mandatory_if_not_existing_asset`

---

<a id="e-assets-006"></a>

### E-ASSETS-006 · Purchased quantity ceiling

`validation` · trigger `called-by:Asset.validate_asset_qty_with_purchase_doc` · applies to Asset · confidence high

For the selected Purchase Receipt or Purchase Invoice, the system adds up `asset_quantity` of all other assets with the same `item_code` that link to that document and are not cancelled (drafts count). It adds the quantity of the asset being saved and compares the total with the sum of the `qty` column of all rows of that item on the purchase document. The save is refused only when the total is strictly greater than the purchased sum.

**Conditions**

- If requested plus allocated exceeds purchased, report document, purchased, existing and requested quantities.

**Steps**

1. For the selected receipt or invoice and item sum quantities of other assets linked through that field excluding cancelled assets.
2. Compare their total plus requested quantity to the sum across all matching purchase child rows joined by parent.
3. Both empty sums become zero and equality passes.

**Refused when**

- If requested plus allocated exceeds purchased, report document, purchased, existing and requested quantities.

**Edge cases**

- Both sums default to zero when there are no matching rows, and equality passes.
- The purchased figure is the transaction quantity `qty`; no unit conversion factor is applied.
- The check runs on every validation, both draft save and submit, unless the asset is flagged as a split.
- Purchase return documents are separate documents and are not subtracted by these queries.

**Porting notes**

- No lock protects the aggregate.

**Evidence** [asset.py L600–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L600-L641) `Asset.validate_asset_qty_with_purchase_doc`; [asset.py L579–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L579-L580) `Asset.validate_linked_purchase_documents`

**Tests cited** `TestAsset.test_purchase_of_grouped_asset`, `TestAsset.test_manual_assets_use_remaining_purchase_row_quantities`, `TestAsset.test_manual_assets_use_remaining_purchase_row_quantities`

---

<a id="e-assets-007"></a>

### E-ASSETS-007 · Purchase association

`defaulting` · trigger `called-by:Asset.set_purchase_doc_row_item` · applies to Asset · confidence high

Skip existing and composite assets. Otherwise copy net into purchase amount even without a reference. Prefer receipt over invoice and write the chosen item row identifier into the corresponding purchase link detail if a document exists.

**Conditions**

- Skip existing and composite assets.
- Otherwise copy net into purchase amount even without a reference.
- Prefer receipt over invoice and write the chosen item row identifier into the corresponding purchase link detail if a document exists.

**Steps**

1. Skip existing and composite assets.
2. Otherwise copy net into purchase amount even without a reference.
3. Prefer receipt over invoice and write the chosen item row identifier into the corresponding purchase link detail if a document exists.

**Edge cases**

- Skip existing and composite assets.
- Otherwise copy net into purchase amount even without a reference.
- When no purchase row qualifies, the stored row identifier is overwritten with an empty value.
- A Composite Component is not excluded and follows the same steps.

**Evidence** [asset.py L314–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L314-L327) `Asset.set_purchase_doc_row_item`

**Tests cited** `TestAsset.test_purchase_row_is_preserved_when_saving_assets`

---

<a id="e-assets-008"></a>

### E-ASSETS-008 · Purchase row priority

`integration` · trigger `called-by:Asset.get_linked_item` · applies to Asset · confidence high

Among item code matches, retain a matching stored row immediately on an existing record or flagged split. Otherwise group asset quantities by matching detail links for document status below two excluding self, and keep rows whose quantity less that sum covers the request. Prefer the stored row then the first whose base net rate or valuation rate times conversion factor (default one) multiplied by asset quantity matches net amount after rounding both to net purchase precision. Otherwise use a sole candidate or leave unset.

**Conditions**

- Otherwise group asset quantities by matching detail links for document status below two excluding self, and keep rows whose quantity less that sum covers the request.
- Prefer the stored row then the first whose base net rate or valuation rate times conversion factor (default one) multiplied by asset quantity matches net amount after rounding both to net purchase precision.
- Otherwise use a sole candidate or leave unset.

**Steps**

1. Among item code matches, retain a matching stored row immediately on an existing record or flagged split.
2. Otherwise group asset quantities by matching detail links for document status below two excluding self, and keep rows whose quantity less that sum covers the request.
3. Prefer the stored row then the first whose base net rate or valuation rate times conversion factor (default one) multiplied by asset quantity matches net amount after rounding both to net purchase precision.
4. Otherwise use a sole candidate or leave unset.

**Edge cases**

- Otherwise group asset quantities by matching detail links for document status below two excluding self, and keep rows whose quantity less that sum covers the request.
- Otherwise use a sole candidate or leave unset.

**Evidence** [asset.py L329–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L329-L358) `Asset.get_linked_item`; [buying_controller.py L2203–2213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2213) `<module>`

**Tests cited** `TestAsset.test_purchase_row_is_preserved_when_saving_assets`, `TestAsset.test_manual_assets_use_remaining_purchase_row_quantities`, `TestAsset.test_assets_spanning_purchase_rows_can_be_saved_and_split`

---

<a id="e-assets-009"></a>

### E-ASSETS-009 · Purchase basis

`validation` · trigger `called-by:Asset.validate_asset_values` · applies to Asset · confidence high

Fill a missing category from the cached item. Composite assets alone can pass with zero net amount and this test does not reject negative values.

**Conditions**

- Composite assets alone can pass with zero net amount and this test does not reject negative values.
- A zero or missing numeric net amount on other types requires a purchase amount.

**Steps**

1. Fill a missing category from the cached item.
2. Composite assets alone can pass with zero net amount and this test does not reject negative values.

**Refused when**

- A zero or missing numeric net amount on other types requires a purchase amount.

**Edge cases**

- Fill a missing category from the cached item.
- Composite assets alone can pass with zero net amount and this test does not reject negative values.

**Evidence** [asset.py L518–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L518-L524) `Asset.validate_asset_values`

**Tests cited** `TestAsset.test_asset_category_is_fetched`, `TestAsset.test_net_purchase_amount_is_mandatory`

---

<a id="e-assets-010"></a>

### E-ASSETS-010 · Work in progress purchase

`validation` · trigger `called-by:Asset.validate_asset_values` · applies to Asset · confidence high

Apply these purchase checks only when the integer category switch is on. A receipt bypasses the invoice stock test.

**Conditions**

- Apply these purchase checks only when the integer category switch is on.
- Except for existing and composite assets, missing both references requires a receipt or invoice.
- With invoice alone and `update_stock` off require stock update on the invoice.

**Steps**

1. Apply these purchase checks only when the integer category switch is on.
2. A receipt bypasses the invoice stock test.

**Settings**

- Asset Category `enable_cwip_accounting` activates the checks.

**Refused when**

- Except for existing and composite assets, missing both references requires a receipt or invoice.
- With invoice alone and `update_stock` off require stock update on the invoice.

**Evidence** [asset.py L525–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L525-L548) `Asset.validate_asset_values`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`

**Tests cited** `TestAsset.test_pr_or_pi_mandatory_if_not_existing_asset`

---

<a id="e-assets-011"></a>

### E-ASSETS-011 · Depreciation eligibility

`validation` · trigger `called-by:Asset.validate_asset_values` · applies to Asset · confidence high

Stop here when calculation is off. Otherwise require books before later defaulting, reject the fully depreciated marker and require an in-use date. Existing assets skip purchase chronology and equality is allowed.

**Conditions**

- Stop here when calculation is off.
- Otherwise require books before later defaulting, reject the fully depreciated marker and require an in-use date.
- Existing assets skip purchase chronology and equality is allowed.
- No books requires depreciation details.
- A fully depreciated marker conflicts with calculation.
- A missing availability date requires one.
- For other types an availability date before purchase requires correction.

**Steps**

1. Stop here when calculation is off.
2. Otherwise require books before later defaulting, reject the fully depreciated marker and require an in-use date.
3. Existing assets skip purchase chronology and equality is allowed.

**Refused when**

- No books requires depreciation details.
- A fully depreciated marker conflicts with calculation.
- A missing availability date requires one.
- For other types an availability date before purchase requires correction.

**Edge cases**

- Otherwise require books before later defaulting, reject the fully depreciated marker and require an in-use date.
- Existing assets skip purchase chronology and equality is allowed.

**Evidence** [asset.py L549–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L549-L563) `Asset.validate_asset_values`

**Tests cited** `TestAsset.test_available_for_use_date_is_after_purchase_date`, `TestAsset.test_available_for_use_date_is_mandatory_if_calculate_depreciation_is_enabled`, `TestDepreciationBasics.test_finance_books_are_present_if_calculate_depreciation_is_enabled`

---

<a id="e-assets-012"></a>

### E-ASSETS-012 · Opening reset

`validation` · trigger `called-by:Asset.validate_opening_accumulated_depreciation` · applies to Asset · confidence high

Clear opening depreciation and opening count on all types except existing assets. For existing assets without automatic calculation allow an opening balance up to net purchase inclusive.

**Conditions**

- Clear opening depreciation and opening count on all types except existing assets.
- For existing assets without automatic calculation allow an opening balance up to net purchase inclusive.
- A higher balance in that case fails with the net amount as ceiling.

**Steps**

1. Clear opening depreciation and opening count on all types except existing assets.
2. For existing assets without automatic calculation allow an opening balance up to net purchase inclusive.

**Refused when**

- A higher balance in that case fails with the net amount as ceiling.

**Evidence** [asset.py L565–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L565-L576) `Asset.validate_opening_accumulated_depreciation`

**Tests cited** `TestAsset.test_opening_accumulated_depreciation_without_depreciation`

---

<a id="e-assets-013"></a>

### E-ASSETS-013 · Company and invoice eligibility

`validation` · trigger `called-by:Asset.validate_asset_and_reference` · applies to Asset · confidence high

Check company on invoice preferentially, otherwise receipt, skipping absent links. Existing assets may not reference an invoice.

**Conditions**

- Check company on invoice preferentially, otherwise receipt, skipping absent links.
- A different purchase company fails the company check.
- An invoice on an existing asset fails the reference check.

**Steps**

1. Check company on invoice preferentially, otherwise receipt, skipping absent links.
2. Existing assets may not reference an invoice.

**Refused when**

- A different purchase company fails the company check.
- An invoice on an existing asset fails the reference check.

**Edge cases**

- Check company on invoice preferentially, otherwise receipt, skipping absent links.

**Evidence** [asset.py L360–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L360-L373) `Asset.validate_asset_and_reference`

---

<a id="e-assets-014"></a>

### E-ASSETS-014 · Eligible item

`validation` · trigger `called-by:Asset.validate_item` · applies to Asset · confidence high

Read cached item flags in the following rejection order. Only enabled fixed asset items outside stock pass.

**Conditions**

- Read cached item flags in the following rejection order.
- Only enabled fixed asset items outside stock pass.
- An unknown item requires an existing item.
- A disabled item is unavailable.
- An item without fixed asset classification requires that classification.
- A stock item requires a nonstock replacement.

**Steps**

1. Read cached item flags in the following rejection order.
2. Only enabled fixed asset items outside stock pass.

**Refused when**

- An unknown item requires an existing item.
- A disabled item is unavailable.
- An item without fixed asset classification requires that classification.
- A stock item requires a nonstock replacement.

**Evidence** [asset.py L375–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L375-L386) `Asset.validate_item`

**Tests cited** `TestAsset.test_item_exists`, `TestAsset.test_validate_item`, `TestAsset.test_is_fixed_asset_set`

---

<a id="e-assets-015"></a>

### E-ASSETS-015 · Cost assignment

`validation` · trigger `called-by:Asset.validate_cost_center` · applies to Asset · confidence high

For an explicit cost center read company and group flag. Otherwise check only that the company has a cached depreciation center, without assigning it here.

**Conditions**

- Otherwise check only that the company has a cached depreciation center, without assigning it here.
- A foreign company center fails ownership validation.
- A group center cannot take transactions.
- When both centers are absent require an asset or company center.

**Steps**

1. For an explicit cost center read company and group flag.
2. Otherwise check only that the company has a cached depreciation center, without assigning it here.

**Settings**

- Company `depreciation_cost_center` allows an empty asset center.

**Refused when**

- A foreign company center fails ownership validation.
- A group center cannot take transactions.
- When both centers are absent require an asset or company center.

**Edge cases**

- Otherwise check only that the company has a cached depreciation center, without assigning it here.

**Evidence** [asset.py L388–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L388-L415) `Asset.validate_cost_center`

**Tests cited** `TestDepreciationBasics.test_asset_cost_center`

---

<a id="e-assets-016"></a>

### E-ASSETS-016 · Missing ownership and books

`defaulting` · trigger `validate and called-by:BuyingController.make_asset` · applies to Asset · confidence high

The method first fills an empty `asset_category` from the cached Item. If the asset has an item and no finance book rows, it copies the category's depreciation terms into `finance_books`, using `net_purchase_amount` and `available_for_use_date`; this happens whether or not depreciation is calculated. Before copying, it checks that the user may see the category, but only when the caller asks for the check and the document does not ignore permissions. Finally, if `asset_owner` is Company and `asset_owner_company` is empty, the asset's own company is used.

**Conditions**

- The asset's own validation asks for the category access check.
- The automatic creation from a purchase document calls the method without asking for the check.

**Steps**

1. Fill the category from the item when it is missing.
2. When `item_code` is set and there are no rows, optionally check category access and then add the category's finance books.
3. Default the owner company for company-owned assets.

**Refused when**

- When the check applies and the user has no visible category of that name, the operation is refused with a category permission message.
- A calculating asset that has no finance book rows is refused by the depreciation checks, with a request to enter depreciation details, before this defaulting runs.

**Edge cases**

- Rows that already exist are never replaced or merged.
- The automatically created asset is written with a single-row database insert, so finance book rows appended by this call are not saved with it.
- Because the depreciation checks require finance books before this step runs, a calculating asset submitted to the server without rows is refused before the rows could be defaulted.

**Open questions**

- The statement that child rows are not saved relies on `db_insert` writing only the parent row, which was not traced into the framework here.

**Evidence** [asset.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L430-L445) `Asset.set_missing_values`; [asset.py L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L139-L139) `Asset.validate`; [buying_controller.py L2046–2049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2046-L2049) `BuyingController.make_asset`; [asset.py L549–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L549-L553) `Asset.validate_asset_values`; [asset.py L1453–1459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1453-L1459) `check_asset_category_access`

**Tests cited** `TestAsset.test_asset_category_with_other_company_accounts_is_usable`

---

<a id="e-assets-017"></a>

### E-ASSETS-017 · Single asset cost

`validation` · trigger `called-by:Asset.validate_gross_and_purchase_amount` · applies to Asset · confidence high

Unless the asset type is Existing Asset, a non-zero `net_purchase_amount` must be exactly equal to `purchase_amount`; no rounding or tolerance is applied. For types other than Existing Asset and Composite Asset, the earlier row selection step has already copied the net amount into `purchase_amount`, so in practice the refusal can only fire for Composite Assets, whose `purchase_amount` is not overwritten.

**Conditions**

- Existing assets skip this comparison.
- For others compare truthy net amount directly to purchase amount without another rounding step.
- Different amounts require a single asset purchase basis.

**Steps**

1. Existing assets skip this comparison.
2. For others compare truthy net amount directly to purchase amount without another rounding step.

**Refused when**

- When the two amounts differ, the save is refused and the user is told that the net amount must equal the purchase amount of one asset and that the cost of several assets must not be booked on one.

**Edge cases**

- A zero or missing net amount is not compared.

**Evidence** [asset.py L643–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L643-L653) `Asset.validate_gross_and_purchase_amount`; [asset.py L315–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L315-L318) `Asset.set_purchase_doc_row_item`

---

<a id="e-assets-018"></a>

### E-ASSETS-018 · Multiple books

`validation` · trigger `called-by:Asset.validate_finance_books` · applies to Asset · confidence high

Skip when depreciation is disabled or exactly one row exists. Otherwise check duplicate names before blank names per row. An empty list alone causes no iteration.

**Conditions**

- Skip when depreciation is disabled or exactly one row exists.
- Otherwise check duplicate names before blank names per row.
- Repeated book identifiers require another book.
- A blank identifier among multiple rows requires a name.

**Steps**

1. Skip when depreciation is disabled or exactly one row exists.
2. Otherwise check duplicate names before blank names per row.
3. An empty list alone causes no iteration.

**Refused when**

- Repeated book identifiers require another book.
- A blank identifier among multiple rows requires a name.

**Edge cases**

- Skip when depreciation is disabled or exactly one row exists.
- Otherwise check duplicate names before blank names per row.
- An empty list alone causes no iteration.

**Evidence** [asset.py L447–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L447-L466) `Asset.validate_finance_books`

---

<a id="e-assets-019"></a>

### E-ASSETS-019 · Salvage synchronization

`calculation` · trigger `called-by:Asset.sync_salvage_values` · applies to Asset · confidence high

Skip splits with a source, disabled calculation and zero net cost. Match prior rows by name, comparing numeric values against zero for new rows. If both salvage inputs changed leave both intact. Compute implied value at net amount precision. If only value changed and differs at that precision, set percentage at row percentage precision. Otherwise update value when percentage changed or net amount changed with nonzero percentage.

**Conditions**

- The asset is not a split, `calculate_depreciation` is on and `net_purchase_amount` is not zero.
- The step runs in validation, after the finance book uniqueness check.

**Steps**

1. Skip splits with a source, disabled calculation and zero net cost.
2. Match prior rows by name, comparing numeric values against zero for new rows.
3. If both salvage inputs changed leave both intact.
4. Compute implied value at net amount precision.
5. If only value changed and differs at that precision, set percentage at row percentage precision.
6. Otherwise update value when percentage changed or net amount changed with nonzero percentage.

**Edge cases**

- Skip splits with a source, disabled calculation and zero net cost.
- Match prior rows by name, comparing numeric values against zero for new rows.
- Otherwise update value when percentage changed or net amount changed with nonzero percentage.
- For a new document the net purchase amount always counts as changed, so a row with a non-zero salvage percentage that did not itself change both inputs gets its expected value recalculated from the percentage.
- A new row is compared against zero for both salvage inputs.

**Formula**

Value = round(net × (percentage / 100)). Percentage = round(value × 100 / net)

**Evidence** [asset.py L468–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L468-L496) `Asset.sync_salvage_values`; [asset.py L1907–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1907-L1909) `_has_changed`; [document.py L954–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L961) `Document.has_value_changed`

**Tests cited** `TestAsset.test_salvage_percentage_and_value_stay_in_step`, `TestAsset.test_salvage_percentage_and_value_stay_in_step`

---

<a id="e-assets-020"></a>

### E-ASSETS-020 · Create or refresh draft depreciation schedules

`automation` · trigger `on_update` · applies to Asset · confidence high

Every time the asset's on_update event runs (first insert, later draft saves, and also submission, before the submit handler), the asset first re-initialises its carrying value and rates. Then, unless it was split from another asset or does not calculate depreciation, it handles each finance book in turn: an empty `rate_of_depreciation` is computed in validation mode, and the draft Asset Depreciation Schedule of that book is looked up. A missing draft is created, filled and saved; an existing draft is evaluated for regeneration. A message with links to all visited schedules (including unchanged ones) is shown, after which the salvage floor check and the booked-depreciation count run.

**Conditions**

- The schedule part is skipped when `split_from` is set or `calculate_depreciation` is off.
- The draft lookup matches the asset, status Draft, the book (or an empty book) and a document status below cancelled, taking one record.

**Steps**

1. Initialise carrying value and rates.
2. For each book, fill a missing rate, then create or re-evaluate the draft schedule.
3. Show the schedule links when at least one schedule was visited.
4. Check the expected value after useful life, then set the booked counts.

**Edge cases**

- Submission regenerates non-manual draft schedules once more just before they are activated.

**Evidence** [asset.py L255–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L258) `Asset.on_update`; [asset.py L152–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L152-L176) `Asset.create_asset_depreciation_schedule`; [asset.py L246–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L246-L253) `Asset.show_schedule_creation_message`; [document.py L1795–1801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1801) `Document.run_post_save_methods`; [asset_depreciation_schedule.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L383-L403) `get_asset_depr_schedule_name`

**Tests cited** `TestDepreciationBasics.test_make_depr_schedule`

---

<a id="e-assets-021"></a>

### E-ASSETS-021 · Preserve manual edits

`state` · trigger `called-by:Asset.evaluate_and_recreate_depreciation_schedule` · applies to Asset · confidence high

An existing draft schedule is regenerated and saved when it has no rows or when the finance book's method is not Manual. A populated Manual draft is regenerated only if `net_purchase_amount`, `opening_accumulated_depreciation` or `opening_number_of_booked_depreciations` differ between asset and schedule, or if the book's method, total number of depreciations, frequency, expected value after useful life, or parsed `depreciation_start_date` (compared with the first scheduled date) differs from the schedule. Otherwise the draft, with its hand-entered rows, is left untouched.

**Conditions**

- Recreate and save an existing draft when it has no rows or the method is not Manual.
- For populated manual drafts regenerate only on differences in net amount, opening balance or count, method, total count, frequency, first scheduled date versus parsed start, or expected residual.

**Edge cases**

- Changes to `additional_asset_cost`, the rate of depreciation, daily pro-rata or shift settings are not compared, so a populated Manual draft is kept when only those change.
- A draft schedule with no rows is always regenerated.

**Evidence** [asset.py L178–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L178-L187) `Asset.evaluate_and_recreate_depreciation_schedule`; [asset.py L189–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L189-L196) `Asset.has_asset_details_changed`; [asset.py L198–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L198-L211) `Asset.has_depreciation_settings_changed`; [asset.py L213–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L213-L226) `Asset.should_regenerate_depreciation_schedule`; [asset.py L232–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L232-L237) `Asset.set_depr_rate_and_value_after_depreciation`

**Tests cited** `TestAssetDepreciationSchedule.test_manual_schedule_rows_are_validated`

---

<a id="e-assets-022"></a>

### E-ASSETS-022 · Initial carrying value

`calculation` · trigger `called-by:Asset.create_asset_depreciation_schedule` · applies to Asset · confidence high

Unless the asset was split from another, the asset writes `value_after_depreciation` directly to the database as net purchase amount minus opening accumulated depreciation plus additional asset cost, without changing the modification time. When depreciation is calculated, it then processes the rates of every finance book and writes the same value into every finance book row. When depreciation is not calculated, it empties the finance book list in memory.

**Conditions**

- `split_from` is empty.
- The step runs from on_update, on every draft save and on submission.

**Steps**

1. Leave splits with a source untouched.
2. Otherwise persist the header without modifying its timestamp.
3. If calculating depreciation set rates then persist the same value on every book.
4. Otherwise clear the in-memory books.

**Edge cases**

- Every book is reset to the same header value, with no deduction of anything other than the opening depreciation.
- The list is emptied only in memory; this step issues no delete for rows already written by the current save.
- The book rows are written with the default database update, which also sets their modification stamp.

**Formula**

Carrying amount = numeric net cost − numeric opening depreciation + numeric additional cost

**Evidence** [asset.py L228–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L244) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestAsset.test_value_after_depreciation_is_stored_for_draft`, `TestAsset.test_value_after_depreciation_is_stored_for_draft`

---

<a id="e-assets-023"></a>

### E-ASSETS-023 · Rate processing per finance book

`state` · trigger `called-by:Asset.set_depreciation_rate` · applies to Asset · confidence high

For each finance book, the asset first validates the row. If the stored Written Down Value rate was derived from the previous values rather than typed, it is derived again from the new values and written to the database. A rate counts as derived and unchanged only when a previous row of the same name exists, the method is Written Down Value, the expected value after useful life is not zero, the entered flag is off, the old and new rates are equal at the rate field's precision, and the previous row is not classified as entered when judged with the previous document. The flag `is_rate_of_depreciation_entered` is then written, both writes leaving the modification time unchanged, and the rate returned in validation mode is assigned to the row in memory.

**Conditions**

- `calculate_depreciation` is on and the asset is not a split.
- The step runs from on_update, so the row checks it calls are applied on draft save and submission, not in the validate event.

**Steps**

1. Validate each book first.
2. Rewrite its rate to the new initial rate only with a previous same-name row, current Written Down Value, nonzero salvage, entered flag off, equal old and new rates at row precision and previous rate classified as derived using previous inputs.
3. Persist entered classification next, suppressing modified timestamps on both writes.
4. Assign the validation-mode rate in memory.

**Edge cases**

- For Straight Line and Manual books the rate function returns nothing, so the in-memory rate becomes empty.
- For Double Declining Balance the in-memory rate is always the computed one, and this step does not write it to the database.
- A new document has no previous row, so no rate is re-derived.

**Evidence** [asset.py L686–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L686-L698) `Asset.set_depreciation_rate`; [asset.py L1192–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1192-L1205) `Asset.is_derived_rate_unchanged`; [asset.py L239–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L242) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L1187–1190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1187-L1190) `Asset.get_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestAsset.test_written_down_value_rate_follows_a_changed_salvage_value`, `TestAsset.test_written_down_value_rate_follows_a_changed_net_purchase_amount`, `TestAsset.test_typed_rate_saved_before_the_entered_flag_existed_is_kept`, `TestAsset.test_rate_entered_with_a_changed_salvage_value_is_kept`, `TestAsset.test_derived_rate_of_existing_asset_is_kept_on_save`, `TestAsset.test_written_down_value_rate_follows_a_changed_salvage_value`

---

<a id="e-assets-024"></a>

### E-ASSETS-024 · Entered rate classification

`calculation` · trigger `called-by:Asset.set_depreciation_rate, Asset.is_derived_rate_unchanged and is_depreciation_rate_entered (rescheduling)` · applies to Asset · confidence high

Only a nonzero Written Down Value rate can be entered. Treat it as entered without salvage, otherwise compare to the initial rate at Asset Finance Book rate precision. Compute initial rate using only method, residual, count and frequency as book inputs.

**Conditions**

- Only a nonzero Written Down Value rate can be entered.
- Treat it as entered without salvage, otherwise compare to the initial rate at Asset Finance Book rate precision.
- Compute initial rate using only method, residual, count and frequency as book inputs.

**Steps**

1. Only a nonzero Written Down Value rate can be entered.
2. Treat it as entered without salvage, otherwise compare to the initial rate at Asset Finance Book rate precision.
3. Compute initial rate using only method, residual, count and frequency as book inputs.

**Edge cases**

- Treat it as entered without salvage, otherwise compare to the initial rate at Asset Finance Book rate precision.

**Formula**

Entered with salvage = rounded supplied rate differs from rounded initial rate

**Evidence** [asset.py L1207–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1207-L1218) `Asset.is_entered_depreciation_rate`; [asset.py L1220–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1220-L1227) `Asset.get_initial_depreciation_rate`; [asset_depreciation_schedule.py L287–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L287-L293) `is_depreciation_rate_entered`

**Tests cited** `TestAsset.test_typed_rate_saved_before_the_entered_flag_existed_is_kept`, `TestAsset.test_written_down_value_rate_is_kept_when_salvage_value_is_cleared`, `TestAsset.test_typed_rate_saved_before_the_entered_flag_existed_is_kept`, `TestAsset.test_rate_entered_with_a_changed_salvage_value_is_kept`, `TestAsset.test_written_down_value_rate_is_kept_when_salvage_value_is_cleared`

---

<a id="e-assets-025"></a>

### E-ASSETS-025 · Book initialization

`validation` · trigger `called-by:Asset.validate_asset_finance_books` · applies to Asset · confidence high

Round expected residual to net amount precision and default a missing start to the last day of the availability month. Check start, count, frequency and written down rate in order. Clear both opening figures unless existing, in which case validate them. Finally check first period length.

**Conditions**

- Clear both opening figures unless existing, in which case validate them.
- Negative rounded residual requires a nonnegative value.
- Residual reaching or exceeding numeric net cost must be reduced.
- The check is reached only from rate processing in on_update (draft save and submission), when `calculate_depreciation` is on and the asset is not a split.

**Steps**

1. Round expected residual to net amount precision and default a missing start to the last day of the availability month.
2. Check start, count, frequency and written down rate in order.
3. Clear both opening figures unless existing, in which case validate them.
4. Finally check first period length.

**Refused when**

- Negative rounded residual requires a nonnegative value.
- Residual reaching or exceeding numeric net cost must be reduced.

**Edge cases**

- These changes to the row and to the header opening figures are made in memory after the current save has been written; this step does not itself write them to the database.

**Evidence** [asset.py L700–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L700-L726) `Asset.validate_asset_finance_books`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_expected_value_after_useful_life_greater_than_purchase_amount`

---

<a id="e-assets-026"></a>

### E-ASSETS-026 · First interval bound

`validation` · trigger `called-by:Asset.validate_first_depreciation_period` · applies to Asset · confidence high

Skip without availability or with nonzero integer opening count. Subtract the integer frequency in months from posting start, restoring month end if start is month end. Availability may equal this boundary.

**Conditions**

- Skip without availability or with nonzero integer opening count.
- Subtract the integer frequency in months from posting start, restoring month end if start is month end.
- Earlier availability fails because the first interval exceeds one period.
- The check is reached only from rate processing in on_update (draft save and submission), when `calculate_depreciation` is on and the asset is not a split.

**Steps**

1. Skip without availability or with nonzero integer opening count.
2. Subtract the integer frequency in months from posting start, restoring month end if start is month end.
3. Availability may equal this boundary.

**Refused when**

- Earlier availability fails because the first interval exceeds one period.

**Edge cases**

- Skip without availability or with nonzero integer opening count.

**Evidence** [asset.py L728–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L728-L743) `Asset.validate_first_depreciation_period`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_depreciation_start_date_against_available_for_use_date`

---

<a id="e-assets-027"></a>

### E-ASSETS-027 · Written down inputs

`validation` · trigger `called-by:Asset.validate_written_down_value_rate` · applies to Asset · confidence high

For Written Down Value at least one of numeric rate and residual must be nonzero. Other methods bypass this test.

**Conditions**

- For Written Down Value at least one of numeric rate and residual must be nonzero.
- If both are zero require either a rate or an expected residual.
- The check is reached only from rate processing in on_update (draft save and submission), when `calculate_depreciation` is on and the asset is not a split.

**Steps**

1. For Written Down Value at least one of numeric rate and residual must be nonzero.
2. Other methods bypass this test.

**Refused when**

- If both are zero require either a rate or an expected residual.

**Evidence** [asset.py L745–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L745-L755) `Asset.validate_written_down_value_rate`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestAssetDepreciationSchedule.test_wdv_requires_rate_or_salvage_value`

---

<a id="e-assets-028"></a>

### E-ASSETS-028 · Existing opening limits

`validation` · trigger `called-by:Asset.validate_opening_depreciation_values` · applies to Asset · confidence high

Round residual then net less residual to net amount precision. Compare opening balance with that ceiling. A truthy opening must carry a count, otherwise clear count. Compare numeric life count against integer opening count.

**Conditions**

- Compare opening balance with that ceiling.
- A truthy opening must carry a count, otherwise clear count.
- Excess opening depreciation reports the book ceiling.
- Opening depreciation without count requires booked periods.
- Total periods at or below opening count require a longer schedule.
- The check is reached only from rate processing in on_update (draft save and submission), when `calculate_depreciation` is on and the asset is not a split.

**Steps**

1. Round residual then net less residual to net amount precision.
2. Compare opening balance with that ceiling.
3. A truthy opening must carry a count, otherwise clear count.
4. Compare numeric life count against integer opening count.

**Refused when**

- Excess opening depreciation reports the book ceiling.
- Opening depreciation without count requires booked periods.
- Total periods at or below opening count require a longer schedule.

**Edge cases**

- A truthy opening must carry a count, otherwise clear count.

**Evidence** [asset.py L757–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L757-L784) `Asset.validate_opening_depreciation_values`; [asset.py L720–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L720-L724) `Asset.validate_asset_finance_books`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_opening_accumulated_depreciation`, `TestDepreciationBasics.test_opening_booked_depreciations`

---

<a id="e-assets-029"></a>

### E-ASSETS-029 · Positive periods

`validation` · trigger `called-by:Asset.validate_total_number_of_depreciations_and_frequency` · applies to Asset · confidence high

Check the raw period count then frequency for each book. Both must be strictly positive.

**Conditions**

- Check the raw period count then frequency for each book.
- Both must be strictly positive.
- Nonpositive count requires more periods.
- Nonpositive frequency requires a positive interval.
- The check is reached only from rate processing in on_update (draft save and submission), when `calculate_depreciation` is on and the asset is not a split.

**Steps**

1. Check the raw period count then frequency for each book.
2. Both must be strictly positive.

**Refused when**

- Nonpositive count requires more periods.
- Nonpositive frequency requires a positive interval.

**Evidence** [asset.py L786–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L786-L793) `Asset.validate_total_number_of_depreciations_and_frequency`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_number_of_depreciations`

---

<a id="e-assets-030"></a>

### E-ASSETS-030 · Start bounds

`validation` · trigger `called-by:Asset.validate_depreciation_start_date` · applies to Asset · confidence high

Compare parsed start against purchase then availability. Equality with either date passes that bound.

**Conditions**

- Equality with either date passes that bound.
- Start before purchase requires a later posting.
- Start before availability requires a later posting.
- No start requires a depreciation date.
- The check is reached only from rate processing in on_update (draft save and submission), when `calculate_depreciation` is on and the asset is not a split.

**Steps**

1. Compare parsed start against purchase then availability.
2. Equality with either date passes that bound.

**Refused when**

- Start before purchase requires a later posting.
- Start before availability requires a later posting.
- No start requires a depreciation date.

**Edge cases**

- An empty start date is filled with a month end before this check, so the missing-date refusal is not normally reachable.

**Evidence** [asset.py L795–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L795-L812) `Asset.validate_depreciation_start_date`; [asset.py L714–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L714-L716) `Asset.validate_asset_finance_books`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_depreciation_start_date_is_before_purchase_date`, `TestDepreciationBasics.test_depreciation_start_date_against_available_for_use_date`

---

<a id="e-assets-031"></a>

### E-ASSETS-031 · Booked count

`calculation` · trigger `on_update and called-by:journal entry depreciation posting and depreciation.py` · applies to Asset · confidence high

For each finance book, the booked count `total_number_of_booked_depreciations` is written as the asset's opening number of booked depreciations plus one for every row of the book's Active depreciation schedule that has a journal entry. When the book has no Active schedule (as on a draft), the opening number alone is written.

**Conditions**

- Persist each book count from opening count plus one for every active schedule row with a journal link.
- Without a schedule retain only opening count.

**Steps**

1. Persist each book count from opening count plus one for every active schedule row with a journal link.
2. Without a schedule retain only opening count.

**Formula**

Booked = opening count + linked row count

**Evidence** [asset.py L814–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L814-L823) `Asset.set_total_booked_depreciations`; [journal_entry.py L436–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L436-L439) `JournalEntry.update_asset_on_depreciation`; [asset.py L255–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L258) `Asset.on_update`; [depreciation.py L528–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L528-L528) `reset_depreciation_schedule`

**Tests cited** `TestAssetDepreciationSchedule.test_update_total_number_of_booked_depreciations`

---

<a id="e-assets-032"></a>

### E-ASSETS-032 · Draft residual floor

`validation` · trigger `called-by:Asset.validate_expected_value_after_useful_life` · applies to Asset · confidence high

For each book with draft rows take maximum accumulated amount. Skip zero maxima. Round net less that maximum to net amount precision and assign this in memory when expected residual is falsy. Larger residuals are accepted.

**Conditions**

- For each book with draft rows take maximum accumulated amount.
- Skip zero maxima.
- Round net less that maximum to net amount precision and assign this in memory when expected residual is falsy.
- A nonzero residual below that result requires at least the computed minimum.
- The check runs from on_update, after the draft schedules were created or refreshed.

**Steps**

1. For each book with draft rows take maximum accumulated amount.
2. Skip zero maxima.
3. Round net less that maximum to net amount precision and assign this in memory when expected residual is falsy.
4. Larger residuals are accepted.

**Refused when**

- A nonzero residual below that result requires at least the computed minimum.

**Edge cases**

- Skip zero maxima.
- The filled-in expected value is assigned after the rows were written and is not saved by this step.
- An asset without draft schedules, such as a split, is not checked.

**Evidence** [asset.py L825–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L825-L851) `Asset.validate_expected_value_after_useful_life`; [asset.py L255–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L257) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_asset_expected_value_after_useful_life`, `TestDepreciationBasics.test_asset_expected_value_after_useful_life`

---

<a id="e-assets-033"></a>

### E-ASSETS-033 · Composite submission

`validation` · trigger `before_submit` · applies to Asset · confidence high

Before a Composite Asset is submitted, there must be a submitted Asset Capitalization whose target is this asset. A split asset is also accepted when the asset it was split from has such a capitalization. The capitalization lookup itself requires read permission on the asset it is asked about.

**Conditions**

- Only composite assets need submitted capitalization.
- A split can rely on an active capitalization of its source if none targets itself.
- With neither qualifying target require capitalization before submission.

**Steps**

1. Only composite assets need submitted capitalization.
2. A split can rely on an active capitalization of its source if none targets itself.

**Refused when**

- When neither the asset nor its split source has a submitted capitalization, submission is refused and the user is told to capitalize the asset first.
- When the user lacks read permission on the asset being looked up, the lookup refuses with a permission error.

**Evidence** [asset.py L260–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L260-L264) `Asset.before_submit`; [asset.py L1619–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1619-L1625) `has_active_capitalization`

**Tests cited** `TestDepreciationBasics.test_split_asset_created_via_capitalization`, `TestDepreciationBasics.test_split_asset_created_via_capitalization`

---

<a id="e-assets-034"></a>

### E-ASSETS-034 · Submit asset

`state` · trigger `on_submit` · applies to Asset · confidence high

On submission the asset checks the in-use dates, creates and submits its receipt movement and reloads itself. It then posts the capital ledger entries only if `booked_fixed_asset` is not set, the type is not Composite Component and the eligibility test passes. If depreciation is calculated and the asset is not a split, the Draft schedule of each finance book is submitted (books without a draft are skipped). Finally the status is recomputed and written, and an activity record saying the asset was submitted is added.

**Conditions**

- Validation and the pre-submit check have passed, and the on_update handler, which refreshes the draft schedules, has already run.

**Steps**

1. Check in-use dates.
2. Create the receipt movement and reload.
3. Post ledger entries when eligible.
4. Activate draft schedules.
5. Set the status and log the submission.

**Evidence** [asset.py L266–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L266-L279) `Asset.on_submit`; [asset_depreciation_schedule.py L223–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L223-L230) `convert_draft_asset_depr_schedules_into_active`; [document.py L1797–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1797-L1799) `Document.run_post_save_methods`; [asset_activity.py L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L27-L36) `add_asset_activity`

**Tests cited** `TestAsset.test_purchase_asset`, `TestAsset.test_accounts_user_can_submit_and_cancel_asset_with_receipt_movement`, `TestAsset.test_purchase_asset`, `TestAsset.test_cwip_accounting`

---

<a id="e-assets-035"></a>

### E-ASSETS-035 · Submission dates

`validation` · trigger `called-by:Asset.validate_in_use_date` · applies to Asset · confidence high

Composite components alone may lack availability. Independently compare every book start date to parsed availability, allowing equality.

**Conditions**

- Missing required availability blocks submission.
- An earlier book posting requires a date on or after availability.

**Steps**

1. Composite components alone may lack availability.
2. Independently compare every book start date to parsed availability, allowing equality.

**Refused when**

- Missing required availability blocks submission.
- An earlier book posting requires a date on or after availability.

**Edge cases**

- The comparison loop runs for every finance book present, even when depreciation is not calculated.
- For a Composite Component without an availability date, the date parser returns the current date for the empty value, so book start dates earlier than today are refused.

**Evidence** [asset.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L417-L428) `Asset.validate_in_use_date`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

---

<a id="e-assets-036"></a>

### E-ASSETS-036 · Initial receipt

`automation` · trigger `called-by:Asset.make_asset_movement` · applies to Asset · confidence high

Insert a Receipt movement ignoring permissions and submit it with asset identifier, label, destination location, receiving custodian and company. Reference receipt preferentially, else invoice. Use linked posting date and time if available, otherwise purchase date with invoice type and no reference name.

**Conditions**

- Insert a Receipt movement ignoring permissions and submit it with asset identifier, label, destination location, receiving custodian and company.
- Use linked posting date and time if available, otherwise purchase date with invoice type and no reference name.

**Steps**

1. Insert a Receipt movement ignoring permissions and submit it with asset identifier, label, destination location, receiving custodian and company.
2. Reference receipt preferentially, else invoice.
3. Use linked posting date and time if available, otherwise purchase date with invoice type and no reference name.

**Edge cases**

- Use linked posting date and time if available, otherwise purchase date with invoice type and no reference name.

**Evidence** [asset.py L655–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L655-L684) `Asset.make_asset_movement`

**Tests cited** `TestAsset.test_accounts_user_can_submit_and_cancel_asset_with_receipt_movement`

---

<a id="e-assets-037"></a>

### E-ASSETS-037 · Cancel asset

`state` · trigger `on_cancel` · applies to Asset · confidence high

Cancelling an asset first checks that its status allows it. It then cancels the asset's movements, reloads, cancels its depreciation journals and the Active depreciation schedule of each book, sets the status (which becomes Cancelled) and cancels the submitted capitalizations that target it. Links from ledger entries and stock ledger entries do not block the cancellation, nor do capitalization links when a capitalization initiated it. Unless the asset is a Composite Component, all uncancelled general ledger rows of this Asset voucher are reversed and `booked_fixed_asset` is cleared. An activity record is added.

**Conditions**

- Ignore ledger and stock ledger links, also capitalization links when cancellation came from one.
- Except for composite components reverse this Asset voucher and clear its fixed asset booking flag.

**Steps**

1. Validate status then cancel movements, reload, cancel depreciation entries and schedules, set status and cancel targeting capitalizations.
2. Ignore ledger and stock ledger links, also capitalization links when cancellation came from one.
3. Except for composite components reverse this Asset voucher and clear its fixed asset booking flag.
4. Log cancellation.

**Edge cases**

- When the asset posted nothing, the reversal finds no rows and does nothing.
- With the immutable ledger enabled, the original rows stay active and the reversing rows are dated on the cancellation day; otherwise the originals are marked cancelled and the reversals are stored as cancelled rows.
- Draft schedules are not cancelled by this step.

**Porting notes**

- The original ledger rows are selected with a row lock. Period closing, freezing date and accounting period checks of the general ledger can refuse the reversal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | accounts credited by the original asset posting | accounts debited by the original asset posting | the original company and account currency amounts, swapped | this is the reversal |

**Evidence** [asset.py L281–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L281-L295) `Asset.on_cancel`; [general_ledger.py L744–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L744-L775) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [asset_depreciation_schedule.py L233–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L233-L240) `cancel_asset_depr_schedules`

**Tests cited** `TestAsset.test_accounts_user_can_submit_and_cancel_asset_with_receipt_movement`

---

<a id="e-assets-038"></a>

### E-ASSETS-038 · Cancellation states

`validation` · trigger `called-by:Asset.validate_cancellation` · applies to Asset · confidence high

Only Submitted, Partially Depreciated and Fully Depreciated pass the status gate. Maintenance and repair receive a separate failure.

**Conditions**

- Only Submitted, Partially Depreciated and Fully Depreciated pass the status gate.
- In Maintenance or Out of Order requires completing outstanding work.
- Any other disallowed state blocks cancellation with that state.

**Steps**

1. Only Submitted, Partially Depreciated and Fully Depreciated pass the status gate.
2. Maintenance and repair receive a separate failure.

**Refused when**

- In Maintenance or Out of Order requires completing outstanding work.
- Any other disallowed state blocks cancellation with that state.

**Evidence** [asset.py L853–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L853-L861) `Asset.validate_cancellation`

---

<a id="e-assets-039"></a>

### E-ASSETS-039 · Dependent cancellation

`automation` · trigger `called-by:Asset.cancel_asset_capitalizations` · applies to Asset · confidence high

Cancel every submitted capitalization targeting this asset except the initiating capitalization. Movement cancellation selects submitted parents joined to this asset through child rows, cancelling entire movements and bypassing permissions only for Receipts containing just this asset.

**Conditions**

- Cancel every submitted capitalization targeting this asset except the initiating capitalization.
- Movement cancellation selects submitted parents joined to this asset through child rows, cancelling entire movements and bypassing permissions only for Receipts containing just this asset.

**Steps**

1. Cancel every submitted capitalization targeting this asset except the initiating capitalization.
2. Movement cancellation selects submitted parents joined to this asset through child rows, cancelling entire movements and bypassing permissions only for Receipts containing just this asset.

**Evidence** [asset.py L863–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L863-L870) `Asset.cancel_asset_capitalizations`; [asset.py L872–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L872-L886) `Asset.cancel_movement_entries`

**Tests cited** `TestAssetCapitalization.test_capitalization_and_submitted_target_asset_are_cancelled_together`, `TestAsset.test_accounts_user_can_submit_and_cancel_asset_with_receipt_movement`

---

<a id="e-assets-040"></a>

### E-ASSETS-040 · Cancel depreciation

`automation` · trigger `called-by:Asset.delete_depreciation_entries` · applies to Asset · confidence high

When depreciation is calculated, cancellation cancels every journal entry linked from the rows of each book's Active schedule. Otherwise it reads the manual depreciation ledger rows of this asset, cancels the journal entry named by each row, and writes `value_after_depreciation` back as net purchase amount minus opening accumulated depreciation, leaving out any additional asset cost.

**Conditions**

- When calculation is enabled cancel every linked journal in each active book schedule, skipping empty schedules and unlinked terms.
- Otherwise cancel all manual depreciation vouchers as journals and persist net less opening depreciation without additional cost.

**Steps**

1. When calculation is enabled cancel every linked journal in each active book schedule, skipping empty schedules and unlinked terms.
2. Otherwise cancel all manual depreciation vouchers as journals and persist net less opening depreciation without additional cost.

**Edge cases**

- Books without an Active schedule and schedule rows without a journal are skipped.
- The manual lookup returns one record per ledger row and does not remove duplicate voucher numbers, so one journal with two expense debits against the asset would be cancelled twice; the code has no guard for this.
- The value write-back happens only in the branch without calculation.

**Evidence** [asset.py L888–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L888-L905) `Asset.delete_depreciation_entries`; [asset.py L1023–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1023-L1039) `Asset.get_manual_depreciation_entries`

**Tests cited** `TestDepreciationBasics.test_depreciation_entry_cancellation`

---

<a id="e-assets-041"></a>

### E-ASSETS-041 · Activity log and draft schedule clean-up on create and delete

`state` · trigger `after_insert, on_trash, after_delete` · applies to Asset · confidence high

After an asset is inserted, an activity record saying it was created is added. When an asset is deleted, the inherited transaction clean-up runs first and then every draft Asset Depreciation Schedule of the asset is deleted, because its link would otherwise block the deletion. After the deletion, all Asset Activity records of the asset are removed from the database.

**Conditions**

- Only schedules with document status zero (draft) are deleted.

**Steps**

1. Log insertion.
2. During trash run inherited cleanup then delete each draft schedule by asset.
3. After deletion remove all activity records for the asset.

**Evidence** [asset.py L297–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L297-L298) `Asset.after_insert`; [asset.py L300–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L300-L302) `Asset.on_trash`; [asset.py L304–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L304-L305) `Asset.after_delete`; [asset.py L307–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L307-L312) `Asset.delete_draft_depreciation_schedules`

**Tests cited** `TestAssetActivity.test_deleting_draft_asset_removes_its_activity_and_schedule`

---

<a id="e-assets-042"></a>

### E-ASSETS-042 · Maintenance precedence

`state` · trigger `called-by:Asset.set_status` · applies to Asset · confidence high

When a caller passes a status, that status is written unchanged. Otherwise the base status is computed and overlaid: a submitted asset without a disposal date that has an Asset Repair still Pending and not cancelled becomes Out of Order, even if fully depreciated. Failing that, a submitted, not disposed asset with `maintenance_required` and a draft maintenance log that is Planned or Overdue and due today or earlier becomes In Maintenance, unless the base status is Fully Depreciated. The status is written directly to the database.

**Conditions**

- Otherwise compute base status.
- For submitted assets without disposal a Pending repair below cancelled document status overrides even full depreciation with Out of Order.
- Otherwise maintenance required and any draft Planned or Overdue log due through today give In Maintenance unless fully depreciated.
- Keep base status otherwise.

**Steps**

1. Persist an explicit truthy status unchanged.
2. Otherwise compute base status.
3. For submitted assets without disposal a Pending repair below cancelled document status overrides even full depreciation with Out of Order.
4. Otherwise maintenance required and any draft Planned or Overdue log due through today give In Maintenance unless fully depreciated.
5. Keep base status otherwise.

**Edge cases**

- An explicit status such as the one passed for capitalization or sale bypasses both overlays.
- The base calculation has no branch for Capitalized, so a later recomputation without an explicit status does not restore that value.

**Evidence** [asset.py L907–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L907-L911) `Asset.set_status`; [asset.py L913–920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L913-L920) `Asset.get_maintenance_status`; [asset.py L922–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L922-L926) `Asset.has_due_maintenance`; [asset.py L928–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L928-L936) `Asset.has_pending_repair`; [asset.py L1295–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1295-L1306) `has_due_maintenance`; [asset_capitalization.py L689–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L689-L689) `AssetCapitalization.set_consumed_asset_status`; [asset.py L938–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L938-L971) `Asset.get_status`

**Tests cited** `TestAssetMaintenance.test_asset_is_in_maintenance_while_a_due_log_is_open`, `TestAssetRepair.test_asset_stays_out_of_order_while_another_repair_is_pending`

---

<a id="e-assets-043"></a>

### E-ASSETS-043 · Disposal precedence

`state` · trigger `called-by:Asset.get_status` · applies to Asset · confidence high

Draft composites show Work In Progress and other drafts show Draft. Cancelled records show Cancelled. Submitted starts as Submitted, overridden first by a scrap journal as Scrapped, then by Sold when a disposal date exists and at least one submitted nonreturn Sales Invoice includes the asset (limit one).

**Conditions**

- Submitted starts as Submitted, overridden first by a scrap journal as Scrapped, then by Sold when a disposal date exists and at least one submitted nonreturn Sales Invoice includes the asset (limit one).

**Steps**

1. Draft composites show Work In Progress and other drafts show Draft.
2. Cancelled records show Cancelled.
3. Submitted starts as Submitted, overridden first by a scrap journal as Scrapped, then by Sold when a disposal date exists and at least one submitted nonreturn Sales Invoice includes the asset (limit one).

**Evidence** [asset.py L938–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L938-L955) `Asset.get_status`; [asset.py L969–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L969-L971) `Asset.get_status`; [asset.py L973–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L973-L986) `Asset.is_sold`

**Tests cited** `TestAsset.test_sold_status_survives_status_recompute`, `TestAsset.test_sold_status_survives_status_recompute`

---

<a id="e-assets-044"></a>

### E-ASSETS-044 · Depreciation state

`state` · trigger `called-by:Asset.get_status` · applies to Asset · confidence high

For submitted assets outside scrap and sale, calculated depreciation uses the default book or first row. Numeric carrying value at or below residual means Fully Depreciated, otherwise below net amount means Partially Depreciated. Without calculation only the manual fully depreciated flag changes Submitted.

**Conditions**

- Numeric carrying value at or below residual means Fully Depreciated, otherwise below net amount means Partially Depreciated.
- Without calculation only the manual fully depreciated flag changes Submitted.

**Steps**

1. For submitted assets outside scrap and sale, calculated depreciation uses the default book or first row.
2. Numeric carrying value at or below residual means Fully Depreciated, otherwise below net amount means Partially Depreciated.
3. Without calculation only the manual fully depreciated flag changes Submitted.

**Edge cases**

- Numeric carrying value at or below residual means Fully Depreciated, otherwise below net amount means Partially Depreciated.
- The comparison for partial depreciation is with `net_purchase_amount`, not total cost, so capitalised additional cost can keep a depreciated asset in Submitted.
- An existing asset with opening accumulated depreciation is Partially Depreciated as soon as it is submitted if its carrying value is below the net amount.
- The book is the one matching the default finance book, else the first row.

**Evidence** [asset.py L953–968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L953-L968) `Asset.get_status`; [asset.py L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1013-L1020) `Asset.get_default_finance_book_idx`

**Tests cited** `TestAsset.test_is_fully_depreciated_asset_status`

---

<a id="e-assets-045"></a>

### E-ASSETS-045 · Requested book value

`calculation` · trigger `called-by:Asset.get_value_after_depreciation` · applies to Asset · confidence high

Return header value without calculation and first row value when calculating without a requested book. With a requested book return the first matching row or no result. Round returned amounts at net purchase precision.

**Conditions**

- Return header value without calculation and first row value when calculating without a requested book.
- With a requested book return the first matching row or no result.

**Steps**

1. Return header value without calculation and first row value when calculating without a requested book.
2. With a requested book return the first matching row or no result.
3. Round returned amounts at net purchase precision.

**Edge cases**

- With a requested book return the first matching row or no result.

**Formula**

Result = selected carrying value rounded at net precision

**Evidence** [asset.py L989–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L989-L1000) `Asset.get_value_after_depreciation`

**Tests cited** `TestAssetDepreciationSchedule.test_asset_value_follows_default_finance_book`

---

<a id="e-assets-046"></a>

### E-ASSETS-046 · Synchronize default value

`state` · trigger `called-by:Asset.sync_value_after_depreciation (journal entry depreciation posting, value adjustment and repair)` · applies to Asset · confidence high

When calculating with books, persist header value reread from the database for the default row or first row. If default is absent with company present, populate it from the company default cached locally by company. Use first matching integer child index less one.

**Conditions**

- When calculating with books, persist header value reread from the database for the default row or first row.
- If default is absent with company present, populate it from the company default cached locally by company.

**Steps**

1. When calculating with books, persist header value reread from the database for the default row or first row.
2. If default is absent with company present, populate it from the company default cached locally by company.
3. Use first matching integer child index less one.

**Settings**

- Company `default_finance_book` supplies the missing selection.

**Edge cases**

- If no row matches the default book, or the company has none, the first row is used.
- Nothing is written when the asset does not calculate depreciation or has no finance books.

**Evidence** [asset.py L1002–1011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1002-L1011) `Asset.sync_value_after_depreciation`; [asset.py L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1013-L1020) `Asset.get_default_finance_book_idx`; [__init__.py L94–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L94-L104) `<module>`; [journal_entry.py L434–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L434-L434) `JournalEntry.update_asset_on_depreciation`; [asset_value_adjustment.py L335–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L335-L335) `AssetValueAdjustment.update_asset_value_after_depreciation`; [asset_repair.py L308–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L308-L308) `AssetRepair.update_asset_value`

**Tests cited** `TestAssetDepreciationSchedule.test_asset_value_follows_default_finance_book`

---

<a id="e-assets-047"></a>

### E-ASSETS-047 · Manual debit history

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.Asset.get_manual_depreciation_entries` · applies to Asset · confidence high

The method `get_manual_depreciation_entries` lists the manual depreciation booked for an asset. It resolves the depreciation expense account from the asset category and company, then reads general ledger entries whose `against_voucher` is the asset name, whose account is that expense account, whose `debit` is not zero and which are not cancelled. Each result gives the voucher number as `name`, the debit as `value` and the posting date, ordered by posting date and then creation time. The voucher type is not filtered.

**Evidence** [asset.py L1022–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1022-L1039) `Asset.get_manual_depreciation_entries`

**Tests cited** `TestDepreciationBasics.test_manual_depreciation_for_existing_asset`

---

<a id="e-assets-048"></a>

### E-ASSETS-048 · Posting eligibility

`validation` · trigger `called-by:Asset.validate_make_gl_entry` · applies to Asset · confidence high

A Composite Asset is always eligible for ledger posting. Otherwise the purchase document is the Purchase Invoice if it updates stock, else the Purchase Receipt; without one the asset is not eligible. The fixed asset account is then required, and the work-in-progress account is looked up. Ledger rows are searched by the purchase document number and the account only, including cancelled rows. For an invoice, a row on the fixed asset account means not eligible; otherwise a row on the work-in-progress account means eligible; with neither, the test returns nothing and no entry is posted. For a receipt, a work-in-progress account is needed and the asset is eligible only if rows exist on it.

**Conditions**

- Otherwise choose stock-updating invoice or receipt and stop without one.
- For receipt require that account and return matching rows as the truth test.

**Steps**

1. Accept composites immediately.
2. Otherwise choose stock-updating invoice or receipt and stop without one.
3. Resolve fixed and work in progress accounts.
4. Search ledger by voucher number and account alone, including cancelled rows.
5. For an invoice a fixed account hit prevents posting, else a work in progress hit permits it.
6. For receipt require that account and return matching rows as the truth test.

**Edge cases**

- The missing fixed asset account refusal (see the capital accounts rule) applies even when work-in-progress accounting is disabled, so it can block submission of a purchased asset.
- If the invoice does not update stock and there is no receipt, nothing is posted.

**Evidence** [asset.py L1041–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1041-L1076) `Asset.validate_make_gl_entry`; [asset.py L1078–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1078-L1084) `Asset.get_purchase_document`

**Tests cited** `TestAsset.test_cwip_accounting`, `TestAsset.test_asset_cwip_toggling_cases`, `TestAsset.test_asset_cwip_toggling_cases`

---

<a id="e-assets-049"></a>

### E-ASSETS-049 · Capital accounts

`defaulting` · trigger `called-by:Asset.get_fixed_asset_account` · applies to Asset · confidence high

Require the category fixed asset account for this company. Look up work in progress via category and company fallback, swallowing any lookup exception unless explicitly enabled (default off).

**Conditions**

- Require the category fixed asset account for this company.
- Look up work in progress via category and company fallback, swallowing any lookup exception unless explicitly enabled (default off).
- Missing fixed account requires category setup for this company.
- Enabled work in progress propagates lookup failure.

**Steps**

1. Require the category fixed asset account for this company.
2. Look up work in progress via category and company fallback, swallowing any lookup exception unless explicitly enabled (default off).

**Refused when**

- Missing fixed account requires category setup for this company.
- Enabled work in progress propagates lookup failure.

**Edge cases**

- The fixed asset account is read from the category's row for the company only; there is no company-level fallback.
- The posting step asks for the work-in-progress account without enabling errors, so a failed lookup leaves that account empty on the ledger row it builds.

**Evidence** [asset.py L1086–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1086-L1099) `Asset.get_fixed_asset_account`; [asset.py L1101–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1101-L1112) `Asset.get_cwip_account`; [asset.py L1121–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1121-L1121) `Asset.make_gl_entries`

**Tests cited** `TestAsset.test_asset_cwip_toggling_cases`

---

<a id="e-assets-050"></a>

### E-ASSETS-050 · Transfer into use

`posting` · trigger `called-by:Asset.make_gl_entries` · applies to Asset · confidence high

Skip when the capitalization check suppresses posting. Resolve purchase and accounts. For a composite or a linked purchase with truthy purchase amount, post only when availability is through today. Use availability date, asset cost center and supplied or generic remarks. Submit the credit then debit together and set booked flag only for a nonempty batch.

**Conditions**

- Skip when the capitalization check suppresses posting.
- For a composite or a linked purchase with truthy purchase amount, post only when availability is through today.
- Submit the credit then debit together and set booked flag only for a nonempty batch.

**Steps**

1. Skip when the capitalization check suppresses posting.
2. Resolve purchase and accounts.
3. For a composite or a linked purchase with truthy purchase amount, post only when availability is through today.
4. Use availability date, asset cost center and supplied or generic remarks.
5. Submit the credit then debit together and set booked flag only for a nonempty batch.

**Edge cases**

- Skip when the capitalization check suppresses posting.
- The amount is `purchase_amount`; `additional_asset_cost` is not included.
- A missing availability date is read as the current date by the date parser, so it does not by itself stop posting.
- A future availability date posts nothing and leaves `booked_fixed_asset` unset, so the daily job posts it once the date arrives.

**Porting notes**

- The general ledger posting applies its own budget, accounting period, disabled account and freezing checks, which can refuse the submission.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed asset | work in progress | purchase amount identical in company and account amounts | Reverse Asset voucher and clear booking except components |

**Evidence** [asset.py L1114–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1114-L1160) `Asset.make_gl_entries`; [asset.py L292–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L292-L294) `Asset.on_cancel`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [asset.py L1317–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1317-L1320) `make_post_gl_entry`; [asset.py L232–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L232-L237) `Asset.set_depr_rate_and_value_after_depreciation`

**Tests cited** `TestAsset.test_cwip_accounting`, `TestAsset.test_cwip_asset_is_capitalised_after_a_missed_daily_run`, `TestAsset.test_cwip_accounting`

---

<a id="e-assets-051"></a>

### E-ASSETS-051 · Duplicate capitalization debit

`validation` · trigger `called-by:Asset.check_asset_capitalization_gl_entries` · applies to Asset · confidence high

Only for composites, fetch one submitted capitalization targeting the asset. Suppress asset posting if none exists or any ledger row matches capitalization type, number and target fixed account with nonzero debit. Cancellation flags are not filtered.

**Conditions**

- Only for composites, fetch one submitted capitalization targeting the asset.
- Suppress asset posting if none exists or any ledger row matches capitalization type, number and target fixed account with nonzero debit.

**Steps**

1. Only for composites, fetch one submitted capitalization targeting the asset.
2. Suppress asset posting if none exists or any ledger row matches capitalization type, number and target fixed account with nonzero debit.
3. Cancellation flags are not filtered.

**Evidence** [asset.py L1162–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1162-L1178) `Asset.check_asset_capitalization_gl_entries`; [asset.py L1270–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1270-L1283) `has_gl_entries`

---

<a id="e-assets-052"></a>

### E-ASSETS-052 · Declining balance rate

`calculation` · trigger `api:erpnext.assets.doctype.asset.asset.Asset.get_depreciation_rate` · applies to Asset · confidence high

Decode string inputs as JSON. Dispatch only Double Declining Balance and Written Down Value, returning no rate otherwise. For double declining divide twice a full percentage by years of life and round the result.

**Conditions**

- Dispatch only Double Declining Balance and Written Down Value, returning no rate otherwise.

**Steps**

1. Decode string inputs as JSON.
2. Dispatch only Double Declining Balance and Written Down Value, returning no rate otherwise.
3. For double declining divide twice a full percentage by years of life and round the result.

**Settings**

- System Settings `float_precision` defaults here to two places.

**Edge cases**

- Other methods, including Straight Line and Manual, produce no rate.
- A supplied rate is ignored for Double Declining Balance.
- A zero count or frequency divides by zero; there is no guard in this function.

**Formula**

Rate = round(200.0 / ((round(count,2) × frequency) / 12), system precision)

**Evidence** [asset.py L1180–1190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1180-L1190) `Asset.get_depreciation_rate`; [asset.py L1229–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1229-L1240) `Asset.get_double_declining_balance_rate`

**Tests cited** `TestDepreciationMethods.test_schedule_for_double_declining_method`

---

<a id="e-assets-053"></a>

### E-ASSETS-053 · Written down annual rate

`calculation` · trigger `api:erpnext.assets.doctype.asset.asset.Asset.get_depreciation_rate` · applies to Asset · confidence high

Keep a supplied truthy rate during validation or without numeric residual. Otherwise use nonzero current value or net less opening balance. Deduct both opening and book booked counts from total rounded to two places. Multiply by frequency, add integer extra life and divide by twelve for pending years. Neither zero denominator is guarded.

**Conditions**

- Keep a supplied truthy rate during validation or without numeric residual.
- Otherwise use nonzero current value or net less opening balance.

**Steps**

1. Keep a supplied truthy rate during validation or without numeric residual.
2. Otherwise use nonzero current value or net less opening balance.
3. Deduct both opening and book booked counts from total rounded to two places.
4. Multiply by frequency, add integer extra life and divide by twelve for pending years.
5. Neither zero denominator is guarded.

**Settings**

- System Settings `float_precision` falls back to two.

**Edge cases**

- `total_number_of_booked_depreciations` on a finance book already includes the opening number, yet this formula subtracts both, so the opening periods are deducted twice whenever the booked count is filled.
- The computed current value excludes `additional_asset_cost`.
- `increase_in_asset_life` is added to the pending months.
- An expected value of zero gives a rate of one hundred percent; neither a zero current value nor zero pending years is guarded.

**Open questions**

- Whether the double deduction of opening periods is intended cannot be established from the code.

**Formula**

Rate = round(100 × (1 − (residual / current value) raised to reciprocal pending years), system precision)

**Evidence** [asset.py L1180–1190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1180-L1190) `Asset.get_depreciation_rate`; [asset.py L1242–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1242-L1267) `Asset.get_written_down_value_rate`; [asset.py L817–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L817-L823) `Asset.set_total_booked_depreciations`; [asset.py L232–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L232-L237) `Asset.set_depr_rate_and_value_after_depreciation`

**Tests cited** `TestDepreciationMethods.test_depreciation_entry_for_wdv_without_pro_rata`, `TestAsset.test_written_down_value_rate_is_kept_when_salvage_value_is_cleared`

---

<a id="e-assets-054"></a>

### E-ASSETS-054 · Daily maintenance

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset · confidence high

Recompute and persist status for all submitted assets requiring maintenance with no disposal date. Load each separately and skip all other assets.

**Conditions**

- Recompute and persist status for all submitted assets requiring maintenance with no disposal date.
- Load each separately and skip all other assets.

**Steps**

1. Recompute and persist status for all submitted assets requiring maintenance with no disposal date.
2. Load each separately and skip all other assets.

**Edge cases**

- Recompute and persist status for all submitted assets requiring maintenance with no disposal date.
- Load each separately and skip all other assets.
- There is no per-asset error handling, so a failure on one asset stops the rest of the run.

**Evidence** [asset.py L1286–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1286-L1292) `update_maintenance_status`; [hooks.py L569–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L578) `<module>`

**Tests cited** `TestAssetRepair.test_daily_status_update_finds_pending_repair_by_asset`, `TestAsset.test_asset_under_due_maintenance_keeps_depreciating`

---

<a id="e-assets-055"></a>

### E-ASSETS-055 · Daily capitalization

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset · confidence high

Scan all categories with integer work in progress switch on. Process each submitted unbooked asset in that category available through today, including missed dates, without an explicit component exclusion.

**Conditions**

- Scan all categories with integer work in progress switch on.
- Process each submitted unbooked asset in that category available through today, including missed dates, without an explicit component exclusion.

**Steps**

1. Scan all categories with integer work in progress switch on.
2. Process each submitted unbooked asset in that category available through today, including missed dates, without an explicit component exclusion.

**Settings**

- Asset Category `enable_cwip_accounting` controls selection.

**Evidence** [asset.py L1309–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1309-L1326) `make_post_gl_entry`; [hooks.py L569–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L579) `<module>`

**Tests cited** `TestAsset.test_cwip_asset_is_capitalised_after_a_missed_daily_run`, `TestAsset.test_cwip_asset_is_capitalised_after_a_missed_daily_run`

---

<a id="e-assets-056"></a>

### E-ASSETS-056 · Posting isolation

`automation` · trigger `called-by:post_cwip_gl_entry` · applies to Asset · confidence high

Create a savepoint per asset, reload and post only if eligible. On any exception roll back to that savepoint, log the asset reference and let the loop continue.

**Conditions**

- Create a savepoint per asset, reload and post only if eligible.

**Steps**

1. Create a savepoint per asset, reload and post only if eligible.
2. On any exception roll back to that savepoint, log the asset reference and let the loop continue.

**Evidence** [asset.py L1329–1342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1329-L1342) `post_cwip_gl_entry`

**Tests cited** `TestAsset.test_cwip_daily_run_continues_after_a_failing_asset`, `TestAsset.test_cwip_daily_run_continues_after_a_failing_asset`

---

<a id="e-assets-057"></a>

### E-ASSETS-057 · Series discovery

`naming` · trigger `called-by:Item onload and erpnext.stock.doctype.item.item.get_asset_naming_series` · applies to Asset · confidence high

The function reads the Asset document type metadata and returns the options text of its `naming_series` field unchanged. The Item form receives it when an item is loaded.

**Conditions**

- Read current Asset metadata and return all options for the naming series field without filtering.

**Evidence** [asset.py L1345–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1345-L1347) `get_asset_naming_series`; [item.py L165–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L165-L167) `Item.onload`

---

<a id="e-assets-058"></a>

### E-ASSETS-058 · Sale draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.make_sales_invoice` · applies to Asset · confidence medium

`make_sales_invoice` builds an unsaved Sales Invoice for selling an asset, in the given company and in that company default currency. It adds one line with the given item, asset, serial number and sale quantity, flagged `is_fixed_asset`, with the company disposal account as income account and the company depreciation cost center as cost center. Every accounting dimension, including cost center and project, is set on the invoice header from the asset value, or else from the dimension default. The invoice then fills its own missing values (`set_missing_values`). The routine itself performs no permission check.

**Conditions**

- Called with the asset, item code, company, sale quantity and optionally a serial number.

**Open questions**

- Which further defaults does the invoice controller apply.

**Evidence** [asset.py L1350–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1350-L1380) `make_sales_invoice`

**Tests cited** `TestAsset.test_partial_asset_sale`

---

<a id="e-assets-059"></a>

### E-ASSETS-059 · Maintenance draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.create_asset_maintenance` · applies to Asset · confidence high

Return a new unsaved maintenance record mapping supplied asset to `asset_name` and copying company, item code, item name and category.

**Evidence** [asset.py L1383–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1383-L1395) `create_asset_maintenance`

---

<a id="e-assets-060"></a>

### E-ASSETS-060 · Repair draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.create_asset_repair` · applies to Asset · confidence high

Return a new unsaved repair populated from supplied company, asset identifier and asset label.

**Evidence** [asset.py L1398–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1398-L1402) `create_asset_repair`

---

<a id="e-assets-061"></a>

### E-ASSETS-061 · Capitalization draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.create_asset_capitalization` · applies to Asset · confidence high

Return a new unsaved capitalization with supplied company and target asset identifier, label and item code.

**Conditions**

- Return a new unsaved capitalization with supplied company and target asset identifier, label and item code.

**Evidence** [asset.py L1405–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1405-L1416) `create_asset_capitalization`

---

<a id="e-assets-062"></a>

### E-ASSETS-062 · Adjustment draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.create_asset_value_adjustment` · applies to Asset · confidence high

Return a new unsaved value adjustment with supplied asset, company and category.

**Conditions**

- Return a new unsaved value adjustment with supplied asset, company and category.

**Evidence** [asset.py L1419–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1419-L1423) `create_asset_value_adjustment`

---

<a id="e-assets-063"></a>

### E-ASSETS-063 · Immediate movement

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.transfer_asset` · applies to Asset · confidence high

`transfer_asset` accepts only POST requests with a JSON object. When the object has a non-empty `serial_no`, its `quantity` is set to the number of newline-separated entries in it. The values are applied to a new Asset Movement, which is inserted, submitted and committed to the database at once, and a message with a link to the movement is shown.

**Evidence** [asset.py L1426–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1426-L1444) `transfer_asset`

---

<a id="e-assets-064"></a>

### E-ASSETS-064 · Category visibility

`permission` · trigger `api:erpnext.assets.doctype.asset.asset.get_item_details` · applies to Asset · confidence high

Before returning category book defaults for amount and optional availability, require one visible category matching the supplied name through permission-filtered listing. The supplied item code does not constrain this query.

**Conditions**

- Before returning category book defaults for amount and optional availability, require one visible category matching the supplied name through permission-filtered listing.
- No visible match raises a category access denial.

**Steps**

1. Before returning category book defaults for amount and optional availability, require one visible category matching the supplied name through permission-filtered listing.
2. The supplied item code does not constrain this query.

**Refused when**

- No visible match raises a category access denial.

**Evidence** [asset.py L1447–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1447-L1450) `get_item_details`; [asset.py L1453–1459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1453-L1459) `check_asset_category_access`

**Tests cited** `TestAsset.test_asset_category_with_other_company_accounts_is_usable`

---

<a id="e-assets-065"></a>

### E-ASSETS-065 · Category book projection

`defaulting` · trigger `called-by:get_finance_books_from_category` · applies to Asset · confidence high

In cached category row order copy book, method, count, interval, daily and shift flags, percentage and rate. Set residual to numeric net times percentage divided by a hundred (divide percentage first without explicit rounding). Use category start or month end of availability or current date.

**Conditions**

- Set residual to numeric net times percentage divided by a hundred (divide percentage first without explicit rounding).

**Steps**

1. In cached category row order copy book, method, count, interval, daily and shift flags, percentage and rate.
2. Set residual to numeric net times percentage divided by a hundred (divide percentage first without explicit rounding).
3. Use category start or month end of availability or current date.

**Evidence** [asset.py L1462–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1462-L1483) `get_finance_books_from_category`

---

<a id="e-assets-066"></a>

### E-ASSETS-066 · Account fallback

`defaulting` · trigger `called-by:get_asset_account` · applies to Asset · confidence high

The function resolves an account by its field name. With an asset given, it reads the category's account row for the company, taking the category and company from the asset when either argument is missing; without an asset it reads the row by the category and company given. If that yields nothing, the Company field of the same name is used. If that is also empty, the operation is refused.

**Conditions**

- Resolve requested account from category using asset when supplied, otherwise category and company.
- Without category a missing result requires company setup.
- With category a missing result requires category or company setup.

**Steps**

1. Resolve requested account from category using asset when supplied, otherwise category and company.
2. Fall back to cached company field of the same name.

**Refused when**

- When nothing is found and the caller passed no category, the user is told to set the account in the company.
- When nothing is found and a category was passed, the user is told to set it in the category or the company.

**Edge cases**

- A caller that passes only the asset gets the company-only message even though a category exists on the asset.

**Evidence** [asset.py L1486–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1486-L1509) `get_asset_account`; [asset_category.py L210–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L210-L223) `get_asset_category_account`

---

<a id="e-assets-067"></a>

### E-ASSETS-067 · Manual depreciation draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.make_journal_entry` · applies to Asset · confidence high

`make_journal_entry` requires read access to the asset and returns an unsaved Journal Entry of voucher type Depreciation Entry for the asset company, using the company series for depreciation entries (`series_for_depreciation_entry`) and a remark naming the asset. It has two lines that reference the asset: the depreciation expense account, with the asset cost center or else the company depreciation cost center, and the accumulated depreciation account without a cost center. No amounts are filled in.

**Refused when**

- A user without read access to the asset is refused.

**Evidence** [asset.py L1512–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1512-L1552) `make_journal_entry`

**Tests cited** `TestAsset.test_asset_mappers_need_asset_read_permission`

---

<a id="e-assets-068"></a>

### E-ASSETS-068 · Batch movement draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.make_asset_movement` · applies to Asset · confidence high

`make_asset_movement` builds an unsaved Asset Movement from a list of assets and returns it as data only. A text argument is decoded from JSON first, and an empty list is refused. The header `quantity` is set to the number of entries. For each entry the name is converted to text and the caller must hold select permission on that asset; the asset is then loaded and one row is added with the asset, its `location` as `source_location` and its `custodian` as `from_employee`. The `company` of the movement is overwritten by every asset, so the last one decides it. The `purpose` argument is ignored and nothing is saved.

**Conditions**

- Every entry is checked before its row is added; a refusal stops the whole call.

**Steps**

1. Decode the text list if necessary and refuse an empty list.
2. Set the header quantity to the list length.
3. For each entry check the name and select permission, load the asset, set the company and append the row.
4. Return the movement only when it has rows.

**Refused when**

- An empty list is refused with a request to select at least one asset.
- A blank asset name, or an asset on which the caller lacks select permission, is refused with a generic permission error that does not name the asset and carries no traceback.

**Edge cases**

- Assets of different companies are not rejected here.

**Evidence** [asset.py L1555–1584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1555-L1584) `make_asset_movement`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `<module>`; [asset.py L1559–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1559-L1570) `make_asset_movement`

**Tests cited** `TestAsset.test_make_asset_movement_respects_location_user_permission`, `TestAsset.test_make_asset_movement_refuses_forbidden_missing_and_malformed_names`

---

<a id="e-assets-069"></a>

### E-ASSETS-069 · Carrying value access

`permission` · trigger `api:erpnext.assets.doctype.asset.asset.get_asset_value_after_depreciation` · applies to Asset · confidence high

The public endpoint for an asset's value after depreciation first requires that the caller has write permission on at least one of the document types Asset Value Adjustment, Asset Capitalization or Asset Repair. It then requires permission on the specific asset: select permission for users who only hold select on Asset, read permission otherwise. Code inside the application calls the internal function without these checks. The internal function returns the header `value_after_depreciation` as a number, without rounding, when the asset does not calculate depreciation, and otherwise the value of the requested finance book (rule [E-ASSETS-045](/kb/rules/e-assets-1/#e-assets-045)).

**Refused when**

- A caller with write permission on none of the three document types is refused as not permitted.
- A caller without the needed permission on the asset is refused by the permission check.

**Edge cases**

- With depreciation calculated and no book given, the first book's value is returned; a book that the asset does not have gives no value.

**Evidence** [asset.py L1591–1606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1591-L1606) `get_asset_value_after_depreciation`; [asset.py L1609–1615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1609-L1615) `_get_asset_value_after_depreciation`; [asset.py L993–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L993-L1000) `Asset.get_value_after_depreciation`

**Tests cited** `TestAsset.test_asset_mappers_need_asset_read_permission`

---

<a id="e-assets-070"></a>

### E-ASSETS-070 · Capitalization presence

`permission` · trigger `api:erpnext.assets.doctype.asset.asset.has_active_capitalization` · applies to Asset · confidence high

`has_active_capitalization` first requires read permission on the asset asked about, raising when it is missing, and then returns true when at least one submitted Asset Capitalization has that asset as `target_asset`. The same function is used on the server when a Composite Asset is submitted ([E-ASSETS-033](/kb/rules/e-assets-1/#e-assets-033)), so the submitting user needs that permission on the asset and, when the split source has to be looked up, on the source too.

**Conditions**

- Only capitalizations with document status submitted are counted.

**Refused when**

- A caller without read permission on the asset is refused.

**Evidence** [asset.py L1618–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1618-L1625) `has_active_capitalization`; [asset.py L1619–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1619-L1625) `has_active_capitalization`; [asset.py L261–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L261-L262) `Asset.before_submit`

---

<a id="e-assets-071"></a>

### E-ASSETS-071 · Purchase lookup boundary

`permission` · trigger `api:erpnext.assets.doctype.asset.asset.get_values_from_purchase_doc` · applies to Asset · confidence high

Accept only Purchase Receipt or Purchase Invoice. Require Asset write, purchase document read, matching item code rows and, when supplied, write on the specific asset.

**Conditions**

- Accept only Purchase Receipt or Purchase Invoice.
- Require Asset write, purchase document read, matching item code rows and, when supplied, write on the specific asset.
- Another document type is forbidden.
- Missing Asset write denies lookup.
- Missing purchase read denies lookup.
- An absent item requires a document containing it.
- An inaccessible supplied asset blocks editing.

**Steps**

1. Accept only Purchase Receipt or Purchase Invoice.
2. Require Asset write, purchase document read, matching item code rows and, when supplied, write on the specific asset.

**Refused when**

- Another document type is forbidden.
- Missing Asset write denies lookup.
- Missing purchase read denies lookup.
- An absent item requires a document containing it.
- An inaccessible supplied asset blocks editing.

**Evidence** [asset.py L1628–1652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1628-L1652) `get_values_from_purchase_doc`

**Tests cited** `TestAsset.test_get_values_from_purchase_doc_needs_read_on_the_purchase_doc`

---

<a id="e-assets-072"></a>

### E-ASSETS-072 · Remaining row quotation

`calculation` · trigger `api:erpnext.assets.doctype.asset.asset.get_values_from_purchase_doc` · applies to Asset · confidence high

For the Asset form, the system picks a row of the purchase document for the item. It sums the `asset_quantity` of non-cancelled assets (drafts included, the supplied asset excluded) linked to each row, and takes the first row whose `qty` minus that sum is strictly positive; if the supplied asset already points to this document, its current row is tried first. It returns the document's company and posting date (as purchase date), the unallocated quantity, a net purchase amount of valuation rate times conversion factor (one when missing) times that quantity, the row's cost center or else the document's, the row's asset location, and the row name in the receipt or invoice item field, with the other field empty.

**Conditions**

- The document type, permissions and item checks of rule [E-ASSETS-071](/kb/rules/e-assets-1/#e-assets-071) have passed.

**Refused when**

- A document type other than Purchase Receipt or Purchase Invoice is refused as invalid (rule [E-ASSETS-071](/kb/rules/e-assets-1/#e-assets-071)).
- A selected document with no row for the item code is refused, naming the document type and the item code (rule [E-ASSETS-071](/kb/rules/e-assets-1/#e-assets-071)).
- No remaining quantity reports fully allocated rows.

**Edge cases**

- The amount is not rounded.
- The unallocated quantity uses the row quantity `qty`, not the stock quantity, while the amount multiplies by the conversion factor.
- The quantity returned is the whole remainder of one row only; remainders of several rows are not added.

**Formula**

Net amount = valuation rate × (conversion factor or one) × remaining quantity

**Evidence** [asset.py L1653–1681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1653-L1681) `get_values_from_purchase_doc`; [buying_controller.py L2203–2213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2213) `<module>`; [asset.py L1634–1651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1634-L1651) `get_values_from_purchase_doc`

**Tests cited** `TestAsset.test_manual_assets_use_remaining_purchase_row_quantities`, `TestAsset.test_manual_assets_use_remaining_purchase_row_quantities`

---

<a id="e-assets-073"></a>

### E-ASSETS-073 · Split gate

`validation` · trigger `api:erpnext.assets.doctype.asset.asset.split_asset` · applies to Asset · confidence high

Splitting loads the asset and converts the requested quantity to an integer. The asset must be submitted and its status must not be Sold, Scrapped or Capitalized, and the requested quantity must be greater than zero and strictly less than `asset_quantity`. The remaining quantity is the difference.

**Refused when**

- An asset that is not submitted, or is Sold, Scrapped or Capitalized, cannot be split and the message names its status.
- A split quantity of zero or less is refused; a positive quantity is required.
- A split quantity equal to or above the asset quantity is refused; some quantity must remain.

**Edge cases**

- A non-numeric quantity converts to zero and is refused.
- The endpoint makes no permission check of its own; only the permissions applied by the later insert, submit and save operations limit it.
- Other statuses, including In Maintenance and Out of Order, are accepted.

**Evidence** [asset.py L1684–1697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1684-L1697) `split_asset`; [asset.py L1700–1709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1700-L1709) `validate_asset_split`

**Tests cited** `TestAsset.test_split_asset_validations`, `TestAsset.test_split_asset_validations`

---

<a id="e-assets-074"></a>

### E-ASSETS-074 · Split order

`state` · trigger `api:erpnext.assets.doctype.asset.asset.split_asset` · applies to Asset · confidence high

A split first builds the new asset as a copy of the original for the requested quantity, then reduces the original to the remaining quantity; each side is flagged as a split asset. The new asset has its values scaled, is inserted, gets an activity record naming the source, is submitted and has its status set. The original is scaled and saved, and gets an activity record naming the new asset. After each side, its finance books and depreciation schedules are rebuilt, and the endpoint returns the new asset.

**Conditions**

- The checks of rule [E-ASSETS-073](/kb/rules/e-assets-1/#e-assets-073) have passed.

**Steps**

1. Copy the original and scale it for the split quantity.
2. Insert, log, submit and set the status of the new asset.
3. Rebuild the new asset's schedules and share the booked journals.
4. Scale, save and log the original.
5. Rebuild the original's schedules.

**Edge cases**

- The copy keeps fields marked as not to be copied, such as the purchase links and `booked_fixed_asset`, because the framework copy removes them only on request.
- The new asset goes through normal validation and submission, so it gets its own receipt movement; the split flag skips the purchased quantity checks, and `split_from` skips schedule creation.

**Evidence** [asset.py L1690–1697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1690-L1697) `split_asset`; [asset.py L1700–1709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1700-L1709) `validate_asset_split`; [asset.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1712-L1714) `create_new_asset_from_split`; [asset.py L1717–1719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1717-L1719) `update_existing_asset_after_split`; [asset.py L1722–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1722-L1734) `process_asset_split`; [asset.py L1760–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1760-L1777) `log_asset_activity`; [document.py L4071–4072](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4071-L4072) `copy_doc`; [asset.py L579–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L579-L580) `Asset.validate_linked_purchase_documents`; [asset.py L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L268-L268) `Asset.on_submit`; [asset.py L270–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L270-L277) `Asset.on_submit`

**Tests cited** `TestAsset.test_asset_splitting`, `TestAsset.test_asset_splitting`

---

<a id="e-assets-075"></a>

### E-ASSETS-075 · Split values

`calculation` · trigger `called-by:process_asset_split` · applies to Asset · confidence high

Each side of a split is scaled by its quantity divided by the original asset quantity. Net purchase amount, additional asset cost, opening accumulated depreciation, value after depreciation and value adjustment amount are multiplied by that factor; `purchase_amount` is set to the new net amount and `total_asset_cost` to net plus additional cost. In every finance book the value after depreciation, expected value after useful life and value adjustment amount are scaled too. `asset_quantity` is set to the side's quantity, `split_from` is set to the original only on the new asset and emptied on the original, and the original is saved while bypassing the checks on editing a submitted document.

**Edge cases**

- No amount is rounded in this step, so the two sides need not add up exactly at currency precision.
- An original that was itself split from another asset loses its `split_from` link.
- The opening number of booked depreciations is not scaled.
- The save of the submitted original is an update after submission, so its validation method is not run again.

**Formula**

Each scaled amount = old amount × (allocated quantity / original quantity)

**Evidence** [asset.py L1724–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1724-L1729) `process_asset_split`; [asset.py L1737–1757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1737-L1757) `set_split_asset_values`; [document.py L1752–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1761) `Document.run_before_save_methods`

**Tests cited** `TestAsset.test_split_shares_value_adjustment`, `TestAsset.test_split_shares_value_adjustment`

---

<a id="e-assets-076"></a>

### E-ASSETS-076 · Split schedules

`state` · trigger `called-by:update_finance_books` · applies to Asset · confidence high

For every finance book of the side being processed, the Active depreciation schedule of the original asset is copied, bound to that side and its book row, refilled with that side's asset details, scaled, annotated with a note naming both assets, and marked as rescheduled. A book with no Active schedule is skipped. When the side is the original, the old schedule is cancelled with a flag that keeps its journal entries, and then the copy is submitted; for the new asset the copy is only submitted. After the new asset's schedules exist, every journal entry linked from them is redistributed between the two assets.

**Edge cases**

- The redistribution loop reads the new asset's Active schedule of each book without a check, so a book that had no schedule to copy would make it fail.
- The redistributed amount is the already scaled amount of the new schedule row.

**Evidence** [asset.py L1780–1796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1780-L1796) `update_finance_books`; [asset.py L1799–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1799-L1820) `reschedule_depr_for_updated_asset`; [asset.py L1823–1829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1823-L1829) `create_new_depr_schedule`; [asset.py L1846–1852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1846-L1852) `add_depr_schedule_notes`; [asset_depreciation_schedule.py L193–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L193-L210) `AssetDepreciationSchedule.fetch_asset_details`

**Tests cited** `TestAssetDepreciationSchedule.test_manual_asset_split_with_rounded_rows`

---

<a id="e-assets-077"></a>

### E-ASSETS-077 · Split accumulation

`calculation` · trigger `called-by:update_depreciation_terms` · applies to Asset · confidence high

On a copied schedule, the running total starts at the opening accumulated depreciation taken from the already scaled asset. Each row's depreciation amount is multiplied by the split factor and rounded to the precision of `depreciation_amount`; the running total adds it, is rounded again at the same precision and is stored as the row's accumulated amount.

**Formula**

Next balance = round(previous + round(term × factor))

**Evidence** [asset.py L1832–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1832-L1843) `update_depreciation_terms`; [asset_depreciation_schedule.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L193-L197) `AssetDepreciationSchedule.fetch_asset_details`; [asset.py L1823–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1823-L1828) `create_new_depr_schedule`

**Tests cited** `TestAssetDepreciationSchedule.test_manual_asset_split_with_rounded_rows`

---

<a id="e-assets-078"></a>

### E-ASSETS-078 · Reassign booked depreciation

`posting` · trigger `called-by:add_reference_in_jv_on_split` · applies to Asset · confidence high

For each journal entry shared after a split, every line whose reference name is the original asset is copied and then reduced by the new asset's amount: the credit side if it has a credit, otherwise the debit side. The account currency figure is reduced by the line's exchange rate times that amount. The copies are pointed at the new asset, carry exactly that amount on the same side, are numbered after the existing lines and appended. The submitted entry is saved while bypassing edit checks, then its ledger entries are cancelled and posted again.

**Steps**

1. Copy and reduce the original asset's lines.
2. Append the copies for the new asset.
3. Save the entry.
4. Cancel and repost its ledger entries.

**Edge cases**

- Lines are matched by reference name only, not by reference type.
- No rounding is applied to the reduced or new amounts.
- The account currency change multiplies the schedule amount by the exchange rate, although that amount is used unchanged as the company currency figure.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | original debit role | original credit role | split term in base and multiplied by exchange rate in account currency | Cancel previous ledger then regenerate |

**Evidence** [asset.py L1855–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1855-L1870) `add_reference_in_jv_on_split`; [asset.py L1873–1878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1873-L1878) `adjust_existing_accounts`; [asset.py L1881–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1881-L1888) `adjust_account_balance`; [asset.py L1891–1904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1891-L1904) `add_new_entries`

**Tests cited** `TestAsset.test_asset_splitting`

---

<a id="e-assets-079"></a>

### E-ASSETS-079 · Automatic booking

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset · confidence high

Only when automatic depreciation booking converts to a nonzero integer run the batch through supplied date or today. Otherwise exit before any asset lookup.

**Conditions**

- Only when automatic depreciation booking converts to a nonzero integer run the batch through supplied date or today.
- Otherwise exit before any asset lookup.

**Steps**

1. Only when automatic depreciation booking converts to a nonzero integer run the batch through supplied date or today.
2. Otherwise exit before any asset lookup.

**Settings**

- Accounts Settings `book_asset_depreciation_entry_automatically` defaults to enabled.

**Edge cases**

- Otherwise exit before any asset lookup.

**Evidence** [depreciation.py L37–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L37-L43) `post_depreciation_entries`; [hooks.py L569–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L598) `<module>`; [accounts_settings.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L167-L172) `<module>`

**Tests cited** `TestDepreciationBasics.test_post_depreciation_entries`

---

<a id="e-assets-080"></a>

### E-ASSETS-080 · Batch transactions

`automation` · trigger `called-by:book_depreciation_entries` · applies to Asset · confidence high

Fetch due ranges and dimension checks once. Attempt each range, committing each success outside tests. On any exception roll back, collect asset and logged error identifier and continue. After all ranges mark and notify failures if any, then commit outside tests.

**Conditions**

- After all ranges mark and notify failures if any, then commit outside tests.

**Steps**

1. Fetch due ranges and dimension checks once.
2. Attempt each range, committing each success outside tests.
3. On any exception roll back, collect asset and logged error identifier and continue.
4. After all ranges mark and notify failures if any, then commit outside tests.

**Evidence** [depreciation.py L46–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L46-L79) `book_depreciation_entries`

**Tests cited** `TestDepreciationBasics.test_post_depreciation_entries`

---

<a id="e-assets-081"></a>

### E-ASSETS-081 · Due range selection

`automation` · trigger `called-by:get_depreciable_assets_data` · applies to Asset · confidence high

Join submitted schedules on submitted calculating assets to their terms and left join asset books by parent and book with null treated as blank. Include Submitted, Partially Depreciated, In Maintenance and Fully Depreciated, the latter only where that book exceeds residual. Keep null journal links through cutoff outside frozen dates. Group per schedule returning its name, asset, minimum index minus one and maximum index, newest asset creation first.

**Conditions**

- Join submitted schedules on submitted calculating assets to their terms and left join asset books by parent and book with null treated as blank.
- Include Submitted, Partially Depreciated, In Maintenance and Fully Depreciated, the latter only where that book exceeds residual.

**Steps**

1. Join submitted schedules on submitted calculating assets to their terms and left join asset books by parent and book with null treated as blank.
2. Include Submitted, Partially Depreciated, In Maintenance and Fully Depreciated, the latter only where that book exceeds residual.
3. Keep null journal links through cutoff outside frozen dates.
4. Group per schedule returning its name, asset, minimum index minus one and maximum index, newest asset creation first.

**Edge cases**

- Join submitted schedules on submitted calculating assets to their terms and left join asset books by parent and book with null treated as blank.

**Evidence** [depreciation.py L82–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L82-L119) `get_depreciable_assets_data`

**Tests cited** `TestAsset.test_asset_under_due_maintenance_keeps_depreciating`, `TestDepreciationBasics.test_post_depreciation_entries_for_other_finance_books_after_first_book_ends`, `TestDepreciationBasics.test_no_depreciation_posted_after_manual_depreciation_entry_writes_off_asset`

---

<a id="e-assets-082"></a>

### E-ASSETS-082 · Freeze exemption

`permission` · trigger `called-by:get_depreciable_assets_data` · applies to Asset · confidence high

Scan all companies and exclude schedule dates through each applicable freeze date inclusive. Skip companies without a date, the Administrator session and users holding the company exception role.

**Conditions**

- Skip companies without a date, the Administrator session and users holding the company exception role.

**Steps**

1. Scan all companies and exclude schedule dates through each applicable freeze date inclusive.
2. Skip companies without a date, the Administrator session and users holding the company exception role.

**Settings**

- Company `accounts_frozen_till_date` defines cutoff and `role_allowed_for_frozen_entries` grants exemption.

**Edge cases**

- Skip companies without a date, the Administrator session and users holding the company exception role.

**Evidence** [depreciation.py L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L114-L119) `get_depreciable_assets_data`; [depreciation.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L122-L135) `get_companies_with_frozen_limits`

---

<a id="e-assets-083"></a>

### E-ASSETS-083 · Center and series

`defaulting` · trigger `called-by:get_credit_debit_accounts_for_asset` · applies to Asset · confidence high

Resolve accumulated and expense sides by category and company. Use cached company depreciation center unless the asset supplies one and take company depreciation series. The bulk variant maps every company name to its own cached center and series without asset overrides.

**Conditions**

- Use cached company depreciation center unless the asset supplies one and take company depreciation series.
- The bulk variant maps every company name to its own cached center and series without asset overrides.

**Steps**

1. Resolve accumulated and expense sides by category and company.
2. Use cached company depreciation center unless the asset supplies one and take company depreciation series.
3. The bulk variant maps every company name to its own cached center and series without asset overrides.

**Evidence** [depreciation.py L144–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L144-L152) `get_credit_debit_accounts_for_asset`; [depreciation.py L155–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L155-L160) `get_depreciation_cost_center_and_series`; [depreciation.py L163–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L163-L174) `get_depr_cost_center_and_series`

---

<a id="e-assets-084"></a>

### E-ASSETS-084 · Manual booking access

`permission` · trigger `api:erpnext.assets.doctype.asset.depreciation.make_depreciation_entry` · applies to Asset · confidence high

Load schedule and pass date, optional range and dimension inputs unchanged to internal booking after all authorization checks.

**Conditions**

- Load schedule and pass date, optional range and dimension inputs unchanged to internal booking after all authorization checks.
- Missing schedule write denies booking.
- Missing linked asset write denies booking.
- Missing journal submit denies booking.

**Refused when**

- Missing schedule write denies booking.
- Missing linked asset write denies booking.
- Missing journal submit denies booking.

**Edge cases**

- Load schedule and pass date, optional range and dimension inputs unchanged to internal booking after all authorization checks.

**Evidence** [depreciation.py L177–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L177-L192) `make_depreciation_entry`

---

<a id="e-assets-085"></a>

### E-ASSETS-085 · Range processing

`automation` · trigger `called-by:_make_depreciation_entry` · applies to Asset · confidence high

Default date to today. Load schedule and asset, resolve accounts, center, series and supplied nonempty dimensions or standard checks. Iterate zero-based start inclusive to end exclusive, using zero and row count respectively for falsy bounds. Continue after row failures retaining the last exception. Reload asset and refresh status. Only without error mark Successful and return reloaded schedule.

**Conditions**

- Continue after row failures retaining the last exception.
- Only without error mark Successful and return reloaded schedule.
- Any row failure propagates the last posting exception after the loop.

**Steps**

1. Default date to today.
2. Load schedule and asset, resolve accounts, center, series and supplied nonempty dimensions or standard checks.
3. Iterate zero-based start inclusive to end exclusive, using zero and row count respectively for falsy bounds.
4. Continue after row failures retaining the last exception.
5. Reload asset and refresh status.
6. Only without error mark Successful and return reloaded schedule.

**Refused when**

- Any row failure propagates the last posting exception after the loop.

**Edge cases**

- Iterate zero-based start inclusive to end exclusive, using zero and row count respectively for falsy bounds.
- Because the last failure is raised after the loop, the automatic batch rolls back the whole range, including rows that had posted successfully in it.

**Evidence** [depreciation.py L195–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L195-L238) `_make_depreciation_entry`; [depreciation.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L68-L70) `book_depreciation_entries`

**Tests cited** `TestAssetDepreciationSchedule.test_index_range_does_not_repost_booked_or_future_rows`

---

<a id="e-assets-086"></a>

### E-ASSETS-086 · Depreciation journal

`automation` · trigger `called-by:_make_journal_entry_for_depreciation` · applies to Asset · confidence high

Skip linked or later than cutoff terms. Otherwise create a Depreciation Entry dated at term with optional series, asset company, schedule book and remark identifying asset and amount. Append credit before debit. Save bypassing permissions and submit only without workflow.

**Conditions**

- Skip linked or later than cutoff terms.
- Otherwise create a Depreciation Entry dated at term with optional series, asset company, schedule book and remark identifying asset and amount.
- Append credit before debit.
- Save bypassing permissions and submit only without workflow.

**Steps**

1. Skip linked or later than cutoff terms.
2. Otherwise create a Depreciation Entry dated at term with optional series, asset company, schedule book and remark identifying asset and amount.
3. Append credit before debit.
4. Save bypassing permissions and submit only without workflow.

**Edge cases**

- Skip linked or later than cutoff terms.
- Otherwise create a Depreciation Entry dated at term with optional series, asset company, schedule book and remark identifying asset and amount.
- When Journal Entry has a workflow the entry stays a draft; the schedule row is linked only on journal submission, so a later run would treat the row as still unbooked.

**Evidence** [depreciation.py L241–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L241-L269) `_make_journal_entry_for_depreciation`; [depreciation.py L272–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L272-L282) `setup_journal_entry_metadata`; [journal_entry.py L463–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L463-L463) `JournalEntry.update_journal_entry_link_on_depr_schedule`

**Tests cited** `TestDepreciationBasics.test_post_depreciation_entries`

---

<a id="e-assets-087"></a>

### E-ASSETS-087 · Posting dimensions

`defaulting` · trigger `called-by:get_credit_and_debit_entry` · applies to Asset · confidence high

Reference the asset and apply chosen center to both lines. For each supplied dimension or enabled dimension joined to its company detail, copy truthy asset value to both. Otherwise apply only matching company defaults when mandatory for balance sheet on credit or profit and loss on debit. Other fields remain unset.

**Conditions**

- For each supplied dimension or enabled dimension joined to its company detail, copy truthy asset value to both.
- Otherwise apply only matching company defaults when mandatory for balance sheet on credit or profit and loss on debit.

**Steps**

1. Reference the asset and apply chosen center to both lines.
2. For each supplied dimension or enabled dimension joined to its company detail, copy truthy asset value to both.
3. Otherwise apply only matching company defaults when mandatory for balance sheet on credit or profit and loss on debit.
4. Other fields remain unset.

**Edge cases**

- Otherwise apply only matching company defaults when mandatory for balance sheet on credit or profit and loss on debit.
- The balance sheet flag is applied to the credit line and the profit and loss flag to the debit line, even when an income type expense account swaps which account is on each side.

**Evidence** [depreciation.py L285–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L285-L314) `get_credit_and_debit_entry`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `<module>`

**Tests cited** `TestDepreciationBasics.test_depreciation_ignores_dimension_defaults_of_other_companies`

---

<a id="e-assets-088"></a>

### E-ASSETS-088 · Expense root direction

`posting` · trigger `called-by:get_credit_and_debit_entry` · applies to Asset · confidence high

Use term amount on both sides in account currency. Read the configured expense account root. Expense debits that account and credits accumulated depreciation. Income reverses those roles.

**Conditions**

- Any other root requires an income or expense account.

**Steps**

1. Use term amount on both sides in account currency.
2. Read the configured expense account root.
3. Expense debits that account and credits accumulated depreciation.
4. Income reverses those roles.

**Refused when**

- Any other root requires an income or expense account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expense or accumulated for income | accumulated or income | term amount in account currency | Cancel linked journal |

**Evidence** [depreciation.py L285–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L285-L302) `get_credit_and_debit_entry`; [depreciation.py L317–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L317-L329) `get_credit_and_debit_accounts`

**Tests cited** `TestDepreciationBasics.test_depr_entry_posting_when_depr_expense_account_is_an_expense_account`, `TestDepreciationBasics.test_depr_entry_posting_when_depr_expense_account_is_an_income_account`, `TestDepreciationBasics.test_gle_made_by_depreciation_entries`

---

<a id="e-assets-089"></a>

### E-ASSETS-089 · Journal writeback

`state` · trigger `on_submit` · applies to Asset · confidence high

Only depreciation journal lines referencing a named asset with expense root and truthy debit reduce value. For calculated assets link first unlinked active term in journal book matching posting date and amount at debit precision. Even without a match subtract debit from matching book or first and synchronize header. Otherwise subtract directly from header. Refresh status and counts.

**Conditions**

- Only depreciation journal lines referencing a named asset with expense root and truthy debit reduce value.
- Even without a match subtract debit from matching book or first and synchronize header.
- Otherwise subtract directly from header.

**Steps**

1. Only depreciation journal lines referencing a named asset with expense root and truthy debit reduce value.
2. For calculated assets link first unlinked active term in journal book matching posting date and amount at debit precision.
3. Even without a match subtract debit from matching book or first and synchronize header.
4. Otherwise subtract directly from header.
5. Refresh status and counts.

**Edge cases**

- Otherwise subtract directly from header.

**Evidence** [depreciation.py L265–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L265-L269) `_make_journal_entry_for_depreciation`; [depreciation.py L272–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L272-L275) `setup_journal_entry_metadata`; [journal_entry.py L418–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L418-L464) `<module>`

**Tests cited** `TestDepreciationBasics.test_depr_schedule_link_matches_at_currency_precision`, `TestDepreciationBasics.test_manual_depreciation_entry_links_depreciation_schedule`

---

<a id="e-assets-090"></a>

### E-ASSETS-090 · Journal cancellation

`state` · trigger `on_cancel` · applies to Asset · confidence high

On cancelling a depreciation journal with named asset reference, expense root and nonzero debit, add debit back to header for manual assets. For calculated assets clear first matching journal link across active books and restore that row, falling back to journal book or first when unmatched. Persist book and synchronize header. Refresh status and counts.

**Conditions**

- On cancelling a depreciation journal with named asset reference, expense root and nonzero debit, add debit back to header for manual assets.
- For calculated assets clear first matching journal link across active books and restore that row, falling back to journal book or first when unmatched.

**Steps**

1. On cancelling a depreciation journal with named asset reference, expense root and nonzero debit, add debit back to header for manual assets.
2. For calculated assets clear first matching journal link across active books and restore that row, falling back to journal book or first when unmatched.
3. Persist book and synchronize header.
4. Refresh status and counts.

**Evidence** [depreciation.py L265–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L265-L269) `_make_journal_entry_for_depreciation`; [depreciation.py L272–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L272-L275) `setup_journal_entry_metadata`; [journal_entry.py L549–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L549-L594) `<module>`

**Tests cited** `TestDepreciationBasics.test_depreciation_entry_cancellation`

---

<a id="e-assets-091"></a>

### E-ASSETS-091 · Failure notification

`automation` · trigger `called-by:set_depr_entry_posting_status_for_failed_assets` · applies to Asset · confidence high

Mark each failed asset Failed. Email users in configured role or Accounts Manager, falling back to System Manager when no recipients. Include comma-separated asset links and error log links in supplied order and request support follow-up.

**Conditions**

- Email users in configured role or Accounts Manager, falling back to System Manager when no recipients.

**Steps**

1. Mark each failed asset Failed.
2. Email users in configured role or Accounts Manager, falling back to System Manager when no recipients.
3. Include comma-separated asset links and error log links in supplied order and request support follow-up.

**Settings**

- Accounts Settings `role_to_notify_on_depreciation_failure` chooses first recipient group.

**Edge cases**

- Email users in configured role or Accounts Manager, falling back to System Manager when no recipients.

**Evidence** [depreciation.py L332–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L332-L334) `set_depr_entry_posting_status_for_failed_assets`; [depreciation.py L337–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L337-L351) `notify_depr_entry_posting_error`; [depreciation.py L354–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L354-L362) `get_comma_separated_links`; [depreciation.py L365–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L365-L380) `get_message_for_depr_entry_posting_error`

---

<a id="e-assets-092"></a>

### E-ASSETS-092 · Scrap sequence

`validation` · trigger `api:erpnext.assets.doctype.asset.depreciation.scrap_asset` · applies to Asset · confidence high

Require asset write and journal submit. Persist disposal date parsed from input or today before validating state and date. Depreciate with linked scrap note, reload and create disposal journal.

**Conditions**

- Require asset write and journal submit.
- Persist disposal date parsed from input or today before validating state and date.
- Depreciate with linked scrap note, reload and create disposal journal.
- Asset write denial prevents scrap.
- Journal submission denial prevents scrap.
- Unsubmitted asset requires submission.
- Cancelled, Sold, Scrapped or Capitalized blocks scrap by state.

**Steps**

1. Require asset write and journal submit.
2. Persist disposal date parsed from input or today before validating state and date.
3. Depreciate with linked scrap note, reload and create disposal journal.

**Refused when**

- Asset write denial prevents scrap.
- Journal submission denial prevents scrap.
- Unsubmitted asset requires submission.
- Cancelled, Sold, Scrapped or Capitalized blocks scrap by state.

**Evidence** [depreciation.py L383–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L383-L395) `scrap_asset`; [depreciation.py L398–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L398-L404) `validate_asset_for_scrap`; [depreciation.py L445–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L445-L448) `get_note_for_scrap`

**Tests cited** `TestAsset.test_scrap_asset`, `TestAsset.test_scrap_asset_needs_journal_entry_permission`

---

<a id="e-assets-093"></a>

### E-ASSETS-093 · Scrap chronology

`validation` · trigger `called-by:validate_scrap_date` · applies to Asset · confidence high

Allow dates from purchase through today inclusive. For calculated depreciation also compare latest booked date across books, exempting purchase day.

**Conditions**

- Future scrap is refused.
- Prepurchase scrap requires a later date.
- After purchase but earlier than latest booked depreciation fails the posting bound.

**Steps**

1. Allow dates from purchase through today inclusive.
2. For calculated depreciation also compare latest booked date across books, exempting purchase day.

**Refused when**

- Future scrap is refused.
- Prepurchase scrap requires a later date.
- After purchase but earlier than latest booked depreciation fails the posting bound.

**Evidence** [depreciation.py L407–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L407-L420) `validate_scrap_date`

**Tests cited** `TestAsset.test_scrap_asset`

---

<a id="e-assets-094"></a>

### E-ASSETS-094 · Latest booking

`integration` · trigger `called-by:get_last_depreciation_date` · applies to Asset · confidence high

Join submitted asset schedules to terms with journal link unequal to empty string, restricting book only for truthy input. Return first date in descending schedule date order with limit one or nothing.

**Conditions**

- Join submitted asset schedules to terms with journal link unequal to empty string, restricting book only for truthy input.
- Return first date in descending schedule date order with limit one or nothing.

**Steps**

1. Join submitted asset schedules to terms with journal link unequal to empty string, restricting book only for truthy input.
2. Return first date in descending schedule date order with limit one or nothing.

**Edge cases**

- Join submitted asset schedules to terms with journal link unequal to empty string, restricting book only for truthy input.

**Evidence** [depreciation.py L423–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L423-L442) `get_last_depreciation_date`

**Tests cited** `TestAssetValueAdjustment.test_last_booked_depreciation_of_another_finance_book_is_ignored`

---

<a id="e-assets-095"></a>

### E-ASSETS-095 · Scrap voucher

`automation` · trigger `called-by:create_journal_entry_for_scrap` · applies to Asset · confidence high

Create an Asset Disposal journal with company depreciation series, scrap date, company and asset remark. Pass scrap date positionally as the second disposal argument. Reference asset on every line. Save ignoring permissions and submit only without workflow. On disposal journal processing persist posting date and journal link and recompute status once per named asset. Log scrap and show voucher link even with workflow.

**Conditions**

- Create an Asset Disposal journal with company depreciation series, scrap date, company and asset remark.
- Save ignoring permissions and submit only without workflow.
- Log scrap and show voucher link even with workflow.

**Steps**

1. Create an Asset Disposal journal with company depreciation series, scrap date, company and asset remark.
2. Pass scrap date positionally as the second disposal argument.
3. Reference asset on every line.
4. Save ignoring permissions and submit only without workflow.
5. On disposal journal processing persist posting date and journal link and recompute status once per named asset.
6. Log scrap and show voucher link even with workflow.

**Evidence** [depreciation.py L451–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L451-L473) `create_journal_entry_for_scrap`; [journal_entry.py L466–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L466-L485) `<module>`

**Tests cited** `TestAsset.test_scrap_asset`

---

<a id="e-assets-096"></a>

### E-ASSETS-096 · Restore sequence

`state` · trigger `api:erpnext.assets.doctype.asset.depreciation.restore_asset` · applies to Asset · confidence high

Require asset write then reverse qualifying disposal depreciation, reset schedules with a restoration note, clear disposal date and journal link before cancelling the saved journal, refresh status and log restoration.

**Conditions**

- Require asset write then reverse qualifying disposal depreciation, reset schedules with a restoration note, clear disposal date and journal link before cancelling the saved journal, refresh status and log restoration.
- Missing write denies restoration.
- Without scrap journal the asset cannot be restored.

**Refused when**

- Missing write denies restoration.
- Without scrap journal the asset cannot be restored.

**Evidence** [depreciation.py L476–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L476-L487) `restore_asset`; [depreciation.py L490–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L490-L493) `get_note_for_restore`; [depreciation.py L496–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L496-L501) `cancel_journal_entry_for_scrap`

**Tests cited** `TestAsset.test_invoice_paid_after_asset_restore`

---

<a id="e-assets-097"></a>

### E-ASSETS-097 · Disposal cutoff

`automation` · trigger `called-by:depreciate_asset` · applies to Asset · confidence high

Only calculated assets reschedule using disposal date and notes, book through disposal on each active book, reload and invoke regional cancellation which does nothing by default. Reset instead reschedules without disposal and updates booked counts only for calculated assets.

**Conditions**

- Only calculated assets reschedule using disposal date and notes, book through disposal on each active book, reload and invoke regional cancellation which does nothing by default.
- Reset instead reschedules without disposal and updates booked counts only for calculated assets.

**Steps**

1. Only calculated assets reschedule using disposal date and notes, book through disposal on each active book, reload and invoke regional cancellation which does nothing by default.
2. Reset instead reschedules without disposal and updates booked counts only for calculated assets.

**Edge cases**

- Reset instead reschedules without disposal and updates booked counts only for calculated assets.
- Rescheduling on disposal skips books whose value after depreciation is already at or below the expected value after useful life.

**Open questions**

- Booking on disposal passes the result list of the schedule name lookup, not a name, to the booking function; how the framework loads a document from that list, or from an empty list when a book has no Active schedule, was not traced.

**Evidence** [depreciation.py L504–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L504-L514) `depreciate_asset`; [depreciation.py L518–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L518-L522) `cancel_depreciation_entries`; [depreciation.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L138-L141) `make_depreciation_entry_on_disposal`; [depreciation.py L525–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L525-L528) `reset_depreciation_schedule`; [asset_depreciation_schedule.py L244–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L244-L248) `reschedule_depreciation`

**Tests cited** `TestAssetDepreciationSchedule.test_depreciation_schedule_after_sale_of_asset`

---

<a id="e-assets-098"></a>

### E-ASSETS-098 · India disposal cancellation

`automation` · trigger `called-by:cancel_depreciation_entries` · applies to Asset · India-specific · confidence high

When the company's region is served by the India Compliance override, disposing of an asset also removes the depreciation of the disposal year from tax books. The override takes the start date of the fiscal year containing the disposal date, without passing a company. For each finance book of the asset that has a name and is marked `for_income_tax`, it cancels every journal entry linked from the Active schedule rows dated on or after that start date, with no upper date limit. Outside that region the hook does nothing.

**Conditions**

- The region is the country of the flagged company, else the flagged or system country, and the last installed override wins.

**Settings**

- Finance Book `for_income_tax` selects books.

**Edge cases**

- Books without a name or without the tax flag are skipped.
- A tax book without an Active schedule is not guarded against and would fail.

**Evidence** [depreciation.py L518–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L518-L522) `cancel_depreciation_entries`; [__init__.py L121–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L155) `<module>`; [hooks.py L378–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L412) `<module>`; [asset_depreciation_schedule.py L120–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L120-L141) `<module>`

---

<a id="e-assets-099"></a>

### E-ASSETS-099 · Select reversal terms

`state` · trigger `called-by:reverse_depreciation_entry_made_on_disposal` · applies to Asset · confidence high

Skip missing or empty active schedules. For each linked term exactly on disposal, reverse only for future disposal or off-cycle date. Original date is start plus zero-based index times integer frequency in months, restoring month end if start was month end. Update each reversed book then synchronize header.

**Conditions**

- Skip missing or empty active schedules.
- For each linked term exactly on disposal, reverse only for future disposal or off-cycle date.
- Original date is start plus zero-based index times integer frequency in months, restoring month end if start was month end.

**Steps**

1. Skip missing or empty active schedules.
2. For each linked term exactly on disposal, reverse only for future disposal or off-cycle date.
3. Original date is start plus zero-based index times integer frequency in months, restoring month end if start was month end.
4. Update each reversed book then synchronize header.

**Edge cases**

- Skip missing or empty active schedules.
- Original date is start plus zero-based index times integer frequency in months, restoring month end if start was month end.

**Evidence** [depreciation.py L531–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L531-L545) `reverse_depreciation_entry_made_on_disposal`; [depreciation.py L548–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L548-L563) `disposal_was_made_on_original_schedule_date`; [depreciation.py L566–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L566-L570) `disposal_happens_in_the_future`

**Tests cited** `TestAssetDepreciationSchedule.test_depreciation_on_return_of_sold_asset`

---

<a id="e-assets-100"></a>

### E-ASSETS-100 · Restore reversal journal

`posting` · trigger `called-by:create_reverse_depreciation_entry` · applies to Asset · confidence high

Map submitted journal ignoring permissions, retaining series, currency, exchange rate and reversal link while swapping both debit and credit measures. Date today, reference asset on every row and submit without permission checks under reverse depreciation flag, always clearing flag afterwards.

**Conditions**

- Map submitted journal ignoring permissions, retaining series, currency, exchange rate and reversal link while swapping both debit and credit measures.
- Date today, reference asset on every row and submit without permission checks under reverse depreciation flag, always clearing flag afterwards.
- A reversal source must instead be cancelled.
- An existing submitted reversal prevents duplication.
- Workflow requires temporary disabling.

**Steps**

1. Map submitted journal ignoring permissions, retaining series, currency, exchange rate and reversal link while swapping both debit and credit measures.
2. Date today, reference asset on every row and submit without permission checks under reverse depreciation flag, always clearing flag afterwards.

**Refused when**

- A reversal source must instead be cancelled.
- An existing submitted reversal prevents duplication.
- Workflow requires temporary disabling.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | former credit | former debit | original base and account amounts | Linked reverse journal |

**Evidence** [depreciation.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L573-L597) `create_reverse_depreciation_entry`; [journal_entry.py L1851–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1851-L1903) `<module>`

---

<a id="e-assets-101"></a>

### E-ASSETS-101 · Restore book value

`calculation` · trigger `called-by:update_value_after_depreciation_on_asset_restore` · applies to Asset · confidence high

Clear the schedule term journal link without changing modified timestamp. Add first reversal line account currency debit or, if falsy, credit to book carrying value, round to carrying field precision and persist.

**Conditions**

- Clear the schedule term journal link without changing modified timestamp.
- Add first reversal line account currency debit or, if falsy, credit to book carrying value, round to carrying field precision and persist.

**Steps**

1. Clear the schedule term journal link without changing modified timestamp.
2. Add first reversal line account currency debit or, if falsy, credit to book carrying value, round to carrying field precision and persist.

**Formula**

Restored value = rounded sum of prior value and first reversal amount

**Evidence** [depreciation.py L600–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L600-L606) `update_value_after_depreciation_on_asset_restore`; [depreciation.py L609–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L609-L613) `get_depreciation_amount_in_je`

---

<a id="e-assets-102"></a>

### E-ASSETS-102 · Regain lines

`posting` · trigger `called-by:get_gl_entries_on_asset_regain` · applies to Asset · confidence high

At supplied date or today debit fixed gross and credit accumulated even if zero. Compute absolute carrying less absolute sale (default zero). For nonzero difference debit disposal for negative or credit for positive. Apply both voucher identifiers to all rows only when both supplied.

**Conditions**

- At supplied date or today debit fixed gross and credit accumulated even if zero.
- Apply both voucher identifiers to all rows only when both supplied.

**Steps**

1. At supplied date or today debit fixed gross and credit accumulated even if zero.
2. Compute absolute carrying less absolute sale (default zero).
3. For nonzero difference debit disposal for negative or credit for positive.
4. Apply both voucher identifiers to all rows only when both supplied.

**Edge cases**

- At supplied date or today debit fixed gross and credit accumulated even if zero.
- Compute absolute carrying less absolute sale (default zero).
- For nonzero difference debit disposal for negative or credit for positive.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | fixed gross and negative difference | accumulated and positive difference | absolute amounts identical in account and base currency at depreciation center | Counterpart to disposal |

**Evidence** [depreciation.py L616–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L616-L673) `get_gl_entries_on_asset_regain`; [depreciation.py L842–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L842-L860) `get_profit_gl_entries`

**Tests cited** `TestAsset.test_sale_return_reverses_sale_gl`

---

<a id="e-assets-103"></a>

### E-ASSETS-103 · Disposal lines

`posting` · trigger `called-by:get_gl_entries_on_asset_disposal` · applies to Asset · confidence high

At supplied date or today credit fixed gross and debit only nonzero accumulated depreciation. Subtract numeric carrying from numeric sale (default zero). Debit negative difference or credit positive difference to disposal, skipping zero. Override voucher type and number together only when both supplied. Scrap passes date as sale amount so numeric conversion of date gives zero.

**Conditions**

- At supplied date or today credit fixed gross and debit only nonzero accumulated depreciation.
- Debit negative difference or credit positive difference to disposal, skipping zero.
- Override voucher type and number together only when both supplied.

**Steps**

1. At supplied date or today credit fixed gross and debit only nonzero accumulated depreciation.
2. Subtract numeric carrying from numeric sale (default zero).
3. Debit negative difference or credit positive difference to disposal, skipping zero.
4. Override voucher type and number together only when both supplied.
5. Scrap passes date as sale amount so numeric conversion of date gives zero.

**Edge cases**

- Subtract numeric carrying from numeric sale (default zero).
- Debit negative difference or credit positive difference to disposal, skipping zero.
- Scrap passes date as sale amount so numeric conversion of date gives zero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | accumulated and loss | fixed and gain | absolute amounts same in account and base currency at depreciation center | Regain or cancel scrap journal |

**Evidence** [depreciation.py L676–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L676-L737) `get_gl_entries_on_asset_disposal`; [depreciation.py L842–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L842-L860) `get_profit_gl_entries`; [depreciation.py L461–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L461-L463) `create_journal_entry_for_scrap`

**Tests cited** `TestAsset.test_gle_made_by_asset_sale`, `TestAsset.test_disposal_credits_revalued_asset_value`

---

<a id="e-assets-104"></a>

### E-ASSETS-104 · Gross and accumulated

`calculation` · trigger `called-by:get_asset_details` · applies to Asset · confidence high

Use supplied nonempty disposal snapshot or fetch requested carrying value and gross. For gross take header adjustment without calculation or first book matching request (first if unspecified, zero adjustment if missing). Resolve category depreciation accounts and company disposal pair before preferring asset center.

**Conditions**

- For gross take header adjustment without calculation or first book matching request (first if unspecified, zero adjustment if missing).
- Resolve category depreciation accounts and company disposal pair before preferring asset center.

**Steps**

1. Use supplied nonempty disposal snapshot or fetch requested carrying value and gross.
2. For gross take header adjustment without calculation or first book matching request (first if unspecified, zero adjustment if missing).
3. Resolve category depreciation accounts and company disposal pair before preferring asset center.

**Edge cases**

- For gross take header adjustment without calculation or first book matching request (first if unspecified, zero adjustment if missing).

**Formula**

Gross = round(net + additional + adjustment). Accumulated = round(gross − carrying). Both use net precision

**Evidence** [depreciation.py L740–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L740-L763) `get_asset_details`; [depreciation.py L766–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L766-L771) `get_asset_disposal_values`; [depreciation.py L774–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L774-L781) `get_gross_asset_value`; [depreciation.py L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L784-L793) `get_value_adjustment_amount`

**Tests cited** `TestAsset.test_disposal_credits_revalued_asset_value`

---

<a id="e-assets-105"></a>

### E-ASSETS-105 · Depreciation accounts

`defaulting` · trigger `called-by:get_depreciation_accounts` · applies to Asset · confidence high

Read category nondepreciable flag and one account row by category and company. Always require fixed account. Unless nondepreciable, fill absent accumulated and expense independently from cached company values.

**Conditions**

- Always require fixed account.
- Unless nondepreciable, fill absent accumulated and expense independently from cached company values.
- No fixed account requires category configuration.
- Either depreciation account still absent for depreciable category requires company or category setup.

**Steps**

1. Read category nondepreciable flag and one account row by category and company.
2. Always require fixed account.
3. Unless nondepreciable, fill absent accumulated and expense independently from cached company values.

**Refused when**

- No fixed account requires category configuration.
- Either depreciation account still absent for depreciable category requires company or category setup.

**Edge cases**

- Unless nondepreciable, fill absent accumulated and expense independently from cached company values.

**Evidence** [depreciation.py L796–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L796-L839) `get_depreciation_accounts`

---

<a id="e-assets-106"></a>

### E-ASSETS-106 · Disposal defaults

`permission` · trigger `api:erpnext.assets.doctype.asset.depreciation.get_disposal_account_and_cost_center` · applies to Asset · confidence high

Public lookup requires company read. Internal lookup returns cached company disposal account then depreciation center, requiring both even if asset has a center.

**Conditions**

- Public lookup requires company read.
- Internal lookup returns cached company disposal account then depreciation center, requiring both even if asset has a center.
- Company read denial blocks public lookup.
- Absent disposal account requires company gain or loss setup.
- Absent depreciation center requires company setup.

**Steps**

1. Public lookup requires company read.
2. Internal lookup returns cached company disposal account then depreciation center, requiring both even if asset has a center.

**Refused when**

- Company read denial blocks public lookup.
- Absent disposal account requires company gain or loss setup.
- Absent depreciation center requires company setup.

**Evidence** [depreciation.py L863–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L863-L866) `get_disposal_account_and_cost_center`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

---

<a id="e-assets-107"></a>

### E-ASSETS-107 · Disposal preview bounds

`validation` · trigger `api:erpnext.assets.doctype.asset.depreciation.get_value_after_depreciation_on_disposal_date` · applies to Asset · confidence high

Public preview requires asset read. Composite components return numeric header after checking purchase date. Others check availability date, returning net less opening on that exact day even without calculation. Later noncalculating assets return numeric header.

**Conditions**

- Public preview requires asset read.
- Composite components return numeric header after checking purchase date.
- Others check availability date, returning net less opening on that exact day even without calculation.
- Asset read denial blocks preview.
- Disposal before the applicable date reports the violated bound.

**Steps**

1. Public preview requires asset read.
2. Composite components return numeric header after checking purchase date.
3. Others check availability date, returning net less opening on that exact day even without calculation.
4. Later noncalculating assets return numeric header.

**Refused when**

- Asset read denial blocks preview.
- Disposal before the applicable date reports the violated bound.

**Evidence** [depreciation.py L882–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L882-L889) `get_value_after_depreciation_on_disposal_date`; [depreciation.py L892–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L892-L910) `calculate_value_after_depreciation_on_disposal_date`; [depreciation.py L932–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L932-L938) `validate_disposal_date`

---

<a id="e-assets-108"></a>

### E-ASSETS-108 · Disposal preview schedule

`calculation` · trigger `called-by:calculate_value_after_depreciation_on_disposal_date` · applies to Asset · confidence high

Select first matching requested book by child index or first by default. Build temporary schedule through disposal and take last accumulated amount without empty list protection.

**Conditions**

- Build temporary schedule through disposal and take last accumulated amount without empty list protection.

**Steps**

1. Select first matching requested book by child index or first by default.
2. Build temporary schedule through disposal and take last accumulated amount without empty list protection.

**Edge cases**

- Build temporary schedule through disposal and take last accumulated amount without empty list protection.
- The preview subtracts the accumulated depreciation from `net_purchase_amount` only, so additional asset cost and value adjustments are not in the result.

**Formula**

Preview = round(net − last accumulated, net precision)

**Evidence** [depreciation.py L911–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L911-L929) `calculate_value_after_depreciation_on_disposal_date`

---

<a id="e-assets-109"></a>

### E-ASSETS-109 · Activity insertion

`automation` · trigger `called-by:add_asset_activity` · applies to Asset Activity · confidence high

Insert activity for supplied asset and subject with current session user and current datetime, bypassing permission and link checks.

**Conditions**

- Insert activity for supplied asset and subject with current session user and current datetime, bypassing permission and link checks.

**Evidence** [asset_activity.py L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L27-L36) `add_asset_activity`

**Tests cited** `TestAssetActivity.test_deleting_draft_asset_removes_its_activity_and_schedule`

---

<a id="e-assets-110"></a>

### E-ASSETS-110 · Activity list

`permission` · trigger `called-by:get_permission_query_conditions` · applies to Asset Activity · confidence high

Use requested or session user. Administrator and users lacking Asset select get no extra query condition. Otherwise restrict activity to the permission-filtered asset name subquery for that user.

**Conditions**

- Otherwise restrict activity to the permission-filtered asset name subquery for that user.

**Steps**

1. Use requested or session user.
2. Administrator and users lacking Asset select get no extra query condition.
3. Otherwise restrict activity to the permission-filtered asset name subquery for that user.

**Edge cases**

- Administrator and users lacking Asset select get no extra query condition.
- Otherwise restrict activity to the permission-filtered asset name subquery for that user.

**Evidence** [asset_activity.py L39–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L39-L46) `get_permission_query_conditions`; [hooks.py L351–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L351-L351) `<module>`

**Tests cited** `TestAssetActivity.test_user_sees_only_the_activity_of_assets_they_can_read`

---

<a id="e-assets-111"></a>

### E-ASSETS-111 · Activity document

`permission` · trigger `called-by:has_permission` · applies to Asset Activity · confidence high

Regardless of operation type, deny without Asset select for specified or session user. Otherwise grant this check only if a permission-filtered asset list finds the linked name with limit one.

**Conditions**

- Regardless of operation type, deny without Asset select for specified or session user.
- Otherwise grant this check only if a permission-filtered asset list finds the linked name with limit one.
- Missing select or invisible linked asset denies activity access.

**Steps**

1. Regardless of operation type, deny without Asset select for specified or session user.
2. Otherwise grant this check only if a permission-filtered asset list finds the linked name with limit one.

**Refused when**

- Missing select or invisible linked asset denies activity access.

**Edge cases**

- Otherwise grant this check only if a permission-filtered asset list finds the linked name with limit one.

**Evidence** [asset_activity.py L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L49-L54) `has_permission`; [hooks.py L375–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L375-L375) `<module>`

**Tests cited** `TestAssetActivity.test_user_sees_only_the_activity_of_assets_they_can_read`

---

<a id="e-assets-112"></a>

### E-ASSETS-112 · Capitalization validation

`validation` · trigger `validate` · applies to Asset Capitalization · confidence medium

Check posting time and fill defaults before target, stock, asset, duplicate, disposal and service checks. Refresh warehouses and assets, total then title by target name or item code. Shared inventory dimension validation skips cancelled records and scans only items, `packed_items` and `supplied_items`, so misses `stock_items` here. On update with stock request serial and batch bundles.

**Conditions**

- Check posting time and fill defaults before target, stock, asset, duplicate, disposal and service checks.
- Shared inventory dimension validation skips cancelled records and scans only items, `packed_items` and `supplied_items`, so misses `stock_items` here.
- On update with stock request serial and batch bundles.

**Steps**

1. Check posting time and fill defaults before target, stock, asset, duplicate, disposal and service checks.
2. Refresh warehouses and assets, total then title by target name or item code.
3. Shared inventory dimension validation skips cancelled records and scans only items, `packed_items` and `supplied_items`, so misses `stock_items` here.
4. On update with stock request serial and batch bundles.

**Edge cases**

- Shared inventory dimension validation skips cancelled records and scans only items, `packed_items` and `supplied_items`, so misses `stock_items` here.

**Open questions**

- What additional restrictions apply through inherited time and bundle handling.

**Evidence** [asset_capitalization.py L92–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L92-L108) `AssetCapitalization.validate`; [asset_capitalization.py L110–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L110-L112) `AssetCapitalization.on_update`; [asset_capitalization.py L153–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L153-L154) `AssetCapitalization.set_title`; [stock_controller.py L1706–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1716) `<module>`

---

<a id="e-assets-113"></a>

### E-ASSETS-113 · Source rows are required only at submission

`automation` · trigger `before_submit` · applies to Asset Capitalization · confidence high

Before an Asset Capitalization is submitted, at least one of the consumed stock items (`stock_items`), consumed assets (`asset_items`) or service items (`service_items`) tables must have a row. The check runs only before submission, not on ordinary validation, so a draft with all three tables empty can be saved. On submission the document then builds bundles from the legacy serial and batch fields, updates the stock ledger (`update_stock_ledger`), disposes the consumed assets (`dispose_consumed_assets`), posts the accounts (`make_gl_entries`), requests the repost of later stock and accounting entries (`repost_future_sle_and_gle`) and updates the target asset (`update_target_asset`), in that order.

**Conditions**

- The check runs in the before-submit step.

**Refused when**

- Submission is refused when the stock item, asset item and service item tables are all empty; the user is told that one of the three is mandatory.

**Evidence** [asset_capitalization.py L114–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L114-L115) `AssetCapitalization.before_submit`; [asset_capitalization.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L118-L124) `AssetCapitalization.on_submit`; [asset_capitalization.py L357–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L357-L363) `AssetCapitalization.validate_source_mandatory`

**Tests cited** `TestAssetCapitalization.test_capitalize_only_service_item`

---

<a id="e-assets-114"></a>

### E-ASSETS-114 · Cancel capitalization

`state` · trigger `on_cancel` · applies to Asset Capitalization · confidence high

Before cancel load target and cancel only if submitted marking initiating capitalization. Ignore links to general and stock ledger entries, valuation repost, serial and batch bundle, asset and movement. Update stock then accounts, request future repost, restore consumed assets then update target.

**Conditions**

- Before cancel load target and cancel only if submitted marking initiating capitalization.

**Steps**

1. Before cancel load target and cancel only if submitted marking initiating capitalization.
2. Ignore links to general and stock ledger entries, valuation repost, serial and batch bundle, asset and movement.
3. Update stock then accounts, request future repost, restore consumed assets then update target.

**Evidence** [asset_capitalization.py L126–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L126-L127) `AssetCapitalization.before_cancel`; [asset_capitalization.py L129–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L129-L136) `AssetCapitalization.cancel_target_asset`; [asset_capitalization.py L138–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L138-L151) `AssetCapitalization.on_cancel`

**Tests cited** `TestAssetCapitalization.test_capitalization_and_submitted_target_asset_are_cancelled_together`

---

<a id="e-assets-115"></a>

### E-ASSETS-115 · Fill missing fields

`defaulting` · trigger `called-by:AssetCapitalization.set_missing_values` · applies to Asset Capitalization · confidence high

Apply target item then target asset defaults, stock rows then grouped valuation, asset rows and service rows. Overlay each row on header restoring parent type and name and using row book or parent for assets. Write only recognized falsy fields except always replace target and row item and asset names, stock unit, fixed account and valuation rate when returned. Validation argument does not change this.

**Conditions**

- Write only recognized falsy fields except always replace target and row item and asset names, stock unit, fixed account and valuation rate when returned.

**Steps**

1. Apply target item then target asset defaults, stock rows then grouped valuation, asset rows and service rows.
2. Overlay each row on header restoring parent type and name and using row book or parent for assets.
3. Write only recognized falsy fields except always replace target and row item and asset names, stock unit, fixed account and valuation rate when returned.
4. Validation argument does not change this.

**Evidence** [asset_capitalization.py L156–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L156-L198) `AssetCapitalization.set_missing_values`; [asset_capitalization.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L38-L46) `<module>`

---

<a id="e-assets-116"></a>

### E-ASSETS-116 · Shared stock valuation

`calculation` · trigger `called-by:AssetCapitalization.split_valuation_rate_for_grouped_stock_items` · applies to Asset Capitalization · confidence high

Group eligible rows with item and warehouse by that pair. Skip singleton groups. In row order query rate for negative running stock quantity without missing-rate error. Compute cumulative value then subtract prior cumulative starting at zero. Divide by row quantity without precision or use zero for zero quantity. Write rate and recomputed amount at row precision.

**Conditions**

- Group eligible rows with item and warehouse by that pair.
- Skip singleton groups.
- In row order query rate for negative running stock quantity without missing-rate error.
- Divide by row quantity without precision or use zero for zero quantity.

**Steps**

1. Group eligible rows with item and warehouse by that pair.
2. Skip singleton groups.
3. In row order query rate for negative running stock quantity without missing-rate error.
4. Compute cumulative value then subtract prior cumulative starting at zero.
5. Divide by row quantity without precision or use zero for zero quantity.
6. Write rate and recomputed amount at row precision.

**Edge cases**

- Skip singleton groups.
- In row order query rate for negative running stock quantity without missing-rate error.
- Compute cumulative value then subtract prior cumulative starting at zero.
- Divide by row quantity without precision or use zero for zero quantity.

**Formula**

Rate = (cumulative quantity × cumulative rate − prior cumulative value) / row quantity

**Evidence** [asset_capitalization.py L200–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L200-L222) `AssetCapitalization.split_valuation_rate_for_grouped_stock_items`

**Tests cited** `TestAssetCapitalization.test_grouped_stock_item_rows_split_fifo_rate`, `TestAssetCapitalization.test_grouped_serial_no_rows_split_fifo_rate_without_serial_no_wise_valuation`

---

<a id="e-assets-117"></a>

### E-ASSETS-117 · Queue eligibility

`validation` · trigger `called-by:AssetCapitalization.is_valued_from_shared_queue` · applies to Asset Capitalization · confidence high

Include untracked rows without serial, batch or bundle. For other rows require cached serialized item with neither batch tracking nor serial-specific valuation.

**Conditions**

- Include untracked rows without serial, batch or bundle.
- For other rows require cached serialized item with neither batch tracking nor serial-specific valuation.

**Steps**

1. Include untracked rows without serial, batch or bundle.
2. For other rows require cached serialized item with neither batch tracking nor serial-specific valuation.

**Evidence** [asset_capitalization.py L224–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L224-L238) `AssetCapitalization.is_valued_from_shared_queue`

**Tests cited** `TestAssetCapitalization.test_grouped_serial_no_rows_split_fifo_rate_without_serial_no_wise_valuation`

---

<a id="e-assets-118"></a>

### E-ASSETS-118 · Item lifetime

`validation` · trigger `called-by:AssetCapitalization.validate_target_item` · applies to Asset Capitalization · confidence high

Require fixed asset target item. For it and other items sent to the shared check reread lifetime and disabled flag if end absent or disabled unknown. Ignore missing or all-zero end date.

**Conditions**

- Require fixed asset target item.
- For it and other items sent to the shared check reread lifetime and disabled flag if end absent or disabled unknown.
- Nonfixed target requires fixed item.
- A real end date through today rejects expired item.
- A disabled item cannot be used.

**Steps**

1. Require fixed asset target item.
2. For it and other items sent to the shared check reread lifetime and disabled flag if end absent or disabled unknown.
3. Ignore missing or all-zero end date.

**Refused when**

- Nonfixed target requires fixed item.
- A real end date through today rejects expired item.
- A disabled item cannot be used.

**Edge cases**

- For it and other items sent to the shared check reread lifetime and disabled flag if end absent or disabled unknown.
- Ignore missing or all-zero end date.

**Evidence** [asset_capitalization.py L240–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L240-L246) `AssetCapitalization.validate_target_item`; [asset_capitalization.py L365–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L365-L368) `AssetCapitalization.validate_item`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `<module>`

---

<a id="e-assets-119"></a>

### E-ASSETS-119 · Target eligibility

`validation` · trigger `called-by:AssetCapitalization.validate_target_asset` · applies to Asset Capitalization · confidence high

Read target name, item, company, state, document status and type by identifier. Require a draft composite matching item and company before accepting consumption.

**Conditions**

- Require a draft composite matching item and company before accepting consumption.
- Missing target requires asset selection.
- Noncomposite requires a composite target.
- Different item rejects asset association.
- Scrapped, Sold or Capitalized status blocks reuse.
- Submitted target requires draft.
- Cancelled target is unavailable.
- Different company blocks targeting.

**Steps**

1. Read target name, item, company, state, document status and type by identifier.
2. Require a draft composite matching item and company before accepting consumption.

**Refused when**

- Missing target requires asset selection.
- Noncomposite requires a composite target.
- Different item rejects asset association.
- Scrapped, Sold or Capitalized status blocks reuse.
- Submitted target requires draft.
- Cancelled target is unavailable.
- Different company blocks targeting.

**Evidence** [asset_capitalization.py L248–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L248-L273) `AssetCapitalization.validate_target_asset`; [asset_capitalization.py L370–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L370-L376) `AssetCapitalization.get_asset_for_validation`

**Tests cited** `TestAssetCapitalization.test_target_asset_is_mandatory`

---

<a id="e-assets-120"></a>

### E-ASSETS-120 · Stock source

`validation` · trigger `called-by:AssetCapitalization.validate_consumed_stock_item` · applies to Asset Capitalization · confidence high

For coded stock rows check cached stock classification then numeric quantity before lifetime validation. Ignore rows without code in this check.

**Conditions**

- For coded stock rows check cached stock classification then numeric quantity before lifetime validation.
- Ignore rows without code in this check.
- Nonstock classification requires stock item.
- Nonpositive quantity requires positive stock.

**Steps**

1. For coded stock rows check cached stock classification then numeric quantity before lifetime validation.
2. Ignore rows without code in this check.

**Refused when**

- Nonstock classification requires stock item.
- Nonpositive quantity requires positive stock.

**Evidence** [asset_capitalization.py L275–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L275-L286) `AssetCapitalization.validate_consumed_stock_item`

---
