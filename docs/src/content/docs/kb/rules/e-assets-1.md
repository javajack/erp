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

During validation the asset rounds `net_purchase_amount` and `opening_accumulated_depreciation`, each only when it has a non-zero or non-empty value, to the precision of its own field. Throughout these rules the server's numeric conversion (`flt`) removes commas from text and substitutes zero for a null value or a failed conversion. Integer conversion tries a whole number, then a truncated decimal number, then the supplied default or zero. Without a precision, decimal conversion does no rounding; with one, it uses the given rounding method or else the system setting.

**Conditions**

- During validation the asset rounds each truthy net purchase amount and opening accumulated depreciation to its own field precision.
- Without precision, float conversion does no rounding.
- With precision, use the specified method or system choice.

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

**Formula**

Rounded field = configured rounding of input to field precision

**Evidence** [asset.py L509–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L509-L516) `Asset.validate_precision`; [data.py L1123–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1192) `<module>`; [data.py L1242–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1337) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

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

**Audit** round 3 (after the re-read): faithful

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

When an asset is validated, the linked Purchase Receipt is inspected first and then the linked Purchase Invoice, each only if it is named on the asset. A linked document that is still a draft (`docstatus` 0) refuses the save. For each linked document that passes the draft test, the asset quantity is then checked against that document. A cancelled document does not fail the draft test. The whole check is skipped while the `is_split_asset` flag is set.

**Refused when**

- A linked Purchase Receipt or Purchase Invoice is still a draft: the user is told to submit it before creating the asset.

**Evidence** [asset.py L578–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L578-L598) `Asset.validate_linked_purchase_documents`

**Tests cited** `TestAsset.test_pr_or_pi_mandatory_if_not_existing_asset`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-assets-006"></a>

### E-ASSETS-006 · Purchased quantity ceiling

`validation` · trigger `called-by:Asset.validate_asset_qty_with_purchase_doc` · applies to Asset · confidence high

For the selected Purchase Receipt or Purchase Invoice, the system adds up `asset_quantity` of all other assets with the same `item_code` that link to that document and are not cancelled (drafts count). It adds the quantity of the asset being saved and compares the total with the sum of the `qty` column of all rows of that item on the purchase document. The save is refused only when the total is strictly greater than the purchased sum.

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

For an asset whose type is neither Existing Asset nor Composite Asset, the `net_purchase_amount` is copied into `purchase_amount`, even when no purchase document is linked. If a purchase document is linked, the matching item row of that document is chosen (rule [E-ASSETS-008](/kb/rules/e-assets-1/#e-assets-008)) and its row name is written into the asset's row link field for that document type (receipt item or invoice item). The Purchase Receipt is used when both a receipt and an invoice are linked. Existing Asset and Composite Asset records are left unchanged.

**Edge cases**

- When no purchase row qualifies, the stored row name is overwritten with an empty value.
- A Composite Component is not excluded and follows the same steps.

**Evidence** [asset.py L314–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L314-L327) `Asset.set_purchase_doc_row_item`

**Tests cited** `TestAsset.test_purchase_row_is_preserved_when_saving_assets`

---

<a id="e-assets-008"></a>

### E-ASSETS-008 · Purchase row priority

`integration` · trigger `called-by:Asset.get_linked_item` · applies to Asset · confidence high

The candidates are the rows of the purchase document whose `item_code` equals the asset's item. On an already saved record, or while the `is_split_asset` flag is set, a candidate that is the row already stored on the asset is kept at once. Otherwise the asset quantities of other assets (`docstatus` below 2) linked to each candidate row are summed, and only rows whose `qty` minus that sum is at least this asset's `asset_quantity` remain. Among those, the stored row is preferred. Failing that, the first row is taken for which either `base_net_rate`, or `valuation_rate` times `conversion_factor` (1 when empty), multiplied by `asset_quantity` equals `net_purchase_amount`, both rounded to the precision of `net_purchase_amount`. Failing that, a single remaining row is taken, and with none or several the row is left unset.

**Evidence** [asset.py L329–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L329-L358) `Asset.get_linked_item`; [buying_controller.py L2203–2213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2213) `<module>`

**Tests cited** `TestAsset.test_purchase_row_is_preserved_when_saving_assets`, `TestAsset.test_manual_assets_use_remaining_purchase_row_quantities`, `TestAsset.test_assets_spanning_purchase_rows_can_be_saved_and_split`

---

<a id="e-assets-009"></a>

### E-ASSETS-009 · Purchase basis

`validation` · trigger `called-by:Asset.validate_asset_values` · applies to Asset · confidence high

During validation an empty `asset_category` is filled from the item. A `net_purchase_amount` that is zero or missing refuses the save, except for Composite Assets. A negative amount passes this particular test.

**Refused when**

- The net purchase amount is zero or missing on an asset that is not a Composite Asset: the user is told it is mandatory.

**Evidence** [asset.py L518–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L518-L524) `Asset.validate_asset_values`

**Tests cited** `TestAsset.test_asset_category_is_fetched`, `TestAsset.test_net_purchase_amount_is_mandatory`

---

<a id="e-assets-010"></a>

### E-ASSETS-010 · Work in progress purchase

`validation` · trigger `called-by:Asset.validate_asset_values` · applies to Asset · confidence high

These purchase document checks apply only when the asset's category has `enable_cwip_accounting` on. An asset that is neither an Existing Asset nor a Composite Asset must then name a Purchase Receipt or a Purchase Invoice. When only an invoice is named (no receipt), that invoice must have `update_stock` on; a named receipt makes the invoice stock test unnecessary.

**Settings**

- Asset Category `enable_cwip_accounting` activates the checks.

**Refused when**

- Neither a Purchase Receipt nor a Purchase Invoice is linked on an asset that requires one: the user is told to create one for the item.
- Only a Purchase Invoice is linked and it does not update stock: the user is told to enable stock update on it.

**Evidence** [asset.py L525–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L525-L548) `Asset.validate_asset_values`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`

**Tests cited** `TestAsset.test_pr_or_pi_mandatory_if_not_existing_asset`

---

<a id="e-assets-011"></a>

### E-ASSETS-011 · Depreciation eligibility

`validation` · trigger `called-by:Asset.validate_asset_values` · applies to Asset · confidence high

When `calculate_depreciation` is off, no further value checks are made. When it is on, the asset must have at least one finance book, must not be marked `is_fully_depreciated`, and must have an `available_for_use_date`. For assets other than Existing Asset, the available for use date may not be earlier than the `purchase_date`; the same day is allowed. Existing assets skip this date comparison.

**Refused when**

- No finance book row is present: the user is told to enter depreciation details.
- The asset is marked fully depreciated while depreciation is to be calculated.
- The available for use date is missing.
- The available for use date is earlier than the purchase date on an asset that is not an Existing Asset.

**Evidence** [asset.py L549–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L549-L563) `Asset.validate_asset_values`

**Tests cited** `TestAsset.test_available_for_use_date_is_after_purchase_date`, `TestAsset.test_available_for_use_date_is_mandatory_if_calculate_depreciation_is_enabled`, `TestDepreciationBasics.test_finance_books_are_present_if_calculate_depreciation_is_enabled`

---

<a id="e-assets-012"></a>

### E-ASSETS-012 · Opening reset

`validation` · trigger `called-by:Asset.validate_opening_accumulated_depreciation` · applies to Asset · confidence high

For every asset type other than Existing Asset, `opening_accumulated_depreciation` and `opening_number_of_booked_depreciations` are set to zero. For an Existing Asset with `calculate_depreciation` off, the opening accumulated depreciation may be at most the `net_purchase_amount`, equality included; a higher value refuses the save.

**Refused when**

- On an existing asset without depreciation calculation the opening accumulated depreciation exceeds the net purchase amount: the user is told the ceiling.

**Evidence** [asset.py L565–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L565-L576) `Asset.validate_opening_accumulated_depreciation`

**Tests cited** `TestAsset.test_opening_accumulated_depreciation_without_depreciation`

---

<a id="e-assets-013"></a>

### E-ASSETS-013 · Company and invoice eligibility

`validation` · trigger `called-by:Asset.validate_asset_and_reference` · applies to Asset · confidence high

When the asset names a purchase document, its company must equal the asset's company. The Purchase Invoice is the document checked when one is named, otherwise the Purchase Receipt. In addition, an Existing Asset may not name a Purchase Invoice. An asset with neither document passes the company check.

**Refused when**

- The purchase document belongs to another company than the asset.
- An Existing Asset names a Purchase Invoice.

**Evidence** [asset.py L360–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L360-L373) `Asset.validate_asset_and_reference`

---

<a id="e-assets-014"></a>

### E-ASSETS-014 · Eligible item

`validation` · trigger `called-by:Asset.validate_item` · applies to Asset · confidence high

The asset's item must exist, not be disabled, be flagged as a fixed asset item and not be a stock item. The four tests are made in that order and the first failure is reported.

**Refused when**

- The item does not exist.
- The item is disabled.
- The item is not a fixed asset item.
- The item is a stock item: a non-stock item is required.

**Evidence** [asset.py L375–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L375-L386) `Asset.validate_item`

**Tests cited** `TestAsset.test_item_exists`, `TestAsset.test_validate_item`, `TestAsset.test_is_fixed_asset_set`

---

<a id="e-assets-015"></a>

### E-ASSETS-015 · Cost assignment

`validation` · trigger `called-by:Asset.validate_cost_center` · applies to Asset · confidence high

When the asset has a `cost_center`, that cost center must belong to the asset's company and must not be a group. When the asset has none, the company must have a `depreciation_cost_center`; this check does not copy it onto the asset.

**Settings**

- Company `depreciation_cost_center` allows an empty asset center.

**Refused when**

- The cost center belongs to another company.
- The cost center is a group cost center, which cannot be used in transactions.
- Neither the asset nor the company has a cost center for depreciation.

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

**Refused when**

- When the two amounts differ, the save is refused and the user is told that the net amount must equal the purchase amount of one asset and that the cost of several assets must not be booked on one.

**Edge cases**

- A zero or missing net amount is not compared.

**Evidence** [asset.py L643–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L643-L653) `Asset.validate_gross_and_purchase_amount`; [asset.py L315–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L315-L318) `Asset.set_purchase_doc_row_item`

---

<a id="e-assets-018"></a>

### E-ASSETS-018 · Multiple books

`validation` · trigger `called-by:Asset.validate_finance_books` · applies to Asset · confidence high

Finance book rows are checked only when `calculate_depreciation` is on and the number of rows is not exactly one. Each row is checked in order: a `finance_book` value that already appeared on an earlier row is refused first, and then an empty value is refused. With no rows nothing is checked.

**Refused when**

- Two rows use the same finance book.
- A row has no finance book while several rows are used.

**Evidence** [asset.py L447–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L447-L466) `Asset.validate_finance_books`

---

<a id="e-assets-019"></a>

### E-ASSETS-019 · Salvage synchronization

`calculation` · trigger `called-by:Asset.sync_salvage_values` · applies to Asset · confidence high

Salvage value and salvage percentage of each finance book row are kept consistent during validation, unless the asset is a split, depreciation is off or `net_purchase_amount` is zero. Each row is compared with the row of the same name before the save. If both `expected_value_after_useful_life` and `salvage_value_percentage` changed, both are left as entered. Otherwise the value implied by the percentage is computed at the precision of `net_purchase_amount`. If only the value changed and it differs from the implied value, the percentage is recalculated from the value at the percentage precision. If the percentage changed, or the net purchase amount changed while the percentage is not zero, the value is set to the implied value.

**Edge cases**

- For a new document the net purchase amount counts as changed, so a row with a non-zero salvage percentage that did not itself change both inputs gets its expected value recalculated from the percentage.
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

A depreciation rate counts as entered by the user only when the method is Written Down Value and `rate_of_depreciation` is not zero. If the row also has no expected value after useful life, the rate counts as entered. Otherwise the rate counts as entered when it differs, at the precision of `rate_of_depreciation` on Asset Finance Book, from the initial rate that the system would derive. The initial rate is derived from the depreciation method, expected value after useful life, total number of depreciations and frequency of depreciation only.

**Formula**

Entered with salvage = rounded supplied rate differs from rounded initial rate

**Evidence** [asset.py L1207–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1207-L1218) `Asset.is_entered_depreciation_rate`; [asset.py L1220–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1220-L1227) `Asset.get_initial_depreciation_rate`; [asset_depreciation_schedule.py L287–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L287-L293) `is_depreciation_rate_entered`

**Tests cited** `TestAsset.test_typed_rate_saved_before_the_entered_flag_existed_is_kept`, `TestAsset.test_written_down_value_rate_is_kept_when_salvage_value_is_cleared`, `TestAsset.test_typed_rate_saved_before_the_entered_flag_existed_is_kept`, `TestAsset.test_rate_entered_with_a_changed_salvage_value_is_kept`, `TestAsset.test_written_down_value_rate_is_kept_when_salvage_value_is_cleared`

---

<a id="e-assets-025"></a>

### E-ASSETS-025 · Book initialization

`validation` · trigger `called-by:Asset.validate_asset_finance_books` · applies to Asset · confidence high

Each finance book row is initialised as follows. `expected_value_after_useful_life` is rounded to the precision of `net_purchase_amount` and must be neither negative nor greater than or equal to the net purchase amount. An empty `depreciation_start_date` becomes the last day of the month of the available for use date. The start date, the number and frequency of depreciations and the written down value rate are then checked in that order. For an asset that is not an Existing Asset the two opening figures on the asset are set to zero; for an Existing Asset they are validated (rule [E-ASSETS-028](/kb/rules/e-assets-1/#e-assets-028)). The length of the first period is checked last (rule [E-ASSETS-026](/kb/rules/e-assets-1/#e-assets-026)).

**Conditions**

- This check is reached only from the rate processing that runs in `on_update` (on draft save and on submission), and only when `calculate_depreciation` is on and the asset is not a split.

**Refused when**

- The rounded expected value after useful life is negative.
- The expected value after useful life is greater than or equal to the net purchase amount.

**Edge cases**

- These changes to the row and to the opening figures are made in memory after the current save has been written; this step does not itself write them to the database.

**Evidence** [asset.py L700–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L700-L726) `Asset.validate_asset_finance_books`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_expected_value_after_useful_life_greater_than_purchase_amount`

---

<a id="e-assets-026"></a>

### E-ASSETS-026 · First interval bound

`validation` · trigger `called-by:Asset.validate_first_depreciation_period` · applies to Asset · confidence high

The first depreciation period may not be longer than one depreciation interval. The system subtracts `frequency_of_depreciation` months from the row's `depreciation_start_date`; if the start date is the last day of a month, the result is moved to the last day of its month. An `available_for_use_date` earlier than that result refuses the save; a date equal to it is accepted. Nothing is checked when there is no available for use date or when the opening number of booked depreciations is not zero.

**Conditions**

- This check is reached only from the rate processing that runs in `on_update` (on draft save and on submission), and only when `calculate_depreciation` is on and the asset is not a split.

**Refused when**

- The depreciation posting date is more than one depreciation period after the available for use date.

**Evidence** [asset.py L728–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L728-L743) `Asset.validate_first_depreciation_period`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_depreciation_start_date_against_available_for_use_date`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-assets-027"></a>

### E-ASSETS-027 · Written down inputs

`validation` · trigger `called-by:Asset.validate_written_down_value_rate` · applies to Asset · confidence high

A finance book row using the Written Down Value method must have a `rate_of_depreciation` or an `expected_value_after_useful_life` that is not zero. Other methods are not checked.

**Conditions**

- This check is reached only from the rate processing that runs in `on_update` (on draft save and on submission), and only when `calculate_depreciation` is on and the asset is not a split.

**Refused when**

- A Written Down Value row has neither a depreciation rate nor an expected value after useful life.

**Evidence** [asset.py L745–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L745-L755) `Asset.validate_written_down_value_rate`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestAssetDepreciationSchedule.test_wdv_requires_rate_or_salvage_value`

---

<a id="e-assets-028"></a>

### E-ASSETS-028 · Existing opening limits

`validation` · trigger `called-by:Asset.validate_opening_depreciation_values` · applies to Asset · confidence high

For an Existing Asset, the depreciable ceiling of a finance book is the net purchase amount minus the row's expected value after useful life, with the expected value and the difference rounded to the precision of `net_purchase_amount`. The `opening_accumulated_depreciation` may not exceed that ceiling. If there is an opening accumulated depreciation, the `opening_number_of_booked_depreciations` must be filled; if there is none, that number is set to zero. The row's `total_number_of_depreciations` must then be greater than the opening number of booked depreciations.

**Conditions**

- This check is reached only from the rate processing that runs in `on_update` (on draft save and on submission), and only when `calculate_depreciation` is on and the asset is not a split.

**Refused when**

- The opening accumulated depreciation exceeds the depreciable ceiling, which is named in the message.
- There is opening accumulated depreciation but no opening number of booked depreciations.
- The total number of depreciations is less than or equal to the opening number of booked depreciations.

**Evidence** [asset.py L757–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L757-L784) `Asset.validate_opening_depreciation_values`; [asset.py L720–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L720-L724) `Asset.validate_asset_finance_books`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_opening_accumulated_depreciation`, `TestDepreciationBasics.test_opening_booked_depreciations`

---

<a id="e-assets-029"></a>

### E-ASSETS-029 · Positive periods

`validation` · trigger `called-by:Asset.validate_total_number_of_depreciations_and_frequency` · applies to Asset · confidence high

On every finance book row, `total_number_of_depreciations` and then `frequency_of_depreciation` must each be greater than zero.

**Conditions**

- This check is reached only from the rate processing that runs in `on_update` (on draft save and on submission), and only when `calculate_depreciation` is on and the asset is not a split.

**Refused when**

- The total number of depreciations is zero or less.
- The frequency of depreciation is zero or less.

**Evidence** [asset.py L786–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L786-L793) `Asset.validate_total_number_of_depreciations_and_frequency`; [asset.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L228-L230) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L239-L240) `Asset.set_depr_rate_and_value_after_depreciation`; [asset.py L687–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L687-L688) `Asset.set_depreciation_rate`; [asset.py L255–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L256) `Asset.on_update`

**Tests cited** `TestDepreciationBasics.test_number_of_depreciations`

---

<a id="e-assets-030"></a>

### E-ASSETS-030 · Start bounds

`validation` · trigger `called-by:Asset.validate_depreciation_start_date` · applies to Asset · confidence high

The row's `depreciation_start_date` may be earlier neither than the asset's `purchase_date` nor than its `available_for_use_date`; a date equal to either is accepted. A row without a start date is refused by this function.

**Conditions**

- This check is reached only from the rate processing that runs in `on_update` (on draft save and on submission), and only when `calculate_depreciation` is on and the asset is not a split.

**Refused when**

- The depreciation start date is before the purchase date.
- The depreciation start date is before the available for use date.
- The depreciation start date is missing.

**Edge cases**

- The caller fills an empty start date with a month end before this check, so the missing date refusal is not normally reachable.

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

**Formula**

Booked = opening count + linked row count

**Evidence** [asset.py L814–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L814-L823) `Asset.set_total_booked_depreciations`; [journal_entry.py L436–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L436-L439) `JournalEntry.update_asset_on_depreciation`; [asset.py L255–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L255-L258) `Asset.on_update`; [depreciation.py L528–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L528-L528) `reset_depreciation_schedule`

**Tests cited** `TestAssetDepreciationSchedule.test_update_total_number_of_booked_depreciations`

---

<a id="e-assets-032"></a>

### E-ASSETS-032 · Draft residual floor

`validation` · trigger `called-by:Asset.validate_expected_value_after_useful_life` · applies to Asset · confidence high

After the draft depreciation schedules are saved, each finance book that has draft schedule rows is checked against the largest accumulated depreciation amount in those rows. If that maximum is zero the book is skipped. Otherwise the floor is the net purchase amount minus the maximum, rounded to the precision of `net_purchase_amount`. A non-zero `expected_value_after_useful_life` below the floor refuses the save; a value equal to or above it is accepted. An empty or zero value is set to the floor in memory.

**Conditions**

- The check runs from `on_update`, after the draft schedules were created or refreshed.

**Refused when**

- The expected value after useful life of a row is below the value the asset still has at the end of its schedule; the minimum is named.

**Edge cases**

- The filled in expected value is assigned after the rows were written and is not saved by this step.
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

An asset that is not a Composite Component must have an `available_for_use_date`. Then, for every finance book row, the `depreciation_start_date` may not be earlier than the available for use date; the same day is allowed.

**Refused when**

- The available for use date is missing on an asset that is not a Composite Component.
- A finance book's depreciation start date is earlier than the available for use date.

**Edge cases**

- The comparison runs for every finance book row present, even when depreciation is not calculated.
- For a Composite Component without an available for use date, the date parser returns the current date for the empty value, so book start dates earlier than today are refused.

**Evidence** [asset.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L417-L428) `Asset.validate_in_use_date`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

---

<a id="e-assets-036"></a>

### E-ASSETS-036 · Initial receipt

`automation` · trigger `called-by:Asset.make_asset_movement` · applies to Asset · confidence high

The system creates an Asset Movement with the purpose Receipt for the asset, inserts it without checking permissions and submits it. The movement names the asset, its label, the asset's `location` as target location, its `custodian` as receiving employee and its company. The reference document is the Purchase Receipt when one is linked, otherwise the Purchase Invoice. The movement is dated with the posting date and time of that document. When neither document is linked, it is dated with the asset's `purchase_date`, and the reference type is Purchase Invoice with an empty reference name.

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
2. Log cancellation.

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

An asset can be cancelled only when its status is Submitted, Partially Depreciated or Fully Depreciated. The statuses In Maintenance and Out of Order are refused with their own message, and every other status is refused as well.

**Refused when**

- The status is In Maintenance or Out of Order: the user is told to complete the outstanding maintenance or repairs first.
- The status is any other status outside the three allowed ones: the user is told that the asset cannot be cancelled in that status.

**Evidence** [asset.py L853–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L853-L861) `Asset.validate_cancellation`

---

<a id="e-assets-039"></a>

### E-ASSETS-039 · Dependent cancellation

`automation` · trigger `called-by:Asset.cancel_asset_capitalizations` · applies to Asset · confidence high

When an asset is cancelled, every submitted Asset Capitalization whose `target_asset` is this asset is cancelled, except the one that initiated the cancellation. The asset's submitted Asset Movements are cancelled as well: every movement that has a row for this asset is cancelled as a whole. Permission checks are skipped for that movement only when its purpose is Receipt and it contains no other asset.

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

After an asset is inserted, an activity record saying it was created is added. When an asset is deleted, the shared transaction clean-up runs first (it refuses a cancelled record under the immutable ledger, removes repost, unreconcile and serial and batch bundle references, and deletes the ledger entries when `delete_linked_ledger_entries` is on) and then every draft Asset Depreciation Schedule of the asset is deleted, because its link would otherwise block the deletion. After the deletion, all Asset Activity records of the asset are removed from the database.

**Conditions**

- Only schedules with document status zero (draft) are deleted.

**Steps**

1. Log insertion.
2. During trash run inherited cleanup then delete each draft schedule by asset.
3. After deletion remove all activity records for the asset.

**Evidence** [asset.py L297–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L297-L298) `Asset.after_insert`; [asset.py L300–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L300-L302) `Asset.on_trash`; [asset.py L304–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L304-L305) `Asset.after_delete`; [asset.py L307–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L307-L312) `Asset.delete_draft_depreciation_schedules`; [accounts_controller.py L604–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L641) `AccountsController.on_trash`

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

**Evidence** [asset.py L938–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L938-L955) `Asset.get_status`; [asset.py L969–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L969-L971) `Asset.get_status`; [asset.py L973–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L973-L986) `Asset.is_sold`

**Tests cited** `TestAsset.test_sold_status_survives_status_recompute`, `TestAsset.test_sold_status_survives_status_recompute`

---

<a id="e-assets-044"></a>

### E-ASSETS-044 · Depreciation state

`state` · trigger `called-by:Asset.get_status` · applies to Asset · confidence high

For a submitted asset that is neither scrapped nor sold, the status follows the carrying value. When `calculate_depreciation` is on, the carrying value and the residual are those of the default finance book row, or of the first row. Otherwise the carrying value is the asset's `value_after_depreciation` and the residual is zero. A carrying value at or below the residual gives Fully Depreciated, and otherwise a value below `net_purchase_amount` gives Partially Depreciated. When neither applies, the manual flag `is_fully_depreciated` gives Fully Depreciated, and without it the status stays Submitted.

**Edge cases**

- The comparison for Partially Depreciated is with `net_purchase_amount`, not total cost, so capitalised additional cost can keep a depreciated asset in Submitted.
- An existing asset with opening accumulated depreciation is Partially Depreciated as soon as it is submitted if its carrying value is below the net amount.
- The book row is the one matching the default finance book, else the first row.

**Evidence** [asset.py L953–968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L953-L968) `Asset.get_status`; [asset.py L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1013-L1020) `Asset.get_default_finance_book_idx`

**Tests cited** `TestAsset.test_is_fully_depreciated_asset_status`

---

<a id="e-assets-045"></a>

### E-ASSETS-045 · Requested book value

`calculation` · trigger `called-by:Asset.get_value_after_depreciation` · applies to Asset · confidence high

The current carrying value is returned rounded to the precision of `net_purchase_amount`. When `calculate_depreciation` is off, it is the asset's `value_after_depreciation`. When it is on and no finance book is requested, it is the value of the first finance book row. When a book is requested, it is the value of the first row with that finance book, and nothing is returned if no row matches.

**Formula**

Result = selected carrying value rounded at net precision

**Evidence** [asset.py L989–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L989-L1000) `Asset.get_value_after_depreciation`

**Tests cited** `TestAssetDepreciationSchedule.test_asset_value_follows_default_finance_book`

---

<a id="e-assets-046"></a>

### E-ASSETS-046 · Synchronize default value

`state` · trigger `called-by:Asset.sync_value_after_depreciation (journal entry depreciation posting, value adjustment and repair)` · applies to Asset · confidence high

For an asset that calculates depreciation and has finance books, the asset-level `value_after_depreciation` is overwritten with the value stored in the database on one finance book row. That row is the one matching the asset's `default_finance_book`, and the first row when none matches. When the asset has no default book but has a company, the company's default finance book is filled in first.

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
2. Resolve fixed and work in progress accounts.
3. Search ledger by voucher number and account alone, including cancelled rows.
4. For an invoice a fixed account hit prevents posting, else a work in progress hit permits it.

**Edge cases**

- The missing fixed asset account refusal (see the capital accounts rule) applies even when work-in-progress accounting is disabled, so it can block submission of a purchased asset.
- If the invoice does not update stock and there is no receipt, nothing is posted.

**Evidence** [asset.py L1041–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1041-L1076) `Asset.validate_make_gl_entry`; [asset.py L1078–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1078-L1084) `Asset.get_purchase_document`

**Tests cited** `TestAsset.test_cwip_accounting`, `TestAsset.test_asset_cwip_toggling_cases`, `TestAsset.test_asset_cwip_toggling_cases`

---

<a id="e-assets-049"></a>

### E-ASSETS-049 · Capital accounts

`defaulting` · trigger `called-by:Asset.get_fixed_asset_account` · applies to Asset · confidence high

The fixed asset account is read from the asset category's account row for the asset's company; if the row gives none, the operation is refused. The capital work in progress account is looked up through the asset category with the company setting as fallback. A failure of that second lookup is silently ignored unless the caller passes `cwip_enabled`, which is off by default.

**Refused when**

- The category has no fixed asset account for the company: the user is told to set it.
- The work in progress lookup fails while `cwip_enabled` is set: the lookup error is passed on.

**Edge cases**

- The fixed asset account is read from the category's row for the company only; there is no company-level fallback.
- The posting step asks for the work in progress account without `cwip_enabled`, so a failed lookup leaves that account empty on the ledger row it builds.

**Evidence** [asset.py L1086–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1086-L1099) `Asset.get_fixed_asset_account`; [asset.py L1101–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1101-L1112) `Asset.get_cwip_account`; [asset.py L1121–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1121-L1121) `Asset.make_gl_entries`

**Tests cited** `TestAsset.test_asset_cwip_toggling_cases`

---

<a id="e-assets-050"></a>

### E-ASSETS-050 · Transfer into use

`posting` · trigger `called-by:Asset.make_gl_entries` · applies to Asset · confidence high

This posting moves the asset from capital work in progress to fixed assets. Nothing is done when the capitalization check says the posting is not needed (rule [E-ASSETS-051](/kb/rules/e-assets-1/#e-assets-051)). The entry is built when the asset is a Composite Asset, or has a purchase document and a non-zero `purchase_amount`, and its `available_for_use_date` is today or earlier. It credits the work in progress account and debits the fixed asset account with `purchase_amount`, on the available for use date, with the asset's cost center and its remarks or a standard remark. Each of the two ledger rows records the other account as its against account: the work in progress row names the fixed asset account, and the fixed asset row names the work in progress account. The flag `booked_fixed_asset` is set only when entries were posted.

**Edge cases**

- The amount is `purchase_amount`; `additional_asset_cost` is not included.
- A missing available for use date is read as the current date by the date parser, so it does not by itself stop posting.
- A future available for use date posts nothing and leaves `booked_fixed_asset` unset, so the daily job posts it once the date arrives.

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

Only Composite Assets can have their own posting suppressed here. The system looks for one submitted Asset Capitalization whose `target_asset` is this asset. If there is none, the asset posts nothing. If there is one, the asset also posts nothing when any ledger row of that capitalization on its target fixed asset account has a non-zero debit; cancelled rows are not filtered out. For all other asset types the posting is not suppressed.

**Evidence** [asset.py L1162–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1162-L1178) `Asset.check_asset_capitalization_gl_entries`; [asset.py L1270–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1270-L1283) `has_gl_entries`

---

<a id="e-assets-052"></a>

### E-ASSETS-052 · Declining balance rate

`calculation` · trigger `api:erpnext.assets.doctype.asset.asset.Asset.get_depreciation_rate` · applies to Asset · confidence high

The depreciation rate is computed only for the methods Double Declining Balance and Written Down Value; for any other method no rate is returned. Arguments received as text are first decoded from JSON. For Double Declining Balance the rate is 200 divided by the life in years, where the life in years is the total number of depreciations (taken to 2 decimals) times the frequency in months divided by 12. The result is rounded to the system float precision, or 2 when none is set.

**Settings**

- System Settings `float_precision` defaults here to two places.

**Edge cases**

- Other methods, including Straight Line and Manual, produce no rate.
- A supplied rate is ignored for Double Declining Balance.
- A zero count or frequency divides by zero; there is no guard.

**Formula**

Rate = round(200.0 / ((round(count,2) × frequency) / 12), system precision)

**Evidence** [asset.py L1180–1190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1180-L1190) `Asset.get_depreciation_rate`; [asset.py L1229–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1229-L1240) `Asset.get_double_declining_balance_rate`

**Tests cited** `TestDepreciationMethods.test_schedule_for_double_declining_method`

---

<a id="e-assets-053"></a>

### E-ASSETS-053 · Written down annual rate

`calculation` · trigger `api:erpnext.assets.doctype.asset.asset.Asset.get_depreciation_rate` · applies to Asset · confidence high

For Written Down Value, a supplied non-zero rate is kept when the call is made during validation, or when no expected value after useful life is given. Otherwise the current value is the supplied `value_after_depreciation` if it is not zero, else net purchase amount minus opening accumulated depreciation. The pending number of depreciations is the total number (taken to 2 decimals) minus the asset's opening number of booked depreciations and minus the book's `total_number_of_booked_depreciations`. The pending years are that number times the frequency in months, plus `increase_in_asset_life` as a whole number, divided by 12. The rate is 100 times one minus the ratio of residual to current value raised to the power of one over the pending years, rounded to the system float precision.

**Settings**

- System Settings `float_precision` falls back to two.

**Edge cases**

- `total_number_of_booked_depreciations` on a finance book already includes the opening number, yet the formula subtracts both, so the opening periods are deducted twice whenever the booked count is filled.
- The computed current value excludes `additional_asset_cost`.
- `increase_in_asset_life` is added to the pending months.
- An expected value of zero with no supplied rate gives a rate of one hundred percent; neither a zero current value nor zero pending years is guarded.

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

A daily job recomputes and stores the status of every submitted asset that has `maintenance_required` on and no `disposal_date`. Each such asset is loaded and processed on its own; other assets are not touched.

**Edge cases**

- There is no error handling per asset, so a failure on one asset stops the rest of the run.

**Evidence** [asset.py L1286–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1286-L1292) `update_maintenance_status`; [hooks.py L569–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L578) `<module>`

**Tests cited** `TestAssetRepair.test_daily_status_update_finds_pending_repair_by_asset`, `TestAsset.test_asset_under_due_maintenance_keeps_depreciating`

---

<a id="e-assets-055"></a>

### E-ASSETS-055 · Daily capitalization

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset · confidence high

A daily job takes every asset category with `enable_cwip_accounting` on. In each, it processes every submitted asset that is not yet booked (`booked_fixed_asset` off) and whose available for use date is today or earlier, so dates missed on earlier days are picked up. Composite Components are not excluded explicitly.

**Settings**

- Asset Category `enable_cwip_accounting` controls selection.

**Evidence** [asset.py L1309–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1309-L1326) `make_post_gl_entry`; [hooks.py L569–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L579) `<module>`

**Tests cited** `TestAsset.test_cwip_asset_is_capitalised_after_a_missed_daily_run`, `TestAsset.test_cwip_asset_is_capitalised_after_a_missed_daily_run`

---

<a id="e-assets-056"></a>

### E-ASSETS-056 · Posting isolation

`automation` · trigger `called-by:post_cwip_gl_entry` · applies to Asset · confidence high

Each asset of the daily capitalization is posted inside its own database savepoint. The asset is reloaded and posted only if the eligibility test (rule [E-ASSETS-048](/kb/rules/e-assets-1/#e-assets-048)) passes. If anything fails, the work is rolled back to the savepoint, the error is logged against the asset, and the job continues with the next asset.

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

The method returns a new Asset Capitalization that is not saved, filled with the supplied company and with the target asset, target item code and target asset name.

**Evidence** [asset.py L1405–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1405-L1416) `create_asset_capitalization`

---

<a id="e-assets-062"></a>

### E-ASSETS-062 · Adjustment draft

`integration` · trigger `api:erpnext.assets.doctype.asset.asset.create_asset_value_adjustment` · applies to Asset · confidence high

The method returns a new Asset Value Adjustment that is not saved, filled with the supplied asset, company and asset category.

**Evidence** [asset.py L1419–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1419-L1423) `create_asset_value_adjustment`

**Audit** round 3 (after the re-read): faithful, then corrected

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

Before the finance book defaults of a category are returned, the user must be able to see that Asset Category: it has to appear in a permission-filtered list query for its name. The supplied item code plays no part in this check.

**Refused when**

- The category does not appear in the user's permitted list: a permission error names the category.

**Evidence** [asset.py L1447–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1447-L1450) `get_item_details`; [asset.py L1453–1459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1453-L1459) `check_asset_category_access`

**Tests cited** `TestAsset.test_asset_category_with_other_company_accounts_is_usable`

---

<a id="e-assets-065"></a>

### E-ASSETS-065 · Category book projection

`defaulting` · trigger `called-by:get_finance_books_from_category` · applies to Asset · confidence high

One finance book entry is produced per finance book row of the Asset Category, in the category's row order. Each copies the finance book, depreciation method, number and frequency of depreciations, the daily pro rata and shift flags, the salvage percentage and the rate. The expected value after useful life is the net purchase amount multiplied by the percentage divided by 100; the division is done first and nothing is rounded. The depreciation start date is the category row's date, or else the last day of the month of the available for use date, or of the current date when that is not given.

**Evidence** [asset.py L1462–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1462-L1483) `get_finance_books_from_category`

---

<a id="e-assets-066"></a>

### E-ASSETS-066 · Account fallback

`defaulting` · trigger `called-by:get_asset_account` · applies to Asset · confidence high

The function resolves an account by its field name. With an asset given, it reads the category's account row for the company, taking the category and company from the asset when either argument is missing; without an asset it reads the row by the category and company given. If that yields nothing, the Company field of the same name is used. If that is also empty, the operation is refused.

**Refused when**

- Nothing is found and the caller passed no category: the user is told to set the account in the company.
- Nothing is found and a category was passed: the user is told to set the account in the category or the company.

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

The lookup of values from a purchase document accepts only a Purchase Receipt or a Purchase Invoice. The user needs write permission on Asset and read permission on the purchase document, and the document must have at least one row with the requested item code. When a specific asset is named, the user also needs write permission on that asset.

**Refused when**

- The document type is neither Purchase Receipt nor Purchase Invoice: a permission error.
- The user has no write permission on Asset.
- The user may not read the purchase document.
- The document has no row with the item code.
- The user may not write the named asset.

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-assets-079"></a>

### E-ASSETS-079 · Automatic booking

`automation` · trigger `scheduler:daily_maintenance` · applies to Asset · confidence high

The daily depreciation job does anything only when the Accounts Settings option `book_asset_depreciation_entry_automatically` is on. It then books depreciation up to the supplied date, or today when none is supplied. When the option is off it stops before any asset is looked up.

**Settings**

- Accounts Settings `book_asset_depreciation_entry_automatically` defaults to enabled.

**Evidence** [depreciation.py L37–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L37-L43) `post_depreciation_entries`; [hooks.py L569–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L598) `<module>`; [accounts_settings.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L167-L172) `<module>`

**Tests cited** `TestDepreciationBasics.test_post_depreciation_entries`

---

<a id="e-assets-080"></a>

### E-ASSETS-080 · Batch transactions

`automation` · trigger `called-by:book_depreciation_entries` · applies to Asset · confidence high

The batch fetches the list of due schedules and the accounting dimension checks once. It then books each schedule in turn and commits after each success (no commit is made in tests). When booking a schedule fails with any error, the transaction is rolled back, the asset and the logged error are recorded, and the batch goes on. After the loop, failed assets are marked and a notification is sent, and the transaction is committed again outside tests.

**Evidence** [depreciation.py L46–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L46-L79) `book_depreciation_entries`

**Tests cited** `TestDepreciationBasics.test_post_depreciation_entries`

---

<a id="e-assets-081"></a>

### E-ASSETS-081 · Due range selection

`automation` · trigger `called-by:get_depreciable_assets_data` · applies to Asset · confidence high

The due list contains one entry per submitted Asset Depreciation Schedule of a submitted asset with `calculate_depreciation` on, joined to the asset's finance book of the same name (an empty book name matching an empty one). The asset status must be Submitted, Partially Depreciated, In Maintenance or Fully Depreciated, and a Fully Depreciated asset is included only where that book's value after depreciation is above its expected value after useful life. Only schedule rows without a journal entry, dated on or before the run date and outside frozen periods (rule [E-ASSETS-082](/kb/rules/e-assets-1/#e-assets-082)), count. Each entry gives the schedule, the asset, the lowest row index minus one and the highest row index of those rows, with the newest assets first.

**Evidence** [depreciation.py L82–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L82-L119) `get_depreciable_assets_data`

**Tests cited** `TestAsset.test_asset_under_due_maintenance_keeps_depreciating`, `TestDepreciationBasics.test_post_depreciation_entries_for_other_finance_books_after_first_book_ends`, `TestDepreciationBasics.test_no_depreciation_posted_after_manual_depreciation_entry_writes_off_asset`

---

<a id="e-assets-082"></a>

### E-ASSETS-082 · Freeze exemption

`permission` · trigger `called-by:get_depreciable_assets_data` · applies to Asset · confidence high

Frozen periods are respected per company. For every company with `accounts_frozen_till_date` set, schedule rows dated on or before that date are left out. No restriction applies when the current user is Administrator or holds the company's `role_allowed_for_frozen_entries`.

**Settings**

- Company `accounts_frozen_till_date` defines cutoff and `role_allowed_for_frozen_entries` grants exemption.

**Evidence** [depreciation.py L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L114-L119) `get_depreciable_assets_data`; [depreciation.py L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L122-L135) `get_companies_with_frozen_limits`

---

<a id="e-assets-083"></a>

### E-ASSETS-083 · Center and series

`defaulting` · trigger `called-by:get_credit_debit_accounts_for_asset` · applies to Asset · confidence high

For a depreciation entry, the accumulated depreciation and depreciation expense accounts are resolved from the asset category and company, and then assigned to the credit and debit sides. The cost center is the asset's `cost_center`, or else the company's `depreciation_cost_center`, and the naming series is the company's `series_for_depreciation_entry`. A bulk variant returns these two company values for every company, without any asset override.

**Evidence** [depreciation.py L144–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L144-L152) `get_credit_debit_accounts_for_asset`; [depreciation.py L155–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L155-L160) `get_depreciation_cost_center_and_series`; [depreciation.py L163–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L163-L174) `get_depr_cost_center_and_series`

---

<a id="e-assets-084"></a>

### E-ASSETS-084 · Manual booking access

`permission` · trigger `api:erpnext.assets.doctype.asset.depreciation.make_depreciation_entry` · applies to Asset · confidence high

The callable booking method loads the schedule and, after its authorisation checks, passes the date, the optional start and end row indexes and the dimension checks unchanged to the internal booking routine. It requires write permission on the depreciation schedule, write permission on its asset and submit permission on Journal Entry.

**Refused when**

- The user may not write the depreciation schedule.
- The user may not write the linked asset.
- The user may not submit Journal Entries.

**Evidence** [depreciation.py L177–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L177-L192) `make_depreciation_entry`

---

<a id="e-assets-085"></a>

### E-ASSETS-085 · Range processing

`automation` · trigger `called-by:_make_depreciation_entry` · applies to Asset · confidence high

The internal booking routine uses today when no date is given. It loads the schedule and its asset, resolves the accounts, cost center and series, and uses the supplied dimension checks or, when none or an empty list is supplied, the standard ones. It processes schedule rows from the start index up to but not including the end index (zero-based); an empty start means 0 and an empty or zero end means the number of rows. A failure on one row is kept and the loop continues with the next row. The asset is then reloaded and its status refreshed. Only when no row failed is `depr_entry_posting_status` set to Successful and the reloaded schedule returned; otherwise the last error is raised.

**Refused when**

- Booking any row failed: the last posting error is raised after all rows have been tried.

**Edge cases**

- Because the last error is raised after the loop, the automatic batch rolls back the whole range, including rows that had posted successfully in it.

**Evidence** [depreciation.py L195–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L195-L238) `_make_depreciation_entry`; [depreciation.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L68-L70) `book_depreciation_entries`

**Tests cited** `TestAssetDepreciationSchedule.test_index_range_does_not_repost_booked_or_future_rows`

---

<a id="e-assets-086"></a>

### E-ASSETS-086 · Depreciation journal

`automation` · trigger `called-by:_make_journal_entry_for_depreciation` · applies to Asset · confidence high

A schedule row is skipped when it already has a journal entry or its date is after the booking date. Otherwise a Journal Entry of type Depreciation Entry is created, dated on the schedule date, with the company's depreciation series when set, the asset's company, the schedule's finance book and a remark naming the asset and the amount. The credit line is added before the debit line. The entry is saved without permission checks and is submitted only when Journal Entry has no workflow.

**Edge cases**

- When Journal Entry has a workflow the entry stays a draft; the schedule row is linked only when the journal is submitted, so a later run would treat the row as still unbooked.

**Evidence** [depreciation.py L241–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L241-L269) `_make_journal_entry_for_depreciation`; [depreciation.py L272–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L272-L282) `setup_journal_entry_metadata`; [journal_entry.py L463–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L463-L463) `JournalEntry.update_journal_entry_link_on_depr_schedule`

**Tests cited** `TestDepreciationBasics.test_post_depreciation_entries`

---

<a id="e-assets-087"></a>

### E-ASSETS-087 · Posting dimensions

`defaulting` · trigger `called-by:get_credit_and_debit_entry` · applies to Asset · confidence high

Both journal lines refer to the asset and carry the chosen cost center. For each accounting dimension check, a value the asset holds for that dimension is copied to both lines. When the asset has no value, the company's default dimension is used only where the check belongs to the asset's company and marks the dimension mandatory: mandatory for balance sheet fills the credit line, and mandatory for profit and loss fills the debit line. Otherwise the dimension is left unset.

**Edge cases**

- The balance sheet flag is applied to the credit line and the profit and loss flag to the debit line, even when an income type expense account swaps which account is on each side.

**Evidence** [depreciation.py L285–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L285-L314) `get_credit_and_debit_entry`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `<module>`

**Tests cited** `TestDepreciationBasics.test_depreciation_ignores_dimension_defaults_of_other_companies`

---

<a id="e-assets-088"></a>

### E-ASSETS-088 · Expense root direction

`posting` · trigger `called-by:get_credit_and_debit_entry` · applies to Asset · confidence high

Both lines carry the schedule row's depreciation amount in account currency. The sides depend on the `root_type` of the depreciation expense account. For an Expense account, that account is debited and the accumulated depreciation account credited. For an Income account, the accumulated depreciation account is debited and the expense account credited. Any other root type is refused.

**Refused when**

- The depreciation expense account is neither an Income nor an Expense account.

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

Submitting a Depreciation Entry changes asset values only for journal lines that refer to a named asset, use an account with `root_type` Expense and have a non-zero debit. For an asset that calculates depreciation, the first row of the Active schedule of the journal's finance book that has no journal entry, is dated on the posting date and has the same amount at debit precision is linked to the journal. Whether or not a row matched, the debit is subtracted from the carrying value of the finance book matching the journal (the first book otherwise), and the asset-level value is synchronised. For other assets the debit is subtracted directly from the asset's `value_after_depreciation`. The asset status and booked counts are then refreshed.

**Evidence** [depreciation.py L265–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L265-L269) `_make_journal_entry_for_depreciation`; [depreciation.py L272–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L272-L275) `setup_journal_entry_metadata`; [journal_entry.py L418–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L418-L464) `<module>`

**Tests cited** `TestDepreciationBasics.test_depr_schedule_link_matches_at_currency_precision`, `TestDepreciationBasics.test_manual_depreciation_entry_links_depreciation_schedule`

---

<a id="e-assets-090"></a>

### E-ASSETS-090 · Journal cancellation

`state` · trigger `on_cancel` · applies to Asset · confidence high

Cancelling a Depreciation Entry reverses the effect for journal lines that refer to a named asset, use an Expense root account and have a non-zero debit. For an asset without depreciation calculation, the debit is added back to the asset's `value_after_depreciation`. For a calculating asset, the Active schedules of its finance books are searched for the first row linked to this journal; its link is cleared and the debit is added back to that book's carrying value. If no row is found, the debit goes to the journal's finance book, or the first book. The asset-level value is then synchronised, and the status and booked counts refreshed.

**Evidence** [depreciation.py L265–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L265-L269) `_make_journal_entry_for_depreciation`; [depreciation.py L272–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L272-L275) `setup_journal_entry_metadata`; [journal_entry.py L549–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L549-L594) `<module>`

**Tests cited** `TestDepreciationBasics.test_depreciation_entry_cancellation`

---

<a id="e-assets-091"></a>

### E-ASSETS-091 · Failure notification

`automation` · trigger `called-by:set_depr_entry_posting_status_for_failed_assets` · applies to Asset · confidence high

Every asset that failed automatic booking gets `depr_entry_posting_status` set to Failed. An email is sent to the users holding the role configured in `role_to_notify_on_depreciation_failure`, or Accounts Manager when none is configured, and to System Managers when that gives no recipients. It lists links to the failed assets and to the error logs, comma separated in the order supplied, and asks the reader to forward it to the support team.

**Settings**

- Accounts Settings `role_to_notify_on_depreciation_failure` chooses first recipient group.

**Evidence** [depreciation.py L332–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L332-L334) `set_depr_entry_posting_status_for_failed_assets`; [depreciation.py L337–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L337-L351) `notify_depr_entry_posting_error`; [depreciation.py L354–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L354-L362) `get_comma_separated_links`; [depreciation.py L365–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L365-L380) `get_message_for_depr_entry_posting_error`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-assets-092"></a>

### E-ASSETS-092 · Scrap sequence

`validation` · trigger `api:erpnext.assets.doctype.asset.depreciation.scrap_asset` · applies to Asset · confidence high

Scrapping requires write permission on the asset and submit permission on Journal Entry. The disposal date is the given scrap date, or today, and it is written to the asset before the state and date checks run (rule [E-ASSETS-093](/kb/rules/e-assets-1/#e-assets-093)). Depreciation is then brought up to that date with a note linking to the scrap, the asset is reloaded and the disposal journal entry is created.

**Refused when**

- The user may not write the asset.
- The user may not submit Journal Entries.
- The asset is not submitted.
- The asset is already Cancelled, Sold, Scrapped or Capitalized; the status is named.

**Evidence** [depreciation.py L383–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L383-L395) `scrap_asset`; [depreciation.py L398–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L398-L404) `validate_asset_for_scrap`; [depreciation.py L445–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L445-L448) `get_note_for_scrap`

**Tests cited** `TestAsset.test_scrap_asset`, `TestAsset.test_scrap_asset_needs_journal_entry_permission`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-assets-093"></a>

### E-ASSETS-093 · Scrap chronology

`validation` · trigger `called-by:validate_scrap_date` · applies to Asset · confidence high

The scrap date may not be in the future and may not be earlier than the purchase date. For an asset that calculates depreciation, a scrap date earlier than the latest booked depreciation date of any finance book is also refused, unless the scrap date is the purchase date itself.

**Refused when**

- The scrap date is in the future.
- The scrap date is before the purchase date.
- The scrap date is after the purchase date but before the last depreciation entry.

**Evidence** [depreciation.py L407–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L407-L420) `validate_scrap_date`

**Tests cited** `TestAsset.test_scrap_asset`

---

<a id="e-assets-094"></a>

### E-ASSETS-094 · Latest booking

`integration` · trigger `called-by:get_last_depreciation_date` · applies to Asset · confidence high

The latest booked depreciation date of an asset is the newest schedule date, over its submitted depreciation schedules, among rows whose journal entry is not empty. The search is limited to one finance book only when a book is given. Nothing is returned when there is no such row.

**Evidence** [depreciation.py L423–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L423-L442) `get_last_depreciation_date`

**Tests cited** `TestAssetValueAdjustment.test_last_booked_depreciation_of_another_finance_book_is_ignored`

---

<a id="e-assets-095"></a>

### E-ASSETS-095 · Scrap voucher

`automation` · trigger `called-by:create_journal_entry_for_scrap` · applies to Asset · confidence high

Scrapping creates a Journal Entry of type Asset Disposal with the company's depreciation series, posted on the scrap date, with the asset's company and a remark naming the asset. Its lines are the disposal lines of rule [E-ASSETS-103](/kb/rules/e-assets-1/#e-assets-103), each referring to the asset; the scrap date is passed there in the position of the selling amount. The entry is saved without permission checks and submitted only when Journal Entry has no workflow. When a disposal journal is processed, each asset it names gets, once, the journal's posting date as `disposal_date` and the journal as `journal_entry_for_scrap`, and its status is recomputed. An activity record and a message with the journal link follow, also when a workflow left the entry unsubmitted.

**Evidence** [depreciation.py L451–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L451-L473) `create_journal_entry_for_scrap`; [journal_entry.py L466–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L466-L485) `<module>`

**Tests cited** `TestAsset.test_scrap_asset`

---

<a id="e-assets-096"></a>

### E-ASSETS-096 · Restore sequence

`state` · trigger `api:erpnext.assets.doctype.asset.depreciation.restore_asset` · applies to Asset · confidence high

Restoring a scrapped asset requires write permission on it and a saved `journal_entry_for_scrap`. The system reverses the depreciation booked for the disposal where rule [E-ASSETS-099](/kb/rules/e-assets-1/#e-assets-099) requires it, rebuilds the depreciation schedules with a restoration note, clears the disposal date and the scrap journal link and cancels that journal, refreshes the status and records the restoration.

**Refused when**

- The user may not write the asset.
- The asset has no scrap journal entry, so it is not scrapped and cannot be restored.

**Evidence** [depreciation.py L476–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L476-L487) `restore_asset`; [depreciation.py L490–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L490-L493) `get_note_for_restore`; [depreciation.py L496–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L496-L501) `cancel_journal_entry_for_scrap`

**Tests cited** `TestAsset.test_invoice_paid_after_asset_restore`

---

<a id="e-assets-097"></a>

### E-ASSETS-097 · Disposal cutoff

`automation` · trigger `called-by:depreciate_asset` · applies to Asset · confidence high

Before a disposal, only an asset that calculates depreciation is processed: its schedules are rebuilt up to the disposal date with the supplied note, depreciation is booked up to that date on each book's Active schedule, the asset is reloaded and a regional hook for cancelling depreciation entries is called, which does nothing by default. The counterpart used on restore rebuilds the schedules without a disposal date and updates the booked counts, also only for calculating assets.

**Edge cases**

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

On restore, each finance book's Active schedule is examined; books without a schedule or without rows are skipped. A schedule row dated exactly on the disposal date and linked to a journal is reversed only if the disposal date is in the future or is not the row's regular date. The regular date is the depreciation start date plus the row's zero-based position times the frequency in months, moved to the month end when the start date is a month end. Each reversal updates the book value (rule [E-ASSETS-101](/kb/rules/e-assets-1/#e-assets-101)), and the asset-level value is synchronised afterwards.

**Evidence** [depreciation.py L531–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L531-L545) `reverse_depreciation_entry_made_on_disposal`; [depreciation.py L548–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L548-L563) `disposal_was_made_on_original_schedule_date`; [depreciation.py L566–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L566-L570) `disposal_happens_in_the_future`

**Tests cited** `TestAssetDepreciationSchedule.test_depreciation_on_return_of_sold_asset`

---

<a id="e-assets-100"></a>

### E-ASSETS-100 · Restore reversal journal

`posting` · trigger `called-by:create_reverse_depreciation_entry` · applies to Asset · confidence high

The reversal of a depreciation journal is mapped from the submitted journal without permission checks. It keeps the naming series, account currency and exchange rate, records the original in `reversal_of` and swaps debit and credit in both company and account currency. It is dated today, every line refers to the asset, and it is submitted without permission checks while the flag `is_reverse_depr_entry` is set; the flag is cleared even if submission fails.

**Refused when**

- The source journal is itself a reversal: it must be cancelled instead.
- A submitted reversal of the journal already exists.
- Journal Entry has a workflow, which must be disabled temporarily.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | former credit | former debit | original base and account amounts | Linked reverse journal |

**Evidence** [depreciation.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L573-L597) `create_reverse_depreciation_entry`; [journal_entry.py L1851–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1851-L1903) `<module>`

---

<a id="e-assets-101"></a>

### E-ASSETS-101 · Restore book value

`calculation` · trigger `called-by:update_value_after_depreciation_on_asset_restore` · applies to Asset · confidence high

The journal entry link of the reversed schedule row is cleared without changing the row's modified timestamp. The amount of the reversal journal's first line (its account currency debit, or the credit when the debit is zero) is added to the finance book's carrying value, rounded to the precision of `value_after_depreciation` and saved.

**Formula**

Restored value = rounded sum of prior value and first reversal amount

**Evidence** [depreciation.py L600–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L600-L606) `update_value_after_depreciation_on_asset_restore`; [depreciation.py L609–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L609-L613) `get_depreciation_amount_in_je`

---

<a id="e-assets-102"></a>

### E-ASSETS-102 · Regain lines

`posting` · trigger `called-by:get_gl_entries_on_asset_regain` · applies to Asset · confidence high

The lines for regaining an asset are dated on the given date, or today. They debit the fixed asset account with the gross asset value and credit the accumulated depreciation account with the accumulated amount, both even when zero. The difference is the absolute carrying value minus the absolute selling amount (zero by default). A non-zero difference is put on the disposal account: a credit when positive, a debit when negative. Voucher type and number are set on all lines only when both are supplied.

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

The disposal lines are dated on the given date, or today. They credit the fixed asset account with the gross asset value and debit the accumulated depreciation account only when the accumulated amount is not zero. The selling amount (zero by default) minus the carrying value is put on the disposal account: a debit of the absolute difference when negative, a credit when positive, nothing when zero. Voucher type and number replace those of all lines only when both are supplied. Scrapping passes the date in place of the selling amount, which converts to zero.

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

Disposal figures come from a supplied non-empty snapshot, or are taken from the asset for the requested finance book. The gross value is net purchase amount plus additional asset cost plus the value adjustment amount, rounded to the precision of `net_purchase_amount`. Without depreciation calculation the adjustment is the asset's own; otherwise it is that of the first book matching the request (the first row when none is requested), or zero when none matches. Accumulated depreciation is gross value minus carrying value, at the same precision. The category's depreciation accounts and the company's disposal account and cost center are then resolved, and the asset's cost center takes precedence over the company's.

**Formula**

Gross = round(net + additional + adjustment). Accumulated = round(gross − carrying). Both use net precision

**Evidence** [depreciation.py L740–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L740-L763) `get_asset_details`; [depreciation.py L766–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L766-L771) `get_asset_disposal_values`; [depreciation.py L774–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L774-L781) `get_gross_asset_value`; [depreciation.py L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L784-L793) `get_value_adjustment_amount`

**Tests cited** `TestAsset.test_disposal_credits_revalued_asset_value`

---

<a id="e-assets-105"></a>

### E-ASSETS-105 · Depreciation accounts

`defaulting` · trigger `called-by:get_depreciation_accounts` · applies to Asset · confidence high

The accounts come from the asset category's row for the company. A fixed asset account is always required. Unless the category is marked `non_depreciable_category`, a missing accumulated depreciation account and a missing depreciation expense account are each taken from the company settings, and both must then exist.

**Refused when**

- The category has no fixed asset account for the company.
- A depreciable category still lacks an accumulated depreciation or depreciation expense account after the company fallback.

**Evidence** [depreciation.py L796–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L796-L839) `get_depreciation_accounts`

---

<a id="e-assets-106"></a>

### E-ASSETS-106 · Disposal defaults

`permission` · trigger `api:erpnext.assets.doctype.asset.depreciation.get_disposal_account_and_cost_center` · applies to Asset · confidence high

The disposal account and depreciation cost center are read from the company's `disposal_account` and `depreciation_cost_center`, and both are required, even when the asset has its own cost center. The callable version first requires read permission on the company.

**Refused when**

- The user may not read the company.
- The company has no gain or loss account for asset disposal.
- The company has no asset depreciation cost center.

**Evidence** [depreciation.py L863–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L863-L866) `get_disposal_account_and_cost_center`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

---

<a id="e-assets-107"></a>

### E-ASSETS-107 · Disposal preview bounds

`validation` · trigger `api:erpnext.assets.doctype.asset.depreciation.get_value_after_depreciation_on_disposal_date` · applies to Asset · confidence high

The preview of the carrying value on a disposal date requires read permission on the asset. The disposal date may not be before the purchase date for a Composite Component, which then returns the asset's `value_after_depreciation`. For other assets it may not be before the available for use date. On exactly that date the result is net purchase amount minus opening accumulated depreciation, whether or not depreciation is calculated. Later dates return `value_after_depreciation` for assets without calculation, and are otherwise computed as in rule [E-ASSETS-108](/kb/rules/e-assets-1/#e-assets-108).

**Refused when**

- The user may not read the asset.
- The disposal date is before the purchase date (Composite Component) or before the available for use date (other assets).

**Evidence** [depreciation.py L882–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L882-L889) `get_value_after_depreciation_on_disposal_date`; [depreciation.py L892–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L892-L910) `calculate_value_after_depreciation_on_disposal_date`; [depreciation.py L932–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L932-L938) `validate_disposal_date`

---

<a id="e-assets-108"></a>

### E-ASSETS-108 · Disposal preview schedule

`calculation` · trigger `called-by:calculate_value_after_depreciation_on_disposal_date` · applies to Asset · confidence high

For a calculating asset, the preview takes the first finance book matching the requested one, or the first row by default. It builds a temporary depreciation schedule up to the disposal date and subtracts the last row's accumulated depreciation from `net_purchase_amount`, rounded to that field's precision. A schedule with no rows is not guarded against.

**Edge cases**

- Additional asset cost and value adjustments are not included in this result.

**Formula**

Preview = round(net − last accumulated, net precision)

**Evidence** [depreciation.py L911–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L911-L929) `calculate_value_after_depreciation_on_disposal_date`

---

<a id="e-assets-109"></a>

### E-ASSETS-109 · Activity insertion

`automation` · trigger `called-by:add_asset_activity` · applies to Asset Activity · confidence high

An Asset Activity record is inserted for the given asset and subject, with the current session user and the current date and time. Permission and link checks are skipped.

**Evidence** [asset_activity.py L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L27-L36) `add_asset_activity`

**Tests cited** `TestAssetActivity.test_deleting_draft_asset_removes_its_activity_and_schedule`

---

<a id="e-assets-110"></a>

### E-ASSETS-110 · Activity list

`permission` · trigger `called-by:get_permission_query_conditions` · applies to Asset Activity · confidence high

The list filter for Asset Activity uses the requested user, or the session user. Administrator, and users without select permission on Asset, get no extra condition. For all others the list is restricted to activities whose asset is among the assets that user is permitted to see.

**Evidence** [asset_activity.py L39–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L39-L46) `get_permission_query_conditions`; [hooks.py L351–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L351-L351) `<module>`

**Tests cited** `TestAssetActivity.test_user_sees_only_the_activity_of_assets_they_can_read`

---

<a id="e-assets-111"></a>

### E-ASSETS-111 · Activity document

`permission` · trigger `called-by:has_permission` · applies to Asset Activity · confidence high

Access to a single Asset Activity record is checked against its asset, whatever the type of operation. A specified or session user without select permission on Asset is denied. Otherwise the check passes only if the linked asset appears in a permission-filtered list of assets for that user.

**Refused when**

- The user has no select permission on Asset, or cannot see the linked asset: access to the activity is denied.

**Evidence** [asset_activity.py L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L49-L54) `has_permission`; [hooks.py L375–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L375-L375) `<module>`

**Tests cited** `TestAssetActivity.test_user_sees_only_the_activity_of_assets_they_can_read`

---

<a id="e-assets-112"></a>

### E-ASSETS-112 · Capitalization validation

`validation` · trigger `validate` · applies to Asset Capitalization · confidence medium

Validating an Asset Capitalization checks the posting time and fills missing values, then checks in this order: target item, target asset, consumed stock rows, consumed asset rows, duplicate consumed assets, consumed asset depreciation dates and service rows. It then refreshes warehouse details and asset values, calculates the totals and sets the title to the target asset name, or else the target item code. Finally it runs the shared mandatory inventory dimension check, which is skipped for cancelled records and looks only at the `items`, `packed_items` and `supplied_items` tables, so it does not cover `stock_items` here. On each save with stock rows, their serial and batch bundles are set up.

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

Before cancellation, the target asset is loaded and, only if it is submitted, cancelled while marked as initiated by this capitalization. On cancellation, links from general ledger and stock ledger entries, valuation reposts, serial and batch bundles, assets and asset movements do not block it. The stock ledger is reversed first and then the general ledger, later entries are queued for reposting, the consumed assets are restored and finally the target asset cost is updated.

**Evidence** [asset_capitalization.py L126–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L126-L127) `AssetCapitalization.before_cancel`; [asset_capitalization.py L129–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L129-L136) `AssetCapitalization.cancel_target_asset`; [asset_capitalization.py L138–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L138-L151) `AssetCapitalization.on_cancel`

**Tests cited** `TestAssetCapitalization.test_capitalization_and_submitted_target_asset_are_cancelled_together`

---

<a id="e-assets-115"></a>

### E-ASSETS-115 · Fill missing fields

`defaulting` · trigger `called-by:AssetCapitalization.set_missing_values` · applies to Asset Capitalization · confidence high

Missing values on an Asset Capitalization are filled in a fixed order: target item defaults, target asset defaults, consumed stock rows, the grouped stock valuation (rule [E-ASSETS-116](/kb/rules/e-assets-1/#e-assets-116)), consumed asset rows and service rows. For each row the lookup gets the header values overlaid with the row values, and an asset row uses its own finance book or else the header's. A returned value is written only into an existing field that is empty. The exceptions, always overwritten, are `target_item_name`, `target_asset_name`, `item_name`, `asset_name`, `stock_uom`, `fixed_asset_account` and `valuation_rate`. The `for_validate` argument changes nothing.

**Evidence** [asset_capitalization.py L156–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L156-L198) `AssetCapitalization.set_missing_values`; [asset_capitalization.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L38-L46) `<module>`

---

<a id="e-assets-116"></a>

### E-ASSETS-116 · Shared stock valuation

`calculation` · trigger `called-by:AssetCapitalization.split_valuation_rate_for_grouped_stock_items` · applies to Asset Capitalization · confidence high

Consumed stock rows that share an item and warehouse, and are valued from the shared queue (rule [E-ASSETS-117](/kb/rules/e-assets-1/#e-assets-117)), are valued together when there are at least two of them. Taking the rows in order, the incoming rate is queried for the running total quantity as an outgoing quantity, without an error when no rate exists. The cumulative value is that rate times the running quantity, and each row's value is the cumulative value minus that of the rows before it. The row's `valuation_rate` is this value divided by its quantity, without a precision, or zero for a zero quantity. The row `amount` is quantity times rate, rounded to the amount precision.

**Formula**

Rate = (cumulative quantity × cumulative rate − prior cumulative value) / row quantity

**Evidence** [asset_capitalization.py L200–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L200-L222) `AssetCapitalization.split_valuation_rate_for_grouped_stock_items`

**Tests cited** `TestAssetCapitalization.test_grouped_stock_item_rows_split_fifo_rate`, `TestAssetCapitalization.test_grouped_serial_no_rows_split_fifo_rate_without_serial_no_wise_valuation`

---

<a id="e-assets-117"></a>

### E-ASSETS-117 · Queue eligibility

`validation` · trigger `called-by:AssetCapitalization.is_valued_from_shared_queue` · applies to Asset Capitalization · confidence high

A consumed stock row is valued from the shared queue when it has no serial number, batch number or serial and batch bundle. A row with any of these qualifies only when its item has serial numbers, has no batch numbers and does not use `use_serial_no_wise_valuation`.

**Evidence** [asset_capitalization.py L224–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L224-L238) `AssetCapitalization.is_valued_from_shared_queue`

**Tests cited** `TestAssetCapitalization.test_grouped_serial_no_rows_split_fifo_rate_without_serial_no_wise_valuation`

---

<a id="e-assets-118"></a>

### E-ASSETS-118 · Item lifetime

`validation` · trigger `called-by:AssetCapitalization.validate_target_item` · applies to Asset Capitalization · confidence high

The target item must be a fixed asset item. It, and every other item passed to the shared item check, must not be past its end of life or disabled. An `end_of_life` date of today or earlier counts as expired, and an empty or all-zero date is ignored. The stored end of life date and disabled flag are read again when the date passed in is empty or the disabled flag is not given.

**Refused when**

- The target item is not a fixed asset item.
- The item has reached its end of life.
- The item is disabled.

**Evidence** [asset_capitalization.py L240–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L240-L246) `AssetCapitalization.validate_target_item`; [asset_capitalization.py L365–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L365-L368) `AssetCapitalization.validate_item`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `<module>`

---

<a id="e-assets-119"></a>

### E-ASSETS-119 · Target eligibility

`validation` · trigger `called-by:AssetCapitalization.validate_target_asset` · applies to Asset Capitalization · confidence high

The target asset is mandatory. It must be a Composite Asset of the target item, must not have the status Scrapped, Sold or Capitalized, must still be a draft (neither submitted nor cancelled) and must belong to the company of the capitalization.

**Refused when**

- No target asset is given.
- The target asset is not a Composite Asset.
- The target asset belongs to another item.
- The target asset is Scrapped, Sold or Capitalized.
- The target asset is already submitted.
- The target asset is cancelled.
- The target asset belongs to another company.

**Evidence** [asset_capitalization.py L248–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L248-L273) `AssetCapitalization.validate_target_asset`; [asset_capitalization.py L370–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L370-L376) `AssetCapitalization.get_asset_for_validation`

**Tests cited** `TestAssetCapitalization.test_target_asset_is_mandatory`

---

<a id="e-assets-120"></a>

### E-ASSETS-120 · Stock source

`validation` · trigger `called-by:AssetCapitalization.validate_consumed_stock_item` · applies to Asset Capitalization · confidence high

Every consumed stock row with an item code is checked: the item must be a stock item, `stock_qty` must be greater than zero, and the item must pass the end of life and disabled check, in that order. Rows without an item code are not checked here.

**Refused when**

- The item is not a stock item.
- The quantity is zero or negative.

**Evidence** [asset_capitalization.py L275–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L275-L286) `AssetCapitalization.validate_consumed_stock_item`

---
