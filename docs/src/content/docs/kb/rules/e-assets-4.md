---
title: "E-ASSETS: rules 361 to 437"
description: "Rule catalogue for Fixed assets, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Fixed assets](/kb/assets-projects/e-assets/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-assets-361"></a>

### E-ASSETS-361 · Asset form: composite asset must be capitalized before submit

`validation` · trigger `client` · applies to Asset · confidence high

The browser blocks submission of an Asset whose `asset_type` is Composite Asset while the form has not learned of an active capitalization. On a draft composite asset, refresh asks the server (`has_active_capitalization`); when there is none, the form shows a notice and a button that opens a new Asset Capitalization for the asset, built by `create_asset_capitalization` from the company, asset, asset name and item code.

**Refused when**

- Submitting a composite asset without an active capitalization is refused with a request to capitalize it first.

**Evidence** [asset.js L84–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L84-L88) `<module>`; [asset.js L226–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L226-L248) `<module>`; [asset.js L622–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L622-L635) `<module>`

---

<a id="e-assets-362"></a>

### E-ASSETS-362 · Asset form: refresh resets and required fields

`defaulting` · trigger `client` · applies to Asset · confidence high

On refresh, `next_depreciation_date` is displayed only while the document is a draft. On a draft with `calculate_depreciation` on and `is_fully_depreciated` ticked, the form unticks `is_fully_depreciated`; the same happens when `calculate_depreciation` is switched on. On a draft, and whenever the flag changes, `finance_books` is made mandatory exactly when `calculate_depreciation` is on. The currency label of `net_purchase_amount` follows the company currency, and changing the company updates labels and accounting dimensions.

**Evidence** [asset.js L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L38-L41) `<module>`; [asset.js L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L91-L99) `<module>`; [asset.js L226–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L226-L227) `<module>`; [asset.js L252–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L252-L253) `<module>`; [asset.js L752–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L752-L757) `<module>`

---

<a id="e-assets-363"></a>

### E-ASSETS-363 · Asset form: create actions by status

`automation` · trigger `client` · applies to Asset · confidence high

On a submitted asset, the form offers creating an Asset Value Adjustment and an Asset Repair when the status is Submitted or Partially Depreciated. It offers a manual Depreciation Entry only when `calculate_depreciation` is off and the status is Submitted, Partially Depreciated or Fully Depreciated; that button calls `make_journal_entry` and opens the returned draft. Value adjustment and repair drafts come from `create_asset_value_adjustment` and `create_asset_repair`.

**Evidence** [asset.js L101–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L101-L138) `<module>`; [asset.js L353–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L353-L366) `<module>`; [asset.js L607–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L607-L620) `<module>`; [asset.js L736–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L736-L750) `<module>`

---

<a id="e-assets-364"></a>

### E-ASSETS-364 · Asset form: lifecycle actions by status

`automation` · trigger `client` · applies to Asset · confidence medium

On a submitted asset with status Submitted, Partially Depreciated or Fully Depreciated, the form offers Split, Transfer, Scrap and Sell actions. It also offers Maintain Asset when `maintenance_required` is ticked and the record has no `maintenance_schedule` value, which opens a draft from `create_asset_maintenance`; a Fully Depreciated asset additionally offers a repair action. A Scrapped asset offers only Restore among these actions.

**Edge cases**

- The `maintenance_schedule` value tested by the form is not a field of the Asset definition, so the condition depends on `maintenance_required` in practice.

**Evidence** [asset.js L140–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L140-L199) `<module>`; [asset.js L590–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L590-L605) `<module>`; [asset.json L341–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L341-L347) `<module>`

---

<a id="e-assets-365"></a>

### E-ASSETS-365 · Asset form: accounting ledger button

`report` · trigger `client` · applies to Asset · confidence high

A submitted asset offers a General Ledger view filtered to the asset name as voucher, the company, and `available_for_use_date` as both start and end date. The button is withheld for status Capitalized, for Existing Asset or Composite Component assets that have neither a purchase receipt nor a purchase invoice, and when the asset category does not have `enable_cwip_accounting` on. When `depr_entry_posting_status` is Failed, a red headline says that posting depreciation entries failed.

**Evidence** [asset.js L201–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L201-L222) `<module>`; [asset.js L256–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L256-L289) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-assets-366"></a>

### E-ASSETS-366 · Asset form: purchase reference fields

`validation` · trigger `client` · applies to Asset · confidence high

Refresh, a change of `asset_type` and a change of either purchase link rearrange the four purchase reference fields. On a submitted asset `purchase_receipt`, `purchase_receipt_item`, `purchase_invoice` and `purchase_invoice_item` are read-only. On an unsubmitted Existing Asset or Composite Asset all four are cleared. With a purchase receipt chosen, its item row becomes mandatory and the invoice pair is cleared and locked; with a purchase invoice chosen, the reverse applies. With neither chosen, both `purchase_receipt` and `purchase_invoice` are marked mandatory.

**Evidence** [asset.js L291–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L291-L351) `<module>`; [asset.js L577–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L577-L588) `<module>`

---

<a id="e-assets-367"></a>

### E-ASSETS-367 · Asset form: defaults copied from the purchase document

`defaulting` · trigger `client` · applies to Asset · confidence high

Choosing a purchase receipt or invoice without an `item_code` clears the choice and asks for the item first. Otherwise the form calls `get_values_from_purchase_doc` with the chosen document (the receipt takes precedence), the item and, for a saved asset, the asset name. It copies `company`, `purchase_date`, `net_purchase_amount`, `purchase_amount` (equal to the net purchase amount), `asset_quantity` and `cost_center`, sets `location` only when one is returned, and sets the matching item row field.

**Refused when**

- Selecting a purchase document before the item code is rejected and the selection is cleared.

**Evidence** [asset.js L782–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L782-L810) `<module>`; [asset.js L812–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L812-L843) `<module>`

---

<a id="e-assets-368"></a>

### E-ASSETS-368 · Asset form: composite asset purchase amount

`defaulting` · trigger `client` · applies to Asset · confidence high

While an asset is a draft, choosing type Composite Asset sets an empty `net_purchase_amount` to 0; choosing any other type makes `net_purchase_amount` editable again.

**Evidence** [asset.js L577–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L577-L588) `<module>`

---

<a id="e-assets-369"></a>

### E-ASSETS-369 · Asset form: finance book defaults from category

`defaulting` · trigger `client` · applies to Asset · confidence high

Changing `item_code` or `calculate_depreciation` reloads the finance book rows when the item, the depreciation flag and `net_purchase_amount` are all set, and otherwise empties `finance_books`. The rows come from `get_item_details` for the item, category, net purchase amount and available-for-use date, and are applied only if the item and amount are still the ones sent. Changing `net_purchase_amount` loads them when the table is empty and those three values are set.

**Evidence** [asset.js L544–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L544-L575) `<module>`; [asset.js L758–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L758-L762) `<module>`; [asset.js L765–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L765-L780) `<module>`

---

<a id="e-assets-370"></a>

### E-ASSETS-370 · Asset form: salvage value and percentage stay in step

`calculation` · trigger `client` · applies to Asset Finance Book · confidence high

In the browser, editing `salvage_value_percentage` on a finance book row sets `expected_value_after_useful_life` to net purchase amount times percentage divided by 100, rounded to the precision of `net_purchase_amount`. Editing the expected value sets the percentage to expected value times 100 divided by net purchase amount, rounded to the percentage precision. A flag stops the two edits from triggering each other. When `net_purchase_amount` changes, every row with a non-zero percentage has its expected value recomputed the same way and its rate refreshed.

**Formula**

expected value = net purchase amount * salvage_value_percentage / 100; salvage_value_percentage = expected value * 100 / net purchase amount

**Evidence** [asset.js L765–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L765-L776) `<module>`; [asset.js L879–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L879-L912) `<module>`; [asset.js L921–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L921-L944) `<module>`

---

<a id="e-assets-371"></a>

### E-ASSETS-371 · Asset form: suggested depreciation rate

`calculation` · trigger `client` · applies to Asset Finance Book · confidence high

Changing the method, expected value, frequency or number of depreciations on a finance book row asks the server (`get_depreciation_rate`) for a rate, but only when the number of depreciations, frequency and expected value are all non-zero. It does nothing for a Written Down Value row whose rate was typed by the user (`is_rate_of_depreciation_entered`). A returned rate is rounded to the rate field precision, stored, and the typed flag is then reset to 0. Editing `rate_of_depreciation` sets the flag to 1 when the rate is non-zero and 0 otherwise.

**Evidence** [asset.js L845–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L845-L877) `<module>`; [asset.js L915–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L915-L932) `<module>`; [asset.js L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L946-L959) `<module>`

---

<a id="e-assets-372"></a>

### E-ASSETS-372 · Asset form: depreciation start date floor

`validation` · trigger `client` · applies to Asset Finance Book · confidence high

When a finance book row gets a `depreciation_start_date` earlier than the asset `available_for_use_date`, the browser warns and clears the date. An equal date is accepted.

**Refused when**

- A depreciation posting date earlier than the available-for-use date is cleared with a warning.

**Evidence** [asset.js L961–968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L961-L968) `<module>`

---

<a id="e-assets-373"></a>

### E-ASSETS-373 · Asset form: depreciation schedule table

`report` · trigger `client` · applies to Asset · confidence high

On a submitted asset with at most one finance book and depreciation calculation on, the form loads the Active depreciation schedule of the first finance book (`get_asset_depreciation_schedule`) and shows a table of row number, date, depreciation amount, accumulated amount and journal entry, with a shift column when the schedule is `shift_based`. With more than one finance book neither the table nor the value chart is drawn.

**Evidence** [asset.js L447–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L447-L450) `<module>`; [asset.js L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L455-L455) `<module>`; [asset.js L470–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L470-L480) `<module>`; [asset.js L499–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L499-L500) `<module>`; [asset.js L368–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L368-L419) `<module>`

---

<a id="e-assets-374"></a>

### E-ASSETS-374 · Asset form: asset value chart

`calculation` · trigger `client` · applies to Asset · confidence high

The value chart starts at `purchase_date` with `net_purchase_amount`. With depreciation calculation on, an opening accumulated depreciation adds a point one depreciation period before the first start date equal to net purchase amount less the opening amount; each schedule row then adds net purchase amount less its accumulated amount, except that unposted rows of a Scrapped or Sold asset are left blank. Without calculation, the opening point is dated at record creation and each manual depreciation entry (`get_manual_depreciation_entries`) subtracts its value from the previous point. A Scrapped or Sold asset ends with 0 at `disposal_date`. Values are rounded to the precision of `net_purchase_amount`.

**Evidence** [asset.js L452–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L452-L468) `<module>`; [asset.js L482–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L482-L498) `<module>`; [asset.js L501–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L501-L526) `<module>`

---

<a id="e-assets-375"></a>

### E-ASSETS-375 · Asset form: sell dialog

`validation` · trigger `client` · applies to Asset · confidence high

The Sell action asks for a whole quantity. It must be greater than zero and no more than `asset_quantity`. Selling less than the full quantity first asks for confirmation that the remainder will be split into a new asset and that this cannot be undone. The form then calls `make_sales_invoice` with the asset, item, company, serial number and quantity and opens the returned draft.

**Refused when**

- A sell quantity of zero or less is refused.
- A sell quantity above the asset quantity is refused.

**Evidence** [asset.js L638–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L638-L698) `<module>`

---

<a id="e-assets-376"></a>

### E-ASSETS-376 · Asset form: split, transfer, scrap and restore dialogs

`integration` · trigger `client` · applies to Asset · confidence high

Split asks for a whole `split_qty` and calls `split_asset`, then opens the returned asset. Transfer calls `make_asset_movement` for the one asset with purpose Transfer and opens the draft. Scrap asks for a mandatory `scrap_date` and calls `scrap_asset`, then reloads. Restore asks for confirmation and calls `restore_asset`, then reloads.

**Evidence** [asset.js L700–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L700-L734) `<module>`; [asset.js L971–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L971-L1010) `<module>`; [asset.js L1012–1027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L1012-L1027) `<module>`

---

<a id="e-assets-377"></a>

### E-ASSETS-377 · Asset form: movement from the connections menu

`integration` · trigger `client` · applies to Asset · confidence high

Creating an Asset Movement from an asset record calls `make_asset_movement` with that one asset and opens the returned unsaved movement.

**Evidence** [asset.js L46–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L46-L62) `<module>`

---

<a id="e-assets-378"></a>

### E-ASSETS-378 · Asset list: status indicators and bulk movement

`report` · trigger `client` · applies to Asset · confidence high

The Asset list colours each status: Fully Depreciated, Sold and Receipt green; Partially Depreciated, Capitalized, Scrapped and Out of Order grey; Work In Progress, In Maintenance and Issue orange; Submitted blue; Draft (or any record with `docstatus` 0 not matched earlier) red. Other statuses get no custom indicator. A list action creates one movement draft for all ticked assets through `make_asset_movement`.

**Evidence** [asset_list.js L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset_list.js#L1-L30) `<module>`; [asset_list.js L31–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset_list.js#L31-L48) `<module>`

---

<a id="e-assets-379"></a>

### E-ASSETS-379 · Capitalization form: pickers for target and consumed assets

`defaulting` · trigger `client` · applies to Asset Capitalization · confidence high

On an Asset Capitalization the target item picker offers fixed-asset non-stock items, and the target asset picker offers draft assets (`docstatus` 0) of type Composite Asset. The consumed asset picker offers submitted assets whose status is not Draft, Scrapped, Sold or Capitalized, and excludes the target asset.

**Evidence** [asset_capitalization.js L36–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L36-L59) `<module>`

---

<a id="e-assets-380"></a>

### E-ASSETS-380 · Capitalization form: pickers for rows

`defaulting` · trigger `client` · applies to Asset Capitalization · confidence high

Stock rows offer only stock items; service rows offer only items that are neither stock items nor fixed assets. The batch picker uses the item, warehouse and posting date (today when empty). The bundle picker offers bundles of the row item for this document type and either this document or none, not cancelled. The service expense account picker offers non-group accounts of the company with type Tax, Expense Account, Income Account, Expenses Included In Valuation or Expenses Included In Asset Valuation. Cancelling all linked documents skips Serial and Batch Bundle and Asset Movement.

**Refused when**

- Opening the batch picker on a row without an item code is refused.

**Evidence** [asset_capitalization.js L7–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L7-L9) `<module>`; [asset_capitalization.js L61–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L61-L116) `<module>`; [asset_capitalization.js L118–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L118-L126) `<module>`

---

<a id="e-assets-381"></a>

### E-ASSETS-381 · Capitalization form: loading rows tagged to the target asset

`defaulting` · trigger `client` · applies to Asset Capitalization · confidence high

Choosing a target asset calls `get_items_tagged_to_wip_composite_asset` with the asset, finance book, posting date and time. Returned stock rows replace the whole `stock_items` table and returned asset rows replace the whole `asset_items` table; an empty list leaves that table as it is. Totals are then recalculated and the target asset details are fetched with `get_target_asset_details`. Choosing a target item fetches its name and cost center with `get_target_item_details`.

**Evidence** [asset_capitalization.js L130–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L130-L178) `<module>`; [asset_capitalization.js L286–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L286-L324) `<module>`

---

<a id="e-assets-382"></a>

### E-ASSETS-382 · Capitalization form: row lookups and refresh triggers

`automation` · trigger `client` · applies to Asset Capitalization · confidence high

Entering a stock item fetches its row defaults and, when the row has a warehouse, reprices all stock rows with `set_warehouse_details`. Entering a consumed asset or changing its row finance book fetches its values using the row or header finance book. Entering a service item fetches its defaults. A change of warehouse, bundle, stock quantity or posting time, or removal of stock rows (grouped within 300 milliseconds), reprices all stock rows; a change of posting date reprices stock rows and then refreshes all asset values (`set_asset_values`), and a header finance book change refreshes asset values.

**Evidence** [asset_capitalization.js L180–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L180-L242) `<module>`; [asset_capitalization.js L267–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L267-L268) `<module>`; [asset_capitalization.js L326–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L326-L436) `<module>`

---

<a id="e-assets-383"></a>

### E-ASSETS-383 · Capitalization form: cost center and dimension handling

`defaulting` · trigger `client` · applies to Asset Capitalization · confidence high

Changing the company clears `cost_center` on the header and on every stock, asset and service row, then updates the accounting dimensions. A newly added stock or asset row copies the dimensions of the first row of its table.

**Edge cases**

- The handler meant for new service rows is named `serivce_items_add`, so service rows do not copy dimensions from the first row.

**Evidence** [asset_capitalization.js L244–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L244-L265) `<module>`; [asset_capitalization.js L278–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L278-L284) `<module>`

---

<a id="e-assets-384"></a>

### E-ASSETS-384 · Capitalization form: totals calculation

`calculation` · trigger `client` · applies to Asset Capitalization · confidence high

The browser computes each stock row `amount` as `stock_qty` times `valuation_rate` and each service row `amount` as `qty` times `rate`, both rounded to the amount precision, and rounds each asset row `asset_value` to its precision. It sums each table into `stock_items_total`, `asset_items_total` and `service_items_total`, rounds each total, adds them into `total_value`, rounds again, and sets `target_incoming_rate` equal to `total_value`. Removing asset or service rows and changing `qty` or `rate` recalculates.

**Formula**

total_value = sum(stock_qty * valuation_rate) + sum(asset_value) + sum(qty * rate); target_incoming_rate = total_value

**Evidence** [asset_capitalization.js L236–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L236-L242) `<module>`; [asset_capitalization.js L270–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L270-L276) `<module>`; [asset_capitalization.js L438–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L438-L474) `<module>`

---

<a id="e-assets-385"></a>

### E-ASSETS-385 · Capitalization form: ledger views and serial fields

`report` · trigger `client` · applies to Asset Capitalization · confidence high

On refresh the form offers the general ledger view, toggles the serial and batch entry fields, and offers the stock ledger view when there are stock rows.

**Evidence** [asset_capitalization.js L17–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.js#L17-L23) `<module>`

---

<a id="e-assets-386"></a>

### E-ASSETS-386 · Asset Category form: account pickers and fetches

`defaulting` · trigger `client` · applies to Asset Category · confidence high

In the accounts table of an Asset Category each picker is limited to non-group accounts of the row company (`company_name`): the fixed asset account to type Fixed Asset with root type Asset, accumulated depreciation to type Accumulated Depreciation, depreciation expense to type Depreciation with root type Expense or Income, and capital work in progress to type Capital Work in Progress. Choosing the company also fetches `accumulated_depreciation_account` and `depreciation_expense_account` from the company record.

**Evidence** [asset_category.js L5–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.js#L5-L54) `<module>`

---

<a id="e-assets-387"></a>

### E-ASSETS-387 · Depreciation schedule form: which cells are editable

`state` · trigger `client` · applies to Asset Depreciation Schedule · confidence high

On opening a depreciation schedule, its row table is enabled only for the Manual method or a `shift_based` schedule. Row date (`schedule_date`) and `depreciation_amount` are editable only for Manual, and `shift` only when the schedule is shift based.

**Evidence** [asset_depreciation_schedule.js L6–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.js#L6-L24) `<module>`

---

<a id="e-assets-388"></a>

### E-ASSETS-388 · Depreciation schedule form: accumulated amounts and manual booking

`calculation` · trigger `client` · applies to Asset Depreciation Schedule · confidence high

For the Manual method, editing a row amount recomputes every row `accumulated_depreciation_amount` as the opening accumulated depreciation plus the running sum of row amounts, without rounding in the browser. The make entry button on a row without a journal entry calls `make_depreciation_entry` with the schedule and the row date (with a 1000 millisecond debounce) and refreshes the form.

**Formula**

accumulated[i] = opening_accumulated_depreciation + sum of depreciation_amount for rows 1..i

**Evidence** [asset_depreciation_schedule.js L27–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.js#L27-L49) `<module>`; [asset_depreciation_schedule.js L51–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.js#L51-L65) `<module>`

---

<a id="e-assets-389"></a>

### E-ASSETS-389 · Maintenance plan form: pickers and indicators

`defaulting` · trigger `client` · applies to Asset Maintenance · confidence high

The asset picker offers submitted assets of the plan company. The task assignee picker is served by `get_team_members` for the chosen maintenance team. Task rows are coloured orange when Overdue, red when Cancelled and blue otherwise.

**Evidence** [asset_maintenance.js L5–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.js#L5-L34) `<module>`

---

<a id="e-assets-390"></a>

### E-ASSETS-390 · Maintenance plan form: log dashboard

`report` · trigger `client` · applies to Asset Maintenance · confidence high

A saved maintenance plan asks `get_maintenance_log` for the asset and shows one line per maintenance status with its count; clicking it opens the Asset Maintenance Log list filtered by that asset and status.

**Evidence** [asset_maintenance.js L36–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.js#L36-L76) `<module>`

---

<a id="e-assets-392"></a>

### E-ASSETS-392 · Maintenance log form and list

`defaulting` · trigger `client` · applies to Asset Maintenance Log · confidence high

The task picker on a maintenance log is served by `get_maintenance_tasks` for the chosen maintenance plan. The list colours Planned orange, Completed green, and Cancelled and Overdue red.

**Evidence** [asset_maintenance_log.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log.js#L5-L14) `<module>`; [asset_maintenance_log_list.js L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log_list.js#L4-L29) `<module>`

---

<a id="e-assets-393"></a>

### E-ASSETS-393 · Maintenance log calendar

`report` · trigger `client` · applies to Asset Maintenance Log · confidence high

The calendar view places each maintenance log on its `due_date` (as both start and end), titled by `task`, with a filter on `asset_name` that is defined as a link to Asset Maintenance, and reads events through the generic calendar method `get_events`.

**Evidence** [asset_maintenance_log_calendar.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance_log/asset_maintenance_log_calendar.js#L4-L22) `<module>`

---

<a id="e-assets-397"></a>

### E-ASSETS-397 · Repair form: pickers

`defaulting` · trigger `client` · applies to Asset Repair · confidence high

On an Asset Repair the asset picker offers submitted assets of the company, the cost center picker non-group cost centers, the project picker company projects and the consumed warehouse picker non-group company warehouses. The invoice picker is served by `get_purchase_invoice` and the expense account picker by `get_expense_accounts` for the chosen invoice. The bundle picker offers non-cancelled bundles of the row item for this document or none. Cancelling all linked documents skips Serial and Batch Bundle and Stock Entry.

**Evidence** [asset_repair.js L5–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L5-L73) `<module>`; [asset_repair.js L78–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L78-L86) `<module>`

---

<a id="e-assets-398"></a>

### E-ASSETS-398 · Repair form: ledger button and capitalisation lock

`state` · trigger `client` · applies to Asset Repair · confidence high

For a submitted or cancelled repair the form offers a General Ledger view for this voucher, from `completion_date` to the last modification date, including cancelled entries when the repair is cancelled. When the chosen asset is Fully Depreciated, the `capitalize_repair_cost` box is made read-only.

**Evidence** [asset_repair.js L87–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L87-L116) `<module>`

---

<a id="e-assets-399"></a>

### E-ASSETS-399 · Repair form: completion date and downtime

`calculation` · trigger `client` · applies to Asset Repair · confidence high

Setting `repair_status` to Completed fills an empty `completion_date` with the current system date and time. Downtime is computed only when the status is Completed and both failure and completion dates exist: the form calls `get_downtime` and stores the result followed by the text Hrs; otherwise `downtime` is cleared. A change of completion date also reprices consumed rows.

**Edge cases**

- A computed downtime of zero is treated as no result, so the field is not updated.

**Evidence** [asset_repair.js L118–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L118-L154) `<module>`

---

<a id="e-assets-400"></a>

### E-ASSETS-400 · Repair form: consumed item rates

`calculation` · trigger `client` · applies to Asset Repair · confidence high

For a consumed row the form asks the stock service `get_incoming_rate` for the rate at the completion date and time (now when empty), for an outward quantity equal to minus `consumed_quantity`, with the row serial numbers or bundle, and stores it in `valuation_rate`. Changing the item or warehouse clears the bundle and serial numbers first; a warehouse cannot be set before an item. `total_value` is `consumed_quantity` times `valuation_rate`. Changing the quantity reprices only rows that have a warehouse and no bundle.

**Refused when**

- Choosing a warehouse before an item code shows a message and clears the warehouse.

**Formula**

total_value = consumed_quantity * valuation_rate

**Evidence** [asset_repair.js L167–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L167-L204) `<module>`; [asset_repair.js L255–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L255-L291) `<module>`

---

<a id="e-assets-401"></a>

### E-ASSETS-401 · Repair form: serial and batch selection

`defaulting` · trigger `client` · applies to Asset Repair · confidence high

The pick button on a consumed row opens the serial and batch selector only for items with batch or serial numbers, as an outward transaction when the quantity is above 0 and inward otherwise, dated at the completion date and time. The chosen bundle is stored, `use_serial_batch_fields` is set to 0, and the row takes the bundle average rate and the absolute total quantity.

**Evidence** [asset_repair.js L293–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L293-L323) `<module>`; [asset_repair.js L175–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L175-L179) `<module>`

---

<a id="e-assets-402"></a>

### E-ASSETS-402 · Repair form: clearing consumed rows

`automation` · trigger `client` · applies to Asset Repair · confidence medium

When the `stock_consumption` value changes to empty, the form deletes every consumed item row.

**Open questions**

- The Asset Repair definition has no `stock_consumption` field, although it also appears in the mandatory expression of `stock_items`, so this handler and that expression appear never to take effect.

**Evidence** [asset_repair.js L156–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L156-L165) `<module>`; [asset_repair.json L158–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.json#L158-L164) `<module>`

---

<a id="e-assets-404"></a>

### E-ASSETS-404 · Repair list: status indicators

`report` · trigger `client` · applies to Asset Repair · confidence high

The Asset Repair list colours Pending orange, Completed green and Cancelled red.

**Evidence** [asset_repair_list.js L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair_list.js#L1-L12) `<module>`

---

<a id="e-assets-405"></a>

### E-ASSETS-405 · Shift allocation form: pickers and editable cells

`state` · trigger `client` · applies to Asset Shift Allocation · confidence high

The asset picker offers submitted assets of the company. In the schedule table only the `shift` column is editable; `schedule_date` and `depreciation_amount` are locked.

**Evidence** [asset_shift_allocation.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_shift_allocation/asset_shift_allocation.js#L4-L22) `<module>`

---

<a id="e-assets-406"></a>

### E-ASSETS-406 · Value adjustment form: pickers and dimension copy

`defaulting` · trigger `client` · applies to Asset Value Adjustment · confidence high

The asset picker offers submitted assets with `calculate_depreciation` on. The cost center and difference account pickers offer non-group records of the company. Choosing an asset calls `get_value_of_accounting_dimensions` to load the asset dimensions.

**Evidence** [asset_value_adjustment.js L7–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L7-L32) `<module>`; [asset_value_adjustment.js L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L46-L47) `<module>`; [asset_value_adjustment.js L68–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L68-L76) `<module>`

---

<a id="e-assets-407"></a>

### E-ASSETS-407 · Value adjustment form: current value refresh

`automation` · trigger `client` · applies to Asset Value Adjustment · confidence high

The form recomputes the current asset value on the server (`set_current_asset_value`) when an asset is chosen, when `finance_book` or `date` changes, and when a new unsaved record already has an asset. Nothing is called without an asset.

**Evidence** [asset_value_adjustment.js L34–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L34-L37) `<module>`; [asset_value_adjustment.js L46–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L46-L66) `<module>`

---

<a id="e-assets-408"></a>

### E-ASSETS-408 · Location form and tree

`defaulting` · trigger `client` · applies to Location · confidence high

The parent picker of a Location offers only group locations. When the form renders, a record without a drawn map but with latitude and longitude centres the map there at zoom 13; in every other case the latitude and longitude are overwritten with the current map centre. The tree view loads nodes with `get_children`, adds them with `add_node`, is filtered by a group location, uses All Locations as the root label, and offers a new location only to users who may create Location.

**Evidence** [location.js L5–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.js#L5-L22) `<module>`; [location_tree.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location_tree.js#L1-L32) `<module>`

---

<a id="e-assets-409"></a>

### E-ASSETS-409 · Fixed Asset Register: access and layout

`permission` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register · confidence high

The Fixed Asset Register is a script report on Asset that the roles Accounts User and Quality Manager may run. The report definition adds a total row to the result.

**Evidence** [fixed_asset_register.json L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.json#L1-L29) `<module>`; [fixed_asset_register.js L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.js#L4-L13) `<module>`

---

<a id="e-assets-410"></a>

### E-ASSETS-410 · Transaction clean-up when an asset is deleted

`state` · trigger `on_trash` · applies to Asset · confidence high

Deleting an asset first runs the clean-up shared by transaction documents. A cancelled asset cannot be deleted while the immutable ledger is enabled. Otherwise references to the asset in reposting and unreconciliation records are removed, together with its serial and batch bundles that are not submitted. When the accounts setting `delete_linked_ledger_entries` is on, the asset's exchange gain or loss journal, payment ledger rows, general ledger rows and stock ledger rows are deleted as well.

**Settings**

- Accounts Settings `delete_linked_ledger_entries`, when on, makes deletion remove the ledger rows of the voucher.

**Refused when**

- Deleting a cancelled asset is refused while the immutable ledger is enabled, with a message that cancelled transactions cannot be deleted.

**Evidence** [accounts_controller.py L604–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L615) `AccountsController.on_trash`; [accounts_controller.py L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L618-L641) `AccountsController.on_trash`; [accounts_controller.py L643–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L647) `AccountsController.remove_serial_and_batch_bundle`; [asset.py L300–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L300-L301) `Asset.on_trash`

---

<a id="e-assets-411"></a>

### E-ASSETS-411 · Account prerequisites of the manual depreciation lookup

`validation` · trigger `api:erpnext.assets.doctype.asset.asset.Asset.get_manual_depreciation_entries and called-by:Asset.delete_depreciation_entries` · applies to Asset · confidence high

Before reading manual depreciation rows (rule [E-ASSETS-047](/kb/rules/e-assets-1/#e-assets-047)), the depreciation accounts of the asset's category and company are resolved, and a missing account refuses the whole lookup. The fixed asset account must be set on the category row for the company. Unless the category is non-depreciable, the accumulated depreciation and depreciation expense accounts fall back to the Company fields of the same names and both must end up set. The lookup is also exposed to the client as a document method, and it is reached during cancellation of an asset that does not calculate depreciation.

**Conditions**

- The account checks run before any ledger row is read.

**Settings**

- Company `accumulated_depreciation_account` and `depreciation_expense_account` fill empty category accounts for depreciable categories.

**Refused when**

- When the category has no fixed asset account for the company, the lookup is refused and the user is asked to set it on the category.
- When a depreciable category and its company together do not provide both depreciation accounts, the lookup is refused and the user is asked to set them.

**Edge cases**

- For a non-depreciable category without an expense account on the category row, the lookup searches for an empty account and returns nothing.

**Evidence** [asset.py L1022–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1022-L1033) `Asset.get_manual_depreciation_entries`; [depreciation.py L799–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L799-L839) `get_depreciation_accounts`; [asset.py L896–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L896-L897) `Asset.delete_depreciation_entries`

**Tests cited** `TestDepreciationBasics.test_manual_depreciation_for_existing_asset`

---

<a id="e-assets-412"></a>

### E-ASSETS-412 · Refusals and missing checks of the sale draft

`validation` · trigger `api:erpnext.assets.doctype.asset.asset.make_sales_invoice` · applies to Asset, Sales Invoice · confidence high

Building the sales invoice draft from an asset (rule [E-ASSETS-058](/kb/rules/e-assets-1/#e-assets-058)) is refused when the requested company has no `disposal_account` or no `depreciation_cost_center`. The endpoint itself makes no permission check, does not compare the asset's company or item with the arguments, and does not limit the quantity; the values are copied as given.

**Settings**

- Company `disposal_account` becomes the income account of the line and Company `depreciation_cost_center` its cost center.

**Refused when**

- When the company has no gain or loss account on asset disposal, the user is asked to set it on the Company.
- When the company has no asset depreciation cost center, the user is asked to set it on the Company.

**Evidence** [asset.py L1350–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1350-L1380) `make_sales_invoice`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

---

<a id="e-assets-413"></a>

### E-ASSETS-413 · Related-document draft builders do not authorise or verify their input

`permission` · trigger `api:erpnext.assets.doctype.asset.asset.create_asset_maintenance, create_asset_repair, create_asset_capitalization, create_asset_value_adjustment` · applies to Asset Maintenance, Asset Repair, Asset Capitalization, Asset Value Adjustment · confidence high

The four endpoints that start a maintenance, repair, capitalization or value adjustment record from an asset only fill a new document with the arguments received and return it. None of them reads the asset, checks a permission or checks the asset's status, and nothing is saved. Any rule about which assets may use these records therefore has to be enforced when the returned document is saved, or by the form that offers the action.

**Evidence** [asset.py L1383–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1383-L1395) `create_asset_maintenance`; [asset.py L1398–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1398-L1402) `create_asset_repair`; [asset.py L1405–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1405-L1416) `create_asset_capitalization`; [asset.py L1419–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1419-L1423) `create_asset_value_adjustment`

---

<a id="e-assets-414"></a>

### E-ASSETS-414 · Permissions and caller values of the immediate movement

`permission` · trigger `api:erpnext.assets.doctype.asset.asset.transfer_asset` · applies to Asset Movement · confidence medium

The immediate movement endpoint (rule [E-ASSETS-063](/kb/rules/e-assets-1/#e-assets-063)) accepts only POST requests and builds the movement from whatever fields the decoded arguments contain, including its purpose and asset rows. Insert and submit are called without any bypass flag, so the normal create and submit permissions and all movement validations apply. The quantity derived from a serial number list is placed on the movement header arguments. No caller of this endpoint was found in the browser scripts of the asset form, which call a different movement endpoint. After the submission the transaction is committed explicitly and a message with a link to the new movement is shown.

**Edge cases**

- The serial list is split on line breaks, so a trailing line break counts as one more serial.

**Open questions**

- Whether any external client still calls this endpoint cannot be established; the last sentence rests on a search of the application, not on these lines.

**Evidence** [asset.py L1426–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1426-L1444) `transfer_asset`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-assets-416"></a>

### E-ASSETS-416 · Manual depreciation draft ignores asset state

`validation` · trigger `api:erpnext.assets.doctype.asset.asset.make_journal_entry` · applies to Asset, Journal Entry · confidence high

The manual depreciation draft of rule [E-ASSETS-067](/kb/rules/e-assets-1/#e-assets-067) is refused only when the caller cannot read the asset or when the depreciation accounts cannot be resolved. It does not check the asset's status, document status or whether depreciation is calculated, and it always puts the expense account on the first line without looking at the account's root type.

**Refused when**

- A caller without read permission on the asset is refused.
- A missing fixed asset account on the category, or missing depreciation accounts for a depreciable category, refuses the draft (rule [E-ASSETS-105](/kb/rules/e-assets-1/#e-assets-105)).

**Evidence** [asset.py L1513–1550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1513-L1550) `make_journal_entry`

**Tests cited** `TestAsset.test_asset_mappers_need_asset_read_permission`

---

<a id="e-assets-417"></a>

### E-ASSETS-417 · Authorisation of manual booking from a schedule

`permission` · trigger `api:erpnext.assets.doctype.asset.depreciation.make_depreciation_entry` · applies to Asset Depreciation Schedule, Asset, Journal Entry · confidence high

Manual booking of depreciation from a schedule requires three permissions before anything is posted: write on the named Asset Depreciation Schedule, write on its asset, and submit permission on Journal Entry. The automatic batch and disposal booking call the internal function and skip these checks.

**Refused when**

- Missing write permission on the schedule refuses the booking.
- Missing write permission on the asset refuses the booking.
- Missing submit permission on Journal Entry refuses the booking.

**Evidence** [depreciation.py L185–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L185-L192) `make_depreciation_entry`; [depreciation.py L57–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L57-L63) `book_depreciation_entries`; [depreciation.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L138-L141) `make_depreciation_entry_on_disposal`

---

<a id="e-assets-419"></a>

### E-ASSETS-419 · Consumed asset values are recomputed on every validation

`calculation` · trigger `validate` · applies to Asset Capitalization · confidence high

Validating a capitalization calls the asset value refresh of rule [E-ASSETS-125](/kb/rules/e-assets-2/#e-assets-125), so on every save and submission each consumed asset row has `current_asset_value` and `asset_value` replaced by freshly computed figures before the totals are calculated. The refresh requires write permission on the capitalization. The finance book is the row's own, else the document's.

**Refused when**

- A user without write permission on the capitalization is refused.

**Edge cases**

- A consumed value entered or edited by the user does not survive validation.
- Rows without an asset are left unchanged.

**Evidence** [asset_capitalization.py L102–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L102-L104) `AssetCapitalization.validate`; [asset_capitalization.py L391–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L391-L402) `AssetCapitalization.set_asset_values`

---

<a id="e-assets-420"></a>

### E-ASSETS-420 · Permission checks reached while filling a capitalization

`permission` · trigger `validate and the form lookups` · applies to Asset Capitalization · confidence high

Validation fills the document through the same functions the form calls for the target item, target asset, consumed assets and service rows, so their access checks also apply to the user who saves: permission on Asset Capitalization, and select or read permission on each named asset (rules [E-ASSETS-139](/kb/rules/e-assets-2/#e-assets-139), [E-ASSETS-140](/kb/rules/e-assets-2/#e-assets-140), [E-ASSETS-144](/kb/rules/e-assets-2/#e-assets-144) and [E-ASSETS-145](/kb/rules/e-assets-2/#e-assets-145)). Consumed stock rows are instead filled by the internal builder, which skips the stock ledger, item and warehouse checks that the public stock lookup of rule [E-ASSETS-141](/kb/rules/e-assets-2/#e-assets-141) makes.

**Refused when**

- Missing Asset Capitalization permission refuses the lookup.
- Missing permission on a named asset refuses the lookup.
- The public stock row lookup is refused without stock ledger, item or returned warehouse permission.

**Evidence** [asset_capitalization.py L157–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L157-L162) `AssetCapitalization.set_missing_values`; [asset_capitalization.py L172–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L172-L198) `AssetCapitalization.set_missing_values`; [asset_capitalization.py L716–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L716-L717) `get_target_item_details`; [asset_capitalization.py L743–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L743-L752) `get_target_asset_details`; [asset_capitalization.py L771–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L771-L781) `get_consumed_stock_item_details`; [asset_capitalization.py L861–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L861-L878) `get_consumed_asset_details`; [asset_capitalization.py L915–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_capitalization/asset_capitalization.py#L915-L916) `get_service_item_details`

---

<a id="e-assets-422"></a>

### E-ASSETS-422 · Order in which generation inputs are derived

`calculation` · trigger `called-by:DepreciationScheduleController.create` · applies to Asset Depreciation Schedule · confidence high

Before any row is generated, the values that depend on each other are derived in a fixed order: months still pending, then the number of periods (which also fixes the final schedule date and the partial first period), then the proration recheck for non-annual declining methods, and only then the daily pro rata divisor. The pending amount and the yearly opening value both start from the finance book value after depreciation.

**Conditions**

- The daily divisor relies on the final schedule date set during counting and on the pending months computed first.
- See [E-ASSETS-170](/kb/rules/e-assets-2/#e-assets-170) for the generation loop itself.

**Evidence** [deppreciation_schedule_controller.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L126-L138) `DepreciationScheduleController.initialize_variables`

---

<a id="e-assets-423"></a>

### E-ASSETS-423 · How the salvage correction interacts with the other row rules

`calculation` · trigger `called-by:DepreciationScheduleController.create` · applies to Asset Depreciation Schedule · confidence high

The salvage value correction runs after the row charge has already been taken off the pending amount and after any first or last period proration, whatever the method. It applies to the last period when the pending amount differs from the expected value after useful life, and to any earlier period that takes the pending amount below that value, which ends generation. The pending amount is not restated after the correction.

**Conditions**

- The disposal row and reused booked rows never pass through this correction, because the loop breaks or continues before it.
- The corrected charge is rounded at the precision of the value after depreciation field of the schedule itself, while the surrounding arithmetic uses the asset net purchase amount precision.
- [E-ASSETS-171](/kb/rules/e-assets-2/#e-assets-171) gives the basic correction and rounding.

**Formula**

corrected = charge + (pending after the charge - expected_value_after_useful_life)

**Evidence** [deppreciation_schedule_controller.py L447–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L447-L461) `DepreciationScheduleController.adjust_depr_amount_for_salvage_value`; [deppreciation_schedule_controller.py L67–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L67-L95) `DepreciationScheduleController.create`

---

<a id="e-assets-424"></a>

### E-ASSETS-424 · Next due date is computed live on the plan form

`defaulting` · trigger `client:start_date/periodicity/last_completion_date/end_date change` · applies to Asset Maintenance · confidence high

On the plan form, changing the start date (`start_date`), `periodicity`, `last_completion_date` or `end_date` of a task row asks the server method `calculate_next_due_date` for the next due date, but only when both start date and periodicity are filled. The form passes the current start date, periodicity, end date, last completion date and next due date of the row. The returned date is written to `next_due_date`, and an empty result clears that field. The server method is exposed to clients without any permission check of its own and only computes dates.

**Conditions**

- The calculation itself is [E-ASSETS-200](/kb/rules/e-assets-2/#e-assets-200).
- The same method is used by plan validation and by log completion.

**Evidence** [asset_maintenance.js L78–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.js#L78-L115) `<module>`; [asset_maintenance.py L171–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L171-L204) `calculate_next_due_date`

---

<a id="e-assets-425"></a>

### E-ASSETS-425 · Maintenance logs follow the company of their plan

`permission` · trigger `permission-check` · applies to Asset Maintenance Log, Asset Maintenance · confidence high

A maintenance log has no company of its own for user restrictions, so both list filtering and document access use the company of its Asset Maintenance plan: a user restricted to certain companies cannot reach logs whose plan belongs to another one. The maintenance counts shown on the plan form are read through this permission-filtered list, grouped by status and asset, and each count opens the matching log list.

**Conditions**

- Without a company restriction nothing is filtered.
- A plan with no company, or an empty link, stays visible.
- For write, submit and cancel the stored plan link is checked as well as the new one, so a log cannot be repointed to take it over.

**Evidence** [hooks.py L356–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L356-L361) `<module>`; [hooks.py L378–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L378-L383) `<module>`; [linked_company_permission.py L27–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L27-L29) `<module>`; [linked_company_permission.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L60) `get_permission_query_conditions`; [linked_company_permission.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L75) `has_permission`; [linked_company_permission.py L78–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L78-L92) `get_linked_documents`; [linked_company_permission.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L47-L47) `<module>`; [linked_company_permission.py L100–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L100-L111) `get_link_criterion`; [asset_maintenance.py L263–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.py#L263-L269) `get_maintenance_log`; [asset_maintenance.js L36–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_maintenance/asset_maintenance.js#L36-L76) `<module>`

---

<a id="e-assets-426"></a>

### E-ASSETS-426 · Movement form pickers, field rules and prefill

`defaulting` · trigger `client:form` · applies to Asset Movement · confidence high

The Asset Movement form offers only employees of the movement company in both row employee pickers (`from_employee`, `to_employee`), only submitted documents of that company as the reference document (`reference_name`), only Purchase Receipt or Purchase Invoice as the reference type, and hides assets whose status is Draft from the row asset picker. When a row asset is entered, the form reads the asset and copies its `location` into `source_location` and its `custodian` into `from_employee`, each only when the asset has a value. On refresh and on every change of `purpose` the form sets which row columns are required or read only.

**Conditions**

- Transfer: `target_location` is editable and required; `source_location` is read only and required; `from_employee` and `to_employee` are read only and not required.
- Receipt: `target_location` is editable and required; `source_location` and `from_employee` are read only and not required; `to_employee` is editable and not required.
- Issue: `target_location`, `source_location` and `from_employee` are read only and not required; `to_employee` is editable and required.
- Transfer and Issue: `target_location`, `source_location`, `from_employee` and `to_employee` are all editable and required.
- With any other or empty purpose the column properties are left as they were.
- These are form rules; the server checks in [E-ASSETS-213](/kb/rules/e-assets-2/#e-assets-213) and [E-ASSETS-214](/kb/rules/e-assets-2/#e-assets-214) are what enforce.

**Edge cases**

- An asset without a location or custodian leaves whatever the row already holds in the matching field.
- A failure to read the asset is only written to the browser console.

**Evidence** [asset_movement.js L4–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.js#L4-L44) `<module>`; [asset_movement.js L52–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.js#L52-L94) `<module>`; [asset_movement.js L96–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.js#L96-L112) `<module>`; [asset_movement.py L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.py#L59-L65) `AssetMovement.validate_movement`; [asset_movement.js L6–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.js#L6-L41) `<module>`; [asset_movement.js L44–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.js#L44-L93) `<module>`

---

<a id="e-assets-427"></a>

### E-ASSETS-427 · Repair form defaults and consumed item pricing

`defaulting` · trigger `client:form` · applies to Asset Repair · confidence high

On the Asset Repair form, choosing status Completed fills an empty `completion_date` with the current system time and recomputes downtime. A change of completion date re-fetches the rate of every consumed item row that has an item and a warehouse, as the incoming rate for the negated consumed quantity at the completion date and time (the current time when there is none). On an invoice row, changing `purchase_invoice` clears `expense_account` and sets `repair_cost` to 0. Changing `expense_account` sets `repair_cost` to 0 when the row lacks an invoice or an account; otherwise the form asks `get_unallocated_repair_cost`, stores a positive answer as the row cost, and for an answer of zero or less stores 0 and warns, naming the row, the account and the invoice, that the whole expense is already allocated. The capitalise option (`capitalize_repair_cost`) is read only for a Fully Depreciated asset.

**Conditions**

- Cancel-all does not cancel the Stock Entry or serial and batch bundles; the repair cancels them itself.

**Evidence** [asset_repair.js L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L5-L6) `<module>`; [asset_repair.js L89–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L89-L99) `<module>`; [asset_repair.js L116–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L116-L145) `<module>`; [asset_repair.js L166–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L166-L206) `<module>`; [asset_repair.js L208–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L208-L253) `<module>`; [asset_repair.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L286-L291) `AssetRepair.set_downtime`; [asset_repair.js L207–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L207-L253) `<module>`

---

<a id="e-assets-428"></a>

### E-ASSETS-428 · How repair ledger rows are completed and merged

`posting` · trigger `on_submit` · applies to Asset Repair · confidence high

Each repair ledger row is built with the posting date `completion_date`, the fiscal year of that date, the repair's `project` and its accounting dimensions, and its account must be in the company currency because an Asset Repair has no `currency` field. On posting, rows that share account, cost center, party, against voucher, project and dimensions are added together, rows that are zero on both sides are dropped, and negative amounts are moved to the other side.

**Refused when**

- Posting is refused when the posting date falls in more than one fiscal year for the company.
- Posting is refused when an account's currency is not allowed for the document.

**Edge cases**

- Several invoice rows using the same expense account produce one credit row.

**Evidence** [accounts_controller.py L1691–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1691-L1700) `AccountsController.get_gl_dict`; [accounts_controller.py L1702–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1702-L1741) `AccountsController.get_gl_dict`; [accounts_controller.py L1863–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1863-L1872) `AccountsController.validate_account_currency`; [general_ledger.py L316–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L316-L364) `merge_similar_entries`; [general_ledger.py L368–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L368-L384) `get_merge_properties`; [general_ledger.py L418–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L418-L424) `toggle_debit_credit_if_negative`; [asset_repair.py L430–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L430-L443) `AssetRepair.get_gl_entries_for_repair_cost`

---

<a id="e-assets-429"></a>

### E-ASSETS-429 · Repair cancellation reverses rebuilt ledger rows

`posting` · trigger `on_cancel` · applies to Asset Repair · confidence high

Cancelling a capitalized repair does not reverse the stored GL Entry rows. It rebuilds the rows from the repair, its stock entry and the current account settings, marks all of the voucher's ledger rows cancelled, and writes each rebuilt row with debit and credit swapped. The links from GL Entry and Stock Ledger Entry are ignored so the cancellation is not blocked. Nothing is posted when `total_repair_cost` is not greater than zero.

**Settings**

- With the immutable ledger enabled, the original rows are not marked cancelled and the reversal is dated on the cancellation day.

**Edge cases**

- If the asset category account or company settings changed after submission, the reversal uses the new accounts.
- The rebuilt rows are not merged or split by cost center allocation again, so they can differ in shape from the original rows.

**Porting notes**

- A re-implementation should decide whether to reverse stored entries instead; the code reverses the freshly built list.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | expense accounts | fixed asset account | rebuilt repair amounts | is itself the reversal |

**Evidence** [asset_repair.py L405–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L405-L411) `AssetRepair.make_gl_entries`; [general_ledger.py L47–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L70) `make_gl_entries`; [general_ledger.py L742–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L758) `make_reverse_gl_entries`; [general_ledger.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L804-L846) `make_reverse_gl_entries`

---

<a id="e-assets-430"></a>

### E-ASSETS-430 · Activity wording for repair submission and cancellation

`automation` · trigger `on_submit, on_cancel, called-by:AssetRepair.add_repair_activity` · applies to Asset Repair, Asset Activity · confidence high

A repair records activity on its asset through one helper. When no subject is given, the subject says the asset was updated due to the repair and names it a submission when the document status is 1, otherwise a cancellation. The entry stores the asset, the subject, the session user and the current time.

**Edge cases**

- The activity is written whether or not the repair is capitalized when called from submission or cancellation.

**Evidence** [asset_repair.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L536-L543) `AssetRepair.add_asset_activity`; [asset_activity.py L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_activity/asset_activity.py#L27-L36) `add_asset_activity`; [asset_repair.py L229–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L229-L238) `AssetRepair.on_submit`

---

<a id="e-assets-431"></a>

### E-ASSETS-431 · Capitalized service cost appears in the register, spare parts do not

`report` · trigger `report:Fixed Asset Register` · applies to Asset Repair, Fixed Asset Register report · confidence high

The register's revaluation amount counts fixed asset account ledger rows whose against voucher is the asset. A capitalized repair's invoice cost debit carries the asset as against voucher and is therefore counted, while its spare part debits carry the Stock Entry as against voucher and are not. The register value of a repaired asset therefore omits the capitalized spare parts.

**Edge cases**

- This follows from the query join; it is not a stated design choice.

**Open questions**

- Whether omitting spare parts from the register value is intended.

**Evidence** [fixed_asset_register.py L381–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L381-L394) `get_asset_value_adjustment_map`; [asset_repair.py L447–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L447-L464) `AssetRepair.get_gl_entries_for_repair_cost`; [asset_repair.py L506–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L506-L516) `AssetRepair.get_gl_entries_for_consumed_items`

---

<a id="e-assets-432"></a>

### E-ASSETS-432 · Company source and asset picker of a value adjustment

`data-model` · trigger `client` · applies to Asset Value Adjustment · confidence high

The revaluation journal takes its company from the adjustment's own `company` field, while the accounts, cost center default and number series come from the asset's company; server validation does not compare the two. The form limits the asset picker to submitted assets with depreciation calculation, but the server checks only that the asset is submitted and not disposed of.

**Evidence** [asset_value_adjustment.py L225–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L225-L235) `AssetValueAdjustment.make_asset_revaluation_entry`; [asset_value_adjustment.py L49–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L49-L58) `AssetValueAdjustment.validate`; [asset_value_adjustment.js L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L16-L23) `<module>`

---

<a id="e-assets-433"></a>

### E-ASSETS-433 · When the stored downtime text is filled

`defaulting` · trigger `validate, client, api:erpnext.assets.doctype.asset_repair.asset_repair.get_downtime` · applies to Asset Repair · confidence high

The hour figure of [E-ASSETS-219](/kb/rules/e-assets-2/#e-assets-219) is stored as text in `downtime` with the suffix Hrs, on the server at validation and on the form when the status or either date changes. It is filled only when `repair_status` is Completed and both `failure_date` and `completion_date` are set; otherwise `downtime` is cleared.

**Edge cases**

- On the form a result of zero hours is ignored and leaves the shown value unchanged, while the server stores it on save.

**Evidence** [asset_repair.py L570–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L570-L572) `get_downtime`; [asset_repair.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.py#L286-L291) `AssetRepair.set_downtime`; [asset_repair.js L135–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_repair/asset_repair.js#L135-L153) `<module>`

---

<a id="e-assets-434"></a>

### E-ASSETS-434 · Accounting dimension lookup is requested when the adjustment asset changes

`integration` · trigger `client, api:erpnext.assets.doctype.asset_value_adjustment.asset_value_adjustment.get_value_of_accounting_dimensions` · applies to Asset Value Adjustment · confidence medium

When the asset is chosen or changed on the Asset Value Adjustment form, the form calls the dimension lookup of [E-ASSETS-256](/kb/rules/e-assets-3/#e-assets-256) with a GET request and the asset name. The form code supplies no handler that copies the returned dimension or `cost_center` values into the adjustment.

**Open questions**

- Whether the framework applies the returned mapping to the form by itself; the form script shows no such step.

**Evidence** [asset_value_adjustment.py L366–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.py#L366-L368) `get_value_of_accounting_dimensions`; [asset_value_adjustment.js L68–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_value_adjustment/asset_value_adjustment.js#L68-L78) `<module>`

---

<a id="e-assets-435"></a>

### E-ASSETS-435 · Location tree view loads and adds nodes through the server

`integration` · trigger `client, api:erpnext.assets.doctype.location.location.get_children, api:erpnext.assets.doctype.location.location.add_node` · applies to Location · confidence high

The Location tree view lists nodes through `get_children` and adds them through `add_node`, leaving the field `parent_location` out of its add form. The children call treats the root label All Locations as no parent. The add call creates the record with an ordinary insert, so the usual create permission and the Location save rules ([E-ASSETS-257](/kb/rules/e-assets-3/#e-assets-257) to [E-ASSETS-259](/kb/rules/e-assets-3/#e-assets-259)) apply; see also [E-ASSETS-262](/kb/rules/e-assets-3/#e-assets-262) and [E-ASSETS-263](/kb/rules/e-assets-3/#e-assets-263).

**Evidence** [location_tree.js L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location_tree.js#L1-L5) `<module>`; [location.py L209–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L209-L213) `get_children`; [location.py L226–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/location/location.py#L226-L232) `add_node`

---

<a id="e-assets-436"></a>

### E-ASSETS-436 · Grouped register keeps only four summed amounts

`calculation` · trigger `report:Fixed Asset Register` · applies to Fixed Asset Register report · confidence high

In the grouped register the asset name, calculation flag, status and disposal date are removed from each row after its value is computed. When rows are merged, only net purchase amount, opening accumulated depreciation, depreciated amount and asset value are added; the hidden `revaluation_amount` keeps the first asset's figure and must not be read as a group total. Groups appear in the order in which the asset query first returns them. This adds to [E-ASSETS-273](/kb/rules/e-assets-3/#e-assets-273).

**Conditions**

- `group_by` is Asset Category or Location.

**Evidence** [fixed_asset_register.py L443–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L443-L464) `get_group_by_data`; [fixed_asset_register.py L65–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L65-L74) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-assets-437"></a>

### E-ASSETS-437 · Register roles and the dashboard charts that call it

`permission` · trigger `report:Fixed Asset Register, client` · applies to Fixed Asset Register report · confidence medium

The Fixed Asset Register is defined on Asset for the roles Accounts User and Quality Manager. The category-wise and location-wise dashboard charts run it grouped, with status In Location, and also pass an `asset_type` filter meant to exclude Existing Asset. The report builds its asset conditions only from `only_existing_assets` for asset type, so that filter has no effect and existing assets are included.

**Conditions**

- The charts pass no period mode, so no date limit applies to them.

**Open questions**

- Whether the dashboard filter on asset type is meant to work.

**Evidence** [fixed_asset_register.json L22–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.json#L22-L29) `<module>`; [category_wise_asset_value.json L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/dashboard_chart/category_wise_asset_value/category_wise_asset_value.json#L10-L10) `<module>`; [location_wise_asset_value.json L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/dashboard_chart/location_wise_asset_value/location_wise_asset_value.json#L10-L10) `<module>`; [fixed_asset_register.py L163–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L163-L187) `get_conditions`

---
