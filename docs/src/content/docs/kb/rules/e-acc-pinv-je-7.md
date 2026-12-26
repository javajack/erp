---
title: "E-ACC-PINV-JE: rules 748 to 809"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 7 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 7 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-748"></a>

### E-ACC-PINV-JE-748 · Previous-row charge basis

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Set the item-wise allocation flag to zero for charges other than previous row amount or total. For those two default to one. Only for linked returns read the original purchase taxes by parent type, name and these charge types without status filter or explicit ordering. Use the integer value from the last match by charge type and account, preserving an original zero.

**Conditions**

- All invoice taxes are processed.
- Original overrides require a linked return and matching charge.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L991–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L991-L1015) `BuyingController.set_allocate_by_item_wise_tax`

---

<a id="e-acc-pinv-je-749"></a>

### E-ACC-PINV-JE-749 · Valuation charge allocation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use only valuation and combined categories. Negate discounted base for deductions. Pool On Net Total amounts, keeping each head and sign. Spread each full-stock Actual charge across coded stock and fixed asset items only and other non-item-wise charges individually over all coded items under [E-ACC-PINV-JE-262](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-262). Instead for quantity charges and flagged previous-row charges with nonzero numeric discounted base use signed item amounts. Match by tax index on an available calculation breakdown or by saved tax name and child link otherwise, taking the last amount per item index for each tax.

**Conditions**

- Only valuation and combined tax rows contribute.
- Full-stock restriction requires an Actual charge with the flag.
- Previous-row breakdown requires the allocation flag and nonzero base.

**Formula**

Item charge = sum of individually allocated shares and signed item-wise amounts.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L902–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L924) `BuyingController.update_valuation_rate`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1155) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L2244–2255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2255) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`

---

<a id="e-acc-pinv-je-750"></a>

### E-ACC-PINV-JE-750 · Net total valuation tax residual

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For coded rows with accepted or rejected quantity, compute each On Net Total contribution from the parsed item tax map, skipping inapplicable rates and treating absent rates as zero. Use base net amount unless sales incoming rate is populated, then use accepted quantity times that rate. Subtract each signed result from the pool before testing stock or asset eligibility. The iteration position matching maximum row index takes the remaining pool. Only stock and asset items receive item tax rounded at their field precision including [E-ACC-PINV-JE-749](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-749) shares. Other rows get zero valuation rate.

**Conditions**

- A code and either quantity are needed to consume the pool.
- Only stock or fixed asset items receive the tax write.

**Formula**

Head contribution = signed basis × numeric head rate / 100.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L902–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L945) `BuyingController.update_valuation_rate`; [buying_controller.py L987–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L987-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-acc-pinv-je-751"></a>

### E-ACC-PINV-JE-751 · Stock valuation rate

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

After item tax assignment round row floats except the factor and replace a numeric zero factor by unit lookup or one. Start with base net amount. For sales incoming rate substitute rounded accepted stock quantity times incoming rate divided by factor, using rejected quantity when accepted is zero on internal receipts. For zero basis with rejects and rejected valuation enabled use rejected quantity times base net rate. Divide by rounded accepted stock units plus separately rounded rejects only when billed. A zero divisor falls back first to rounded rejected units, then unrounded accepted units times factor. Apply the regional extension after all rows.

**Conditions**

- [E-ACC-PINV-JE-750](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-750) selects a coded stock or asset row with quantity.
- Billing rejects requires stock update, no internal transfer and both buying switches.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` defaults off and `bill_for_rejected_quantity_in_purchase_invoice` defaults on.

**Edge cases**

- There is no final explicit rate rounding or additional zero divisor guard.

**Formula**

Valuation rate = (basis + item tax + landed cost + legacy supplied cost or, in place of supplied cost, purchase invoice amount difference) / chosen stock quantity.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L940–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L940-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1408–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1415) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L2198–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2198-L2200) `<module>`; [buying_settings.py L77–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L116) `is_rejected_material_valued`; [buying_settings.json L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L141-L145) `<module>`; [buying_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L248-L254) `<module>`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`

---

<a id="e-acc-pinv-je-752"></a>

### E-ACC-PINV-JE-752 · Legacy supplied cost

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

In old-flow valuation sum only supplies referencing the current invoice item name. With rate refresh enabled and a stock raw material, request valuation at the supplier warehouse and invoice date and time with negative consumption, child identity and bundle, serial and batch data. Replace the rate only when positive. For every matching supply write consumed quantity times rate rounded at its amount precision. Store their sum on the invoice item before computing its rate.

**Conditions**

- Legacy flow is active and the item is being valued.
- Rate reset defaults on and requires a stock raw material.

**Formula**

Supplied cost = sum(round(consumption × rate, supplied amount precision)).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L970–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L970-L985) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1850) `SubcontractingController.get_supplied_items_cost`

---

<a id="e-acc-pinv-je-753"></a>

### E-ACC-PINV-JE-753 · Optional stock expense pair

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

After stamping transaction currency on earlier rows, only for stock-updating invoices with expense booking enabled process stock codes. Resolve the purchase expense and contra pair from item, replacing the pair with group then brand defaults while expense is missing. Fill each remaining blank independently from company and validate both before testing amount. Debit purchase expense and credit its contra with item center and row context, omitting a zero net.

**Conditions**

- Stock update and expense booking are enabled.
- Only stock items require accounts.
- Skip zero after separately rounded subtraction.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` defaults off.

**Refused when**

- Missing purchase expense requires company or item configuration.
- Missing contra requires company or item configuration.

**Formula**

Signed base amount = round(valuation rate × stock quantity, base amount precision) − round(landed cost, same precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase expense | Purchase expense contra | Signed stock valuation less landed cost in company currency. | Reverse with the invoice under E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1128–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1128-L1131) `PurchaseInvoice.get_gl_entries`; [buying_controller.py L810–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L881) `BuyingController.get_validated_purchase_expense_details`; [buying_controller.py L2217–2241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2217-L2241) `get_purchase_expense_account`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_settings.json L783–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L783-L787) `<module>`

---

<a id="e-acc-pinv-je-754"></a>

### E-ACC-PINV-JE-754 · Asset retention on debit notes

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For a linked return seek submitted assets by original purchase invoice. If updating stock and all fixed asset rows identify original details, restrict this first test to assets without invoice detail. Only for stock updates then group current absolute fixed asset quantities by populated original detail. Read original quantities by name, deduct summed absolute quantities of other submitted returns by detail and current return quantities. Compare remaining quantity with summed asset quantity of all draft and submitted assets for each detail, reporting the first current row for the detail.

**Conditions**

- The invoice is a return.
- The first test requires a return reference.
- The second requires stock update and referenced fixed assets.

**Refused when**

- A submitted asset matching the first test must be cancelled.
- Excess linked quantity requires deleting draft assets or cancelling submitted assets.

**Formula**

Retained quantity = original quantity − prior absolute returns − current absolute returns.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L74-L74) `BuyingController.validate`; [buying_controller.py L685–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L685-L770) `BuyingController.validate_asset_return`; [buying_controller.py L2203–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2214) `get_linked_asset_qty`

---

<a id="e-acc-pinv-je-755"></a>

### E-ACC-PINV-JE-755 · Create draft assets before submission checks

`state` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Before withholding submission on nonreturn stock updates fetch asset creation flags, series and grouping by fixed item names. Report manual creation for items without automatic creation. With automatic creation require a series and create one asset for a grouped row or one per integer unit otherwise. Show links through five created assets per row and a count above five. If any manual creation is needed display all messages as alerts.

**Conditions**

- The invoice is a nonreturn stock update with fixed assets.
- Only automatic item settings create records.

**Refused when**

- An automatically created asset needs an item naming series.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`; [buying_controller.py L1931–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1931-L2001) `BuyingController.process_fixed_asset`; [buying_controller.py L2145–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2145-L2154) `get_asset_item_details`

---

<a id="e-acc-pinv-je-756"></a>

### E-ACC-PINV-JE-756 · Initialize a purchased asset

`state` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Require location. Set the draft asset’s item, name, series, category, location, supplier, company, posting date as purchase date, invoice and detail links and disable depreciation. Use row quantity for grouped assets or one otherwise. Fill missing dimensions including cost center and project from item row, header then company default. Populate missing category and finance books from the category configuration, using its depreciation parameters, salvage percentage and start date or month end of availability or today. Default a missing company owner to invoice company for company-owned assets. Bypass validation and mandatory checks and insert directly.

**Conditions**

- Automatic creation under [E-ACC-PINV-JE-755](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-755) requires an asset instance.

**Refused when**

- Missing asset location blocks creation.

**Formula**

Purchase and net amounts = valuation rate × (conversion factor or unity) × asset quantity. Expected end value = net amount × salvage percentage / 100.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [buying_controller.py L1942–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1942-L1961) `BuyingController.auto_make_assets`; [buying_controller.py L2003–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2003-L2051) `BuyingController.make_asset`; [asset.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L430-L445) `Asset.set_missing_values`; [asset.py L1462–1482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1462-L1482) `get_finance_books_from_category`

---

<a id="e-acc-pinv-je-757"></a>

### E-ACC-PINV-JE-757 · Cancel fixed asset links

`state` · trigger `on_cancel` · applies to Purchase Invoice · confidence high

For nonreturns after parent cancellation and last rate update, a stock-updating invoice force deletes the movement selected by reference name alone without explicit order. Regardless of stock update read assets by invoice and fixed item code without status restriction. With current automatic creation enabled force delete every movement referencing each asset through a movement item and the asset itself. Otherwise skip cancelled assets, block submitted ones and clear invoice and supplier on drafts. Save drafts bypassing validation, submitted-edit checks and mandatory checks.

**Conditions**

- Only nonreturns reach buying asset cleanup.
- Automatic creation is read at cancellation.

**Refused when**

- A manually managed submitted asset requires cancellation before invoice cancellation.

**Evidence** [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [buying_controller.py L2053–2100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2053-L2100) `BuyingController.update_fixed_asset`

---

<a id="e-acc-pinv-je-758"></a>

### E-ACC-PINV-JE-758 · Maintain the item last purchase rate

`state` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Invoice · confidence high

On nonreturn submission after asset processing and on nonreturn cancellation before asset cleanup skip internal suppliers, disabled rate maintenance and free rows. Use the most recent qualifying other purchase under [E-ACC-PINV-JE-759](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-759) if cancelling or its date is strictly later than the invoice date. Otherwise on submission use current base net rate per stock unit. Cancellation without history writes zero. Update the Item without changing its modification timestamp.

**Conditions**

- The invoice is not a return or internal purchase.
- Last purchase updates are enabled and the item is not free.

**Settings**

- Buying Settings `disable_last_purchase_rate` defaults off.

**Refused when**

- A coded row needing current rate requires a nonzero conversion factor.

**Formula**

Current rate = numeric base net rate / numeric conversion factor without explicit rounding.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1882–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1905) `BuyingController.on_submit`; [utils.py L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L51) `update_last_purchase_rate`; [buying_settings.json L162–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L162-L166) `<module>`

**Tests cited** `TestPurchaseInvoice.test_last_purchase_rate`

---

<a id="e-acc-pinv-je-759"></a>

### E-ACC-PINV-JE-759 · Previous purchase rate candidates

`calculation` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Invoice · confidence high

For each of Purchase Order, Purchase Receipt and Purchase Invoice join submitted external parents to nonfree matching item rows excluding this document name and excluding receipt and invoice returns. No company filter applies. Take one order by descending transaction date then name, one receipt and one invoice each by descending posting date, time and name. Compare winners by date alone, preferring order then receipt then invoice on ties. A missing history yields no candidate.

**Conditions**

- Last rate maintenance applies under [E-ACC-PINV-JE-758](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-758).

**Formula**

Historical rate = selected base net rate × (one / selected conversion factor).

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1882–1900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1900) `BuyingController.on_submit`; [utils.py L25–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L25-L42) `update_last_purchase_rate`; [item.py L1589–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1666) `get_last_purchase_details`

**Tests cited** `TestPurchaseInvoice.test_last_purchase_rate`

---

<a id="e-acc-pinv-je-760"></a>

### E-ACC-PINV-JE-760 · Purchase Invoice inbound email and upload-first entry

`integration` · trigger `document definition` · applies to Purchase Invoice · confidence high

The Purchase Invoice definition lets incoming email be appended to this document type (`email_append_to`), with `sender` as the field that holds the sender address. The timeline of an invoice is grouped under its `supplier`. The definition also switches on the upload-first workflow (`enable_upload_first_workflow`). The behaviour of email intake and of upload-first entry is implemented by the framework, not by these lines.

**Open questions**

- What the framework does for upload-first entry and inbound email is outside this package.

**Evidence** [purchase_invoice.json L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L10-L11) `<module>`; [purchase_invoice.json L1785–1793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1785-L1793) `<module>`; [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`

---

<a id="e-acc-pinv-je-761"></a>

### E-ACC-PINV-JE-761 · Journal Entry upload-first entry and bank transaction connection

`integration` · trigger `document definition` · applies to Journal Entry · confidence high

The Journal Entry definition switches on the upload-first workflow (`enable_upload_first_workflow`). It also declares a connection to Bank Transaction: rows of Bank Transaction Payments in the `payment_entries` table whose `payment_entry` field names the journal are shown as related Bank Transaction records.

**Open questions**

- How the framework renders upload-first entry is outside this package.

**Evidence** [journal_entry.json L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L11-L11) `<module>`; [journal_entry.json L675–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L675-L683) `<module>`; [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`

---

<a id="e-acc-pinv-je-762"></a>

### E-ACC-PINV-JE-762 · Journal Entry series shown only while unsaved

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

On form refresh the Journal Entry form calls the shared series toggle. Because the document type is named by its naming series field, `naming_series` is displayed while the document is new (`__islocal`) and hidden once it has been saved.

**Evidence** [journal_entry.js L77–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L77-L77) `<module>`; [utils.js L113–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L122) `<module>`

---

<a id="e-acc-pinv-je-763"></a>

### E-ACC-PINV-JE-763 · Exchange Rate Revaluation · rounding loss allowance field

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation · confidence high

The revaluation defines `rounding_loss_allowance` as an optional Float with default 0.05 and precision 9. Its accepted range is enforced by code rather than by the field definition.

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L103-L110) `<module>`

---

<a id="e-acc-pinv-je-764"></a>

### E-ACC-PINV-JE-764 · Journal Entry list search and title

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

Journal Entry lists search by `voucher_type`, `posting_date`, `due_date` and `cheque_no`, show the record in global search, take the displayed title from `title` and sort by `creation` descending.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L730–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L730-L735) `<module>`

---

<a id="e-acc-pinv-je-765"></a>

### E-ACC-PINV-JE-765 · Purchase Invoice list search and timeline

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

Purchase Invoice lists search by `posting_date`, `supplier`, `bill_no`, `base_grand_total` and `outstanding_amount`, show the record in global search, take the displayed title from `supplier_name` and sort by `creation` descending.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1786–1793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1786-L1793) `<module>`

---

<a id="e-acc-pinv-je-766"></a>

### E-ACC-PINV-JE-766 · Journal Entry Template list search

`data-model` · trigger `metadata` · applies to Journal Entry Template · confidence high

Journal Entry Template records are searched by `voucher_type` and `company` and titled by `template_title`.

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L132-L136) `<module>`

---

<a id="e-acc-pinv-je-767"></a>

### E-ACC-PINV-JE-767 · Shareholder search by folio

`data-model` · trigger `metadata` · applies to Shareholder · confidence high

Shareholder records are searchable by `folio_no` and titled by `title`.

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L163-L167) `<module>`

---

<a id="e-acc-pinv-je-768"></a>

### E-ACC-PINV-JE-768 · Purchase Invoice item row display

`integration` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice module registers a row template for the `items` table through `form_grid_templates`. A row shows the item code, the item name when it differs and its column is visible, the warehouse, the quantity with its unit, the rate with any discount percentage negated, and the amount. Rate and amount are replaced by a hidden marker for a user who may not see those fields.

**Evidence** [purchase_invoice.py L83–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L83-L83) `<module>`; [item_grid.html L1–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/form_grid/item_grid.html#L1-L94) `<module>`

---

<a id="e-acc-pinv-je-769"></a>

### E-ACC-PINV-JE-769 · Shared cancellation work of a journal

`state` · trigger `on_cancel` · applies to Journal Entry · confidence high

Before its own unwinding, a cancelled journal runs the shared parent cancellation. It first removes the journal from Bank Transaction payment rows: every non-cancelled Bank Transaction reconciled with it loses those rows and is saved. It then cancels submitted, system-generated Exchange Gain Or Loss journals that have rows referencing this journal. When `unlink_payment_on_cancellation_of_invoice` is enabled in Accounts Settings, it also detaches this journal from other vouchers: journal rows that reference it lose their reference and advance voucher fields, Payment Entry references to it are set to zero allocation, General Ledger rows lose their against-voucher link, Payment Ledger rows point back to their own voucher, and Advance Payment Ledger rows for it are delinked. While detaching Payment Entry references, an allocation that had been moved from an order advance to this journal through a payment request is put back on the order reference (a new reference row is inserted when none exists). The payment request balances of the other removed allocations are restored, the Payment Entry totals are recomputed, and its advance ledger entries for the removed references are reversed.

**Conditions**

- The journal is being cancelled.
- Unlinking of references happens only with the Accounts Settings switch on.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice`: when on, references to the cancelled journal are removed.

**Refused when**

- If recomputing or reversing a Payment Entry fails during unlinking, the whole cancellation is refused and the user is told to cancel that Payment Entry first.

**Evidence** [accounts_controller.py L2420–2431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2420-L2431) `AccountsController.on_cancel`; [bank_transaction.py L577–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L577-L592) `remove_from_bank_transaction`; [utils.py L878–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L878-L894) `cancel_exchange_gain_loss_journal`; [utils.py L927–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L927-L945) `get_linked_exchange_gain_loss_journal`; [utils.py L1061–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1061-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1082–1097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1082-L1097) `remove_ref_doc_link_from_jv`; [utils.py L1227–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1227-L1235) `remove_ref_doc_link_from_pe`; [utils.py L994–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L994-L1040) `update_accounting_ledgers_after_reference_removal`; [journal_entry.py L313–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L313-L313) `JournalEntry.on_cancel`; [utils.py L1137–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1170) `remove_ref_doc_link_from_pe`; [utils.py L1186–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1186-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1221–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1221-L1269) `remove_ref_doc_link_from_pe`

---

<a id="e-acc-pinv-je-770"></a>

### E-ACC-PINV-JE-770 · Create both journals from a revaluation

`posting` · trigger `api:make_jv_entries` · applies to Exchange Rate Revaluation · confidence high

The caller must have write permission on Journal Entry. The method first builds the journal for the zero-balance rows and then the journal for the ordinary rows. Each builder may return nothing, in which case that journal is skipped. For every journal that was created a message links to it. The method returns the two names as `revaluation_jv` and `zero_balance_jv`, with an empty value for a skipped journal. The builders save drafts and do not submit them. The method itself checks neither that the revaluation is submitted nor that journals were already created for it, so repeated calls create further drafts. Only the form restricts the action: it offers it on a submitted revaluation whose journals are not yet posted.

**Conditions**

- The caller has write permission on Journal Entry.

**Refused when**

- A caller without write permission on Journal Entry is refused.

**Edge cases**

- A second call before the drafts are submitted creates duplicate drafts.

**Evidence** [exchange_rate_revaluation.py L368–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L368-L384) `ExchangeRateRevaluation.make_jv_entries`; [exchange_rate_revaluation.py L496–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L496-L497) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L594–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L594-L595) `ExchangeRateRevaluation.make_jv_for_revaluation`; [exchange_rate_revaluation.js L24–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L24-L36) `<module>`

---

<a id="e-acc-pinv-je-771"></a>

### E-ACC-PINV-JE-771 · Draft reversals of revaluation journals

`posting` · trigger `api:make_reverse_journal` · applies to Exchange Rate Revaluation, Journal Entry · confidence high

The caller must have write permission on Journal Entry. The method collects the distinct journals that have submitted rows referencing this revaluation and whose `reversal_of` is empty. When there are none it does nothing. When any draft journal (`docstatus` 0) already names one of them in `reversal_of`, nothing is created and the existing drafts are listed. Otherwise each journal is reversed through the shared reversal mapper, given today as `posting_date`, saved as a draft and announced with a link. An original journal that already has a submitted reversal is still selected, because only the draft reversals are looked for here; the reversal mapper then refuses it and the request fails. The method does not check the document status of the revaluation.

**Conditions**

- The caller has write permission on Journal Entry.

**Refused when**

- A caller without write permission on Journal Entry is refused.
- When a draft reversal of any of the journals already exists, the request is refused and the drafts are linked.
- When one of the selected journals already has a submitted reversal, the reversal mapper refuses with a message naming the existing reverse journal.

**Evidence** [exchange_rate_revaluation.py L599–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L599-L639) `ExchangeRateRevaluation.make_reverse_journal`; [journal_entry.py L1852–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1852-L1867) `map_reverse_journal_entry`

---

<a id="e-acc-pinv-je-772"></a>

### E-ACC-PINV-JE-772 · Invoices offered for discounting

`integration` · trigger `api:get_invoices` · applies to Invoice Discounting, Sales Invoice · confidence high

The search takes filters as a mapping or as text to be parsed. A `company` filter is required, the caller must have permission on that company and on Invoice Discounting, and the query applies record permissions. It returns submitted sales invoices of the company with `outstanding_amount` above zero that are not in any submitted Discounted Invoice row. Each result gives `sales_invoice`, `customer`, `posting_date`, `outstanding_amount` and `debit_to`. The optional filters `customer`, `from_date` and `to_date` (inclusive, on posting date), and `min_amount` and `max_amount` (inclusive, on `base_grand_total`) apply only when they have a non-empty, non-zero value. No ordering or row limit is stated.

**Conditions**

- Optional filters are applied only when truthy.

**Refused when**

- A request without a company is refused.
- A caller without permission on the company is refused.
- A caller without permission on Invoice Discounting is refused.

**Evidence** [invoice_discounting.py L317–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L317-L354) `get_invoices`

---

<a id="e-acc-pinv-je-773"></a>

### E-ACC-PINV-JE-773 · Currency limits of the discounting ledger entries

`validation` · trigger `on_submit, on_cancel` · applies to Invoice Discounting, Sales Invoice · confidence medium

Each discounting ledger row is built through the shared ledger-row builder, which for an Invoice Discounting accepts only an account in the company currency, because the document has no transaction currency of its own. A row whose invoice receivable or receivable credit account is in another currency is therefore refused. The receivable credit account currency is first read from a field named `currency`, which the Account record does not have, so the debit row always receives the unconverted row outstanding as its account-currency amount, while its base amount is outstanding times `conversion_rate`. An invoice raised in a foreign currency against a company-currency receivable has an outstanding already in company currency, yet it is still multiplied by the invoice `conversion_rate`.

**Conditions**

- The discounting is submitted or cancelled and a row has a nonzero outstanding amount.

**Refused when**

- An invoice receivable or receivable credit account whose currency is not the company currency is refused with a message that the account currency must be the company currency.

**Edge cases**

- With a conversion rate of 1 both amounts coincide and the defects have no visible effect.
- For a foreign-currency invoice on a company-currency receivable, the posted base amounts are the outstanding multiplied by the rate a second time.

**Porting notes**

- A re-implementation should decide explicitly which currency the discounted amount is held in rather than reproduce these two effects by accident.

**Open questions**

- That the outstanding of such an invoice is held in company currency is established by the schedule synchronisation routine; no test discounts a foreign-currency invoice.
- Whether a site adds a custom field named currency to Account cannot be established from the code.

**Evidence** [invoice_discounting.py L140–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L140-L186) `InvoiceDiscounting.make_gl_entries`; [accounts_controller.py L1743–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1754) `AccountsController.get_gl_dict`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [utils.py L2389–2391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2389-L2391) `sync_payment_schedule_outstanding`

---

<a id="e-acc-pinv-je-774"></a>

### E-ACC-PINV-JE-774 · Manual withholding entries and entry status on journals

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

When the journal is eligible for withholding, the entry rows are generated anew from the category only if `override_tax_withholding_entries` is off; with the option on, the rows already in the entry table are kept and used as they are. In both cases the journal account rows are then updated from those entries, and afterwards each entry has its status set and its adjustments and withheld amount validated. The entry rules themselves belong to the withholding entry engine.

**Conditions**

- The journal passes the gate of [E-ACC-PINV-JE-319](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-319).

**Steps**

1. Load the category details and set the taxable amount.
2. Regenerate the entries unless the override option is on.
3. Update the journal account rows.
4. Set the status of each entry and validate it.

**Settings**

- Journal Entry `override_tax_withholding_entries`: keeps the manually maintained entry rows.

**Open questions**

- A journal that passes the gate but has no customer or supplier row has no party direction fields. Whether the calculation then fails or yields nothing was not established by running it.

**Evidence** [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`; [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`

---

<a id="e-acc-pinv-je-775"></a>

### E-ACC-PINV-JE-775 · Direction of a journal referenced on a journal row

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Unless a depreciation entry is being reversed, a row whose reference type is Journal Entry is tested by the root type of its account. On an Asset account a positive debit is refused, and on a Liability account a positive credit is refused. A system-generated multicurrency Exchange Gain Or Loss journal is exempt from both refusals. Other root types are not tested.

**Refused when**

- A debit on an Asset account with a journal reference is refused, asking for the account to be credited.
- A credit on a Liability account with a journal reference is refused, asking for the account to be debited.

**Evidence** [journal_entry.py L150–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L150-L151) `JournalEntry.validate`; [journal_entry.py L720–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L720-L748) `JournalEntry.validate_against_jv`

---

<a id="e-acc-pinv-je-776"></a>

### E-ACC-PINV-JE-776 · Matching against an earlier journal

`validation` · trigger `validate` · applies to Journal Entry · confidence high

A row referencing a journal may not name the current journal. The referenced journal must have a submitted row on the same account whose reference type is empty, Sales Order or Purchase Order. When no such row exists the save is refused, except for any Exchange Gain Or Loss voucher. When rows exist, at least one must have a positive amount on the side opposite to the current row: debit if the current row has a positive credit, otherwise credit. System-generated multicurrency Exchange Gain Or Loss journals are exempt from that last test. The query does not filter by party.

**Refused when**

- A row that references the current journal is refused.
- A referenced journal without an unmatched row on the account is refused.
- A referenced journal without an unmatched amount on the opposite side is refused.

**Evidence** [journal_entry.py L150–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L150-L151) `JournalEntry.validate`; [journal_entry.py L750–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L750-L780) `JournalEntry.validate_against_jv`

---

<a id="e-acc-pinv-je-777"></a>

### E-ACC-PINV-JE-777 · Block cancellation while an asset value adjustment exists

`validation` · trigger `before_cancel` · applies to Journal Entry · confidence high

Before cancellation, the journal looks for a submitted Asset Value Adjustment that names it in `journal_entry`. When one exists the cancellation is refused with a link to the adjustment, which has to be cancelled first. The check is skipped when the flag `via_asset_value_adjustment` is set.

**Refused when**

- Cancellation is refused while a submitted Asset Value Adjustment is linked to the journal.

**Evidence** [journal_entry.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L203-L204) `JournalEntry.before_cancel`; [journal_entry.py L615–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L615-L627) `JournalEntry.has_asset_adjustment_entry`

---

<a id="e-acc-pinv-je-778"></a>

### E-ACC-PINV-JE-778 · Counterpart text on journal rows

`defaulting` · trigger `validate` · applies to Journal Entry · confidence high

While the journal is a draft, each row receives an `against_account` value. For Deferred Revenue and Deferred Expense vouchers it is the customer of the referenced document when the reference type is Sales Invoice and otherwise its supplier. For other vouchers, a debit row lists the distinct parties, or accounts where no party is set, of all credit rows, and a credit row lists those of all debit rows, joined by commas. The join comes from a set, so the order is not fixed. A row with no positive amount keeps its earlier value.

**Evidence** [journal_entry.py L155–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L155-L156) `JournalEntry.validate`; [journal_entry.py L952–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L952-L973) `JournalEntry.set_against_account`

---

<a id="e-acc-pinv-je-779"></a>

### E-ACC-PINV-JE-779 · Journal must balance to be submitted

`validation` · trigger `before_submit` · applies to Journal Entry · confidence high

A journal with a non-zero `difference` cannot be submitted, and the message shows the difference. A multicurrency Exchange Gain Or Loss journal is exempt. The submit hook skips the check during data import. Saving a draft does not run it from the validate sequence, but the balancing action and the write-off row builder call it too.

**Refused when**

- Total debit must equal total credit; the refusal states the difference.

**Evidence** [journal_entry.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L212-L215) `JournalEntry.before_submit`; [journal_entry.py L981–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L981-L988) `JournalEntry.validate_total_debit_and_credit`; [journal_entry.py L1309–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1309-L1310) `JournalEntry.get_balance`; [journal_entry.py L1341–1341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1341-L1341) `JournalEntry.get_outstanding_invoices`

---

<a id="e-acc-pinv-je-780"></a>

### E-ACC-PINV-JE-780 · Place the difference on a row

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.JournalEntry.get_balance` · applies to Journal Entry · confidence high

The balancing action refuses a journal with no rows. It rounds the stored `difference` to its precision. When that is not zero, it picks the last row that has neither a debit nor a credit in account currency, or appends a row with the given `difference_account` and the company default cost center. That row gets `exchange_rate` 1, and receives the difference as a credit when positive or as a debit when negative, in both account and base amounts. Totals are then recomputed and the balance check runs, also when the difference was zero. A reused row on a foreign-currency account keeps the rate of 1 only until the next save, when the rate is looked up again and the company-currency amount changes.

**Refused when**

- A journal without entries cannot be balanced.

**Edge cases**

- The client action passes no `difference_account`, so an appended row has no account.
- A reused blank row has its `exchange_rate` replaced by 1.

**Evidence** [journal_entry.py L1277–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1277-L1310) `JournalEntry.get_balance`; [journal_entry.js L485–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L485-L489) `<module>`; [journal_entry.py L1044–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1044-L1069) `JournalEntry.set_exchange_rate`

---

<a id="e-acc-pinv-je-781"></a>

### E-ACC-PINV-JE-781 · Write-off rows from outstanding invoices

`posting` · trigger `client, api:erpnext.accounts.doctype.journal_entry.journal_entry.JournalEntry.get_outstanding_invoices` · applies to Journal Entry · confidence high

The action clears all account rows and adds one row per selected invoice with its account, party and invoice reference. With `write_off_based_on` Accounts Receivable the row is a Customer credit referencing the Sales Invoice; with Accounts Payable it is a Supplier debit referencing the Purchase Invoice. The amounts are rounded at the credit or debit precision. One further row without an account is then appended with the total on the opposite side. The balance check runs on the stored `difference`, which is not recomputed here. The amounts are account-currency amounts only; no exchange rate, company-currency amount or cost center is set. The action is the form button for outstanding invoices.

**Refused when**

- When the stored `difference` is not zero, the action is refused by the balance check, except for a multicurrency Exchange Gain Or Loss journal.

**Edge cases**

- When no invoice matches, a row with neither account nor amount is still appended.

**Evidence** [journal_entry.py L1312–1341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1312-L1341) `JournalEntry.get_outstanding_invoices`; [journal_entry.json L382–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L382-L385) `<module>`; [journal_entry.py L982–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L982-L983) `JournalEntry.validate_total_debit_and_credit`

---

<a id="e-acc-pinv-je-782"></a>

### E-ACC-PINV-JE-782 · Payment journal draft from an invoice

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_payment_entry_against_invoice` · applies to Journal Entry · confidence high

When the payment-by-journal setting is on, the payment action of a sales or purchase invoice calls this method, which requires permission on the invoice. A sales invoice uses the Customer and the discounting account if one applies, else `debit_to`; otherwise the Supplier and `credit_to` are used. A positive sales outstanding or negative purchase outstanding credits the party and debits the bank; other cases debit the party and credit the bank. The amount is the given one, else the absolute outstanding, and the row is not marked as an advance. The method does not check that the invoice is submitted or has anything outstanding.

**Evidence** [journal_entry.py L1493–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1493-L1531) `get_payment_entry_against_invoice`; [transaction.js L3231–3243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3231-L3243) `<module>`

---

<a id="e-acc-pinv-je-783"></a>

### E-ACC-PINV-JE-783 · Advance journal draft from an order

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_payment_entry_against_order` · applies to Journal Entry · confidence high

When the payment-by-journal setting is on, the payment action of a document other than a sales or purchase invoice calls this method. It requires permission on the order and refuses an order whose `per_billed`, rounded to 2 decimals, is above zero. A Sales Order credits the customer and debits the bank; other orders debit the supplier and credit the bank. Without a given `amount`, it uses the base grand total less `advance_paid` when the party account is in company currency, else the grand total less `advance_paid`. The row is marked as an advance.

**Refused when**

- A payment is refused for an order that already has billing.

**Evidence** [journal_entry.py L1447–1490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1447-L1490) `get_payment_entry_against_order`; [transaction.js L3231–3243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3231-L3243) `<module>`

---

<a id="e-acc-pinv-je-784"></a>

### E-ACC-PINV-JE-784 · Access check for reference outstanding

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_outstanding` · applies to Journal Entry · confidence high

The outstanding lookup, called by the client when a reference is chosen on a row, requires permission on Account. For a journal, Sales Invoice or Purchase Invoice reference it also requires read permission on that particular document before anything is returned.

**Refused when**

- A caller without Account access is refused.
- A caller who cannot read the referenced document is refused.

**Evidence** [journal_entry.py L1651–1660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1651-L1660) `get_outstanding`; [journal_entry.js L413–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L413-L426) `<module>`

---

<a id="e-acc-pinv-je-785"></a>

### E-ACC-PINV-JE-785 · Defaults when an account is chosen on a row

`defaulting` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_account_details_and_party_type` · applies to Journal Entry · confidence high

Choosing an account requires company and posting date in the client, and permission on the account on the server. A Receivable account sets party type Customer, a Payable account sets Supplier, and any other type clears party type and party. The lookup also returns the account type, the account currency or else the company currency, the matching Bank Account of the company or nothing, and an exchange rate for the posting date. The client keeps the rate already on the row when the currency is unchanged and that rate is neither 0 nor 1.

**Evidence** [journal_entry.py L1727–1771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1727-L1771) `get_account_details_and_party_type`; [journal_entry.js L753–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L753-L779) `<module>`

---

<a id="e-acc-pinv-je-786"></a>

### E-ACC-PINV-JE-786 · Cancelling a disposal journal leaves the asset marks

`state` · trigger `on_cancel` · applies to Journal Entry, Asset · confidence medium

Submitting an Asset Disposal journal writes `disposal_date` and `journal_entry_for_scrap` on each referenced asset. Cancelling the journal does not clear them: the asset unwinding handles only Depreciation Entry journals and, for the voucher type Journal Entry, a refusal. Scrap journals are created with the voucher type Asset Disposal, so that refusal does not apply to them. The supported way back is asset restoration, which clears both fields and then cancels the journal.

**Conditions**

- The journal voucher type is Asset Disposal.

**Porting notes**

- A re-implementation should block or reverse a direct cancellation of a disposal journal explicitly.

**Open questions**

- The asset keeps a link field to the journal, so the framework linked-document check may refuse a direct cancellation of a submitted asset journal; this is outside the code read here.

**Evidence** [journal_entry.py L467–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L467-L482) `JournalEntry.update_asset_on_disposal`; [journal_entry.py L551–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L551-L553) `JournalEntry.unlink_asset_reference`; [journal_entry.py L595–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L595-L600) `JournalEntry.unlink_asset_reference`; [depreciation.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L455-L455) `create_journal_entry_for_scrap`; [depreciation.py L497–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L497-L501) `cancel_journal_entry_for_scrap`

---

<a id="e-acc-pinv-je-787"></a>

### E-ACC-PINV-JE-787 · Exchange rate method used by journals and tax rows

`defaulting` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_exchange_rate, called-by:set_exchange_rate, client` · applies to Journal Entry, Purchase Invoice · confidence high

The method returns the rate for an account. A rate passed as text is converted to a number, with 1 when the result is zero. The account is read from cache; company and account currency default from it. In company currency the rate is 1. In a foreign currency, when the reference is a named Sales Invoice or Purchase Invoice, the `conversion_rate` of that invoice replaces any passed rate; otherwise a passed rate that is empty, zero or 1 is replaced by the dated market rate when a currency and posting date are known, and any other passed rate is kept. A falsy result is returned as 1.

**Conditions**

- The dated lookup needs an empty or unit passed rate, an account currency and a `posting_date`.

**Refused when**

- An account that cannot be found is refused.

**Edge cases**

- The `debit` and `credit` arguments are accepted and never used.
- When the named invoice is not found, the passed rate is overwritten by the empty result and 1 is returned.
- The method is callable remotely and performs no permission check of its own on the account or the referenced invoice.

**Evidence** [journal_entry.py L1774–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1774-L1817) `get_exchange_rate`

---

<a id="e-acc-pinv-je-788"></a>

### E-ACC-PINV-JE-788 · Average exchange rate of an account balance

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_average_exchange_rate` · applies to Journal Entry · confidence high

The method reads the balance of the account in account currency. When that balance is zero it returns 0; otherwise it reads the balance in company currency and returns company balance divided by account balance, without rounding. The balance reading rules, including permission, are in [E-ACC-PINV-JE-660](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-660).

**Conditions**

- The account currency balance is not zero.

**Edge cases**

- The two balances are read by separate queries with no explicit date.
- A search of the application code found no caller of this method.

**Formula**

exchange_rate = balance in company currency / balance in account currency

**Evidence** [journal_entry.py L1820–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1820-L1828) `get_average_exchange_rate`

---

<a id="e-acc-pinv-je-789"></a>

### E-ACC-PINV-JE-789 · Draft for the counterpart intercompany journal

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.make_inter_company_journal_entry, client` · applies to Journal Entry · confidence high

The method builds a new unsaved Journal Entry with the requested voucher type and company, today as posting date and `inter_company_journal_entry_reference` set to the given journal name, and returns it as data. It adds no account rows and saves nothing.

**Edge cases**

- The method does not check that the named journal exists, and performs no permission check of its own.

**Evidence** [journal_entry.py L1831–1838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1831-L1838) `make_inter_company_journal_entry`

---

<a id="e-acc-pinv-je-790"></a>

### E-ACC-PINV-JE-790 · Permission to request a reverse journal

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.make_reverse_journal_entry, called-by:make_reverse_journal, client` · applies to Journal Entry · confidence high

Before anything else the method checks that the user has permission on the source Journal Entry, so that the later refusals do not disclose which entry reverses which. Only then does it pass the source and optional target document to the reverse mapping ([E-ACC-PINV-JE-173](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-173) and [E-ACC-PINV-JE-174](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-174)).

**Refused when**

- A user without permission on the source journal is refused with a permission error.

**Edge cases**

- The exchange revaluation reversal calls this method for each journal, then sets today as posting date and saves the draft.

**Evidence** [journal_entry.py L1842–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1842-L1848) `make_reverse_journal_entry`; [exchange_rate_revaluation.py L631–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L631-L634) `<module>`

---

<a id="e-acc-pinv-je-791"></a>

### E-ACC-PINV-JE-791 · Naming series choices offered to journal templates

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry_template.journal_entry_template.get_naming_series, client` · applies to Journal Entry Template · confidence high

The method returns the options text of the `naming_series` field of Journal Entry, read from the document type definition, so that the template form can offer the same series.

**Evidence** [journal_entry_template.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L71-L73) `get_naming_series`

---

<a id="e-acc-pinv-je-792"></a>

### E-ACC-PINV-JE-792 · Immediate or queued creation of opening invoices

`automation` · trigger `api:erpnext.accounts.doctype.opening_invoice_creation_tool.opening_invoice_creation_tool.OpeningInvoiceCreationTool.make_invoices` · applies to Opening Invoice Creation Tool · confidence high

The POST-only method requires a company and prepares all invoices first. With fewer than 50 invoices it imports them at once and returns the successful names. With 50 or more it queues the import under a job id built from the tool name, on the default queue with a timeout of 6000, unless that job is already queued, and returns nothing. In developer mode or tests the queued call runs immediately.

**Conditions**

- The batch size decides between immediate and queued import.

**Settings**

- The site setting `developer_mode` makes a queued import run immediately.

**Refused when**

- A large batch is refused outside tests when the background scheduler is inactive.

**Evidence** [opening_invoice_creation_tool.py L299–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L299-L323) `OpeningInvoiceCreationTool.make_invoices`

---

<a id="e-acc-pinv-je-793"></a>

### E-ACC-PINV-JE-793 · Accounts hints when an invoice form loads

`defaulting` · trigger `onload` · applies to Purchase Invoice · confidence high

The inherited accounts load step sends the Accounts Settings value `make_payment_via_journal_entry` to the form. For a new document of the listed types, including Purchase Invoice, it also builds the payment schedule.

**Settings**

- Accounts Settings `make_payment_via_journal_entry` is passed to the form.

**Evidence** [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [purchase_invoice.py L278–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L278-L279) `PurchaseInvoice.onload`

---

<a id="e-acc-pinv-je-794"></a>

### E-ACC-PINV-JE-794 · Applying allocated advances to the invoice on submit

`posting` · trigger `on_submit` · applies to Purchase Invoice · confidence high

For a non-return invoice, each advance row with an allocated amount above zero is turned into a reconciliation request against this invoice and the payable account, with the exchange rate of the invoice when the party currency is foreign and 1 otherwise, plus the populated accounting dimensions. The requests are grouped by advance voucher. Each is checked as unchanged and within its unadjusted amount, the voucher line is pointed to the invoice (splitting it when only part is used), the voucher is saved without permission checks, its ledger entries are rebuilt, and the outstanding of the invoice and its payment schedule are updated.

**Conditions**

- The invoice is not a return.
- Only rows with a positive allocated amount are sent.

**Refused when**

- A negative allocation is refused.
- An allocation above the unadjusted amount is refused.
- An advance voucher that was changed since it was picked is refused.

**Edge cases**

- A Payment Entry that books advances in a separate party account posts per reference advance entries instead of rebuilding its ledger.
- For a Journal Entry an exchange gain or loss journal is made for the entry.

**Evidence** [purchase_invoice.py L998–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L999) `PurchaseInvoice.on_submit`; [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L517–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L517-L582) `reconcile_against_document`; [utils.py L594–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L594-L654) `check_if_advance_entry_modified`; [utils.py L657–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L657-L662) `validate_allocated_amount`; [utils.py L686–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L686-L698) `update_reference_in_journal_entry`

---

<a id="e-acc-pinv-je-795"></a>

### E-ACC-PINV-JE-795 · Billing status of zero-value orders and receipts

`state` · trigger `on_submit` · applies to Purchase Invoice, Purchase Order, Purchase Receipt · confidence high

On submission of a non-return invoice, linked purchase receipts and then purchase orders that are submitted and have `base_net_total` equal to 0 get their billed percentage from quantities: the smaller of the source quantity and the quantity on submitted invoice lines referencing it, divided by the source quantity, times 100. A value of 99.999999 or more becomes 100. The value is written to `per_billed`; where the source has a billing status it becomes Not Billed below 0.001, Fully Billed from 99.999999, and Partly Billed otherwise; the source status is then recomputed.

**Conditions**

- The invoice is not a return.
- Only linked sources with docstatus 1 and a zero net total are changed.

**Open questions**

- The behaviour of the framework helper `safe_div` for a zero divisor was taken to be a zero result.

**Formula**

per_billed = min(source quantity, billed quantity) / source quantity × 100, or 0 when the source quantity is zero

**Evidence** [purchase_invoice.py L998–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L1001) `PurchaseInvoice.on_submit`; [status_updater.py L841–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L841-L863) `StatusUpdater.update_billing_status_for_zero_amount_refdoc`; [status_updater.py L865–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L865-L898) `StatusUpdater.update_billing_status`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

---

<a id="e-acc-pinv-je-796"></a>

### E-ACC-PINV-JE-796 · Back-link from the intercompany sales invoice

`integration` · trigger `on_submit` · applies to Purchase Invoice, Sales Invoice · confidence high

When the submitted invoice names a counterpart in `inter_company_invoice_reference`, that Sales Invoice is updated directly in the database so that its `inter_company_invoice_reference` holds the name of this Purchase Invoice. Without a reference nothing happens.

**Conditions**

- The invoice has a counterpart reference.

**Evidence** [purchase_invoice.py L1024–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1024-L1024) `PurchaseInvoice.on_submit`; [sales_invoice.py L3009–3012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3009-L3012) `update_linked_doc`; [sales_invoice.py L2999–3003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2999-L3003) `get_inter_company_counterpart`

---

<a id="e-acc-pinv-je-797"></a>

### E-ACC-PINV-JE-797 · Common party offset on submit

`posting` · trigger `on_submit` · applies to Purchase Invoice · confidence high

With `enable_common_party_accounting` on, an invoice with a nonzero outstanding whose supplier is the secondary party of a Party Link gets a system generated Journal Entry that is saved and submitted. It is dated on the invoice posting date and moves the absolute outstanding between the two party accounts: one line settles this invoice on the account of the supplier, the other goes to the account of the primary party, flagged as advance unless the invoice is a return. For a purchase the invoice line is a debit, and a credit on a return.

**Conditions**

- The setting is on, a party link exists and the outstanding is not zero.

**Steps**

1. Resolve both party accounts and their currencies; use the invoice cost center or the company default and copy the accounting dimensions to both lines.
2. When either account is in a foreign currency, convert the outstanding with rates dated on the posting date into company currency and into the primary account currency.
3. Save and submit the journal.

**Settings**

- Accounts Settings `enable_common_party_accounting` switches the behaviour on.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier account of this invoice (ordinary purchase) | Account of the primary party | Absolute outstanding, converted when multi-currency | Handled by invoice cancellation |

**Evidence** [purchase_invoice.py L1026–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1026-L1026) `PurchaseInvoice.on_submit`; [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [accounts_controller.py L3471–3567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3567) `AccountsController.create_advance_and_reconcile`

---

<a id="e-acc-pinv-je-798"></a>

### E-ACC-PINV-JE-798 · Order and request quantities recalculated from the trackers

`state` · trigger `on_submit, on_cancel` · applies to Purchase Invoice · confidence high

After the status trackers are configured, the shared updater recalculates every tracked quantity or amount from them and then validates the quantities against the allowed limits. The trackers for this invoice are billing of order lines and, with stock update, received and returned quantities ([E-ACC-PINV-JE-191](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-191) and [E-ACC-PINV-JE-224](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-224)).

**Conditions**

- A return without `update_billed_amount_in_purchase_order` starts submission with an empty tracker list before the stock trackers are added.

**Evidence** [purchase_invoice.py L987–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L987-L992) `PurchaseInvoice.on_submit`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`

---

<a id="e-acc-pinv-je-799"></a>

### E-ACC-PINV-JE-799 · Supplier invoice number uniqueness

`validation` · trigger `called-by:validate` · applies to Purchase Invoice · confidence high

When a bill number is present and uniqueness checking is enabled, find the fiscal year of the posting date for the company and refuse the invoice if another Purchase Invoice of the same supplier with the same bill number, not cancelled, is posted within that year.

**Conditions**

- `bill_no` is nonempty.
- Accounts Settings `check_supplier_invoice_uniqueness` is on.
- The caller runs this check only for nonreturns.

**Steps**

1. Resolve the fiscal year from posting date and company before querying.
2. Match bill number and supplier, excluding this document, among drafts and submitted invoices inside the year's start and end dates.
3. Refuse with a link to the first match.

**Settings**

- Accounts Settings `check_supplier_invoice_uniqueness`

**Refused when**

- The supplier invoice number is already used by another invoice in the fiscal year.
- No active fiscal year covers the posting date, so the year lookup refuses first.

**Edge cases**

- The duplicate search has no company filter, so another company's invoice for the same supplier can block the number.
- Posting date decides the year, not the supplier bill date.

**Evidence** [purchase_invoice.py L2159–2188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2159-L2188) `PurchaseInvoice.validate_supplier_invoice`; [purchase_invoice.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L306-L309) `PurchaseInvoice.validate`

---

<a id="e-acc-pinv-je-800"></a>

### E-ACC-PINV-JE-800 · Put a submitted invoice on hold

`state` · trigger `whitelisted:block_invoice` · applies to Purchase Invoice · confidence high

On request by a user with write permission, hold the invoice after checking that it is not a return, is not a draft, has positive outstanding and any release date is in the future. Store the hold flag, the hold comment as text and the release date directly.

**Conditions**

- The request uses POST and the user can write the invoice.

**Steps**

1. Check write permission.
2. Set hold flag and release date in memory.
3. Run the hold, outstanding and release date checks.
4. Persist `on_hold`, `hold_comment` and `release_date`.

**Refused when**

- A return invoice cannot be held.
- A draft cannot be held.
- A release date today or earlier is refused.
- An invoice without positive outstanding cannot be held ([E-ACC-PINV-JE-286](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-286)).

**Edge cases**

- The release date is optional, giving a hold with no end date.
- The stored status is not recalculated.
- The draft check does not itself exclude cancelled invoices.

**Evidence** [purchase_invoice.py L2286–2292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2286-L2292) `PurchaseInvoice.block_invoice`; [purchase_invoice.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L490-L495) `PurchaseInvoice.validate_invoice_hold`; [purchase_invoice.py L513–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L513-L515) `PurchaseInvoice.validate_release_date`

---

<a id="e-acc-pinv-je-801"></a>

### E-ACC-PINV-JE-801 · Release a held invoice

`state` · trigger `whitelisted:unblock_invoice` · applies to Purchase Invoice · confidence high

On a POST request by a user with write permission, clear the hold flag and the release date directly.

**Conditions**

- The user can write the invoice.

**Edge cases**

- No check on document state or current hold is made.
- The hold comment is left in place.

**Evidence** [purchase_invoice.py L2295–2297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2295-L2297) `PurchaseInvoice.unblock_invoice`

---

<a id="e-acc-pinv-je-802"></a>

### E-ACC-PINV-JE-802 · Change the release date of a hold

`state` · trigger `whitelisted:change_release_date` · applies to Purchase Invoice · confidence high

On a POST request by a user with write permission, require the invoice to be on hold, rerun the hold checks with the new release date and store only that date.

**Conditions**

- The user can write the invoice.
- The invoice is currently on hold.

**Steps**

1. Check write permission.
2. Refuse an invoice that is not held.
3. Assign the date and run the checks under [E-ACC-PINV-JE-800](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-800).
4. Persist `release_date`.

**Refused when**

- An invoice that is not blocked cannot have its release date changed.

**Edge cases**

- An empty date removes the release date and keeps the hold.
- A held invoice whose outstanding is no longer positive cannot have its date changed.

**Evidence** [purchase_invoice.py L2300–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2300-L2309) `PurchaseInvoice.change_release_date`

---

<a id="e-acc-pinv-je-803"></a>

### E-ACC-PINV-JE-803 · Create a debit note from an invoice

`integration` · trigger `whitelisted:make_debit_note` · applies to Purchase Invoice · confidence high

Build an unsaved return Purchase Invoice from the named invoice through the common return mapper, optionally filling a supplied target document.

**Conditions**

- The mapper requires the source invoice to be submitted.

**Steps**

1. Call `make_return_doc` for Purchase Invoice.
2. The mapper marks the new document as a return against the source, negates quantities and links each row to its source row.

**Evidence** [purchase_invoice.py L2417–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2417-L2420) `make_debit_note`; [sales_and_purchase_return.py L1161–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1161-L1170) `make_return_doc`; [sales_and_purchase_return.py L847–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L847-L851) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L942–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L943) `make_return_doc.update_item`; [sales_and_purchase_return.py L1022–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1022-L1022) `make_return_doc.update_item`

---

<a id="e-acc-pinv-je-804"></a>

### E-ACC-PINV-JE-804 · Create a stock entry from an invoice

`integration` · trigger `whitelisted:make_stock_entry` · applies to Purchase Invoice, Stock Entry · confidence high

Map a submitted Purchase Invoice into an unsaved Stock Entry and its items into entry rows, carrying stock quantity as transfer quantity and the batch number.

**Conditions**

- The source invoice is submitted.

**Steps**

1. Map the header to Stock Entry.
2. Map each invoice item to Stock Entry Detail with `stock_qty` to `transfer_qty` and `batch_no`.
3. Return the mapped document without saving it.

**Edge cases**

- The mapper itself applies no filter for stock items, stock update or quantity already moved.

**Evidence** [purchase_invoice.py L2424–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2424-L2438) `make_stock_entry`

---

<a id="e-acc-pinv-je-805"></a>

### E-ACC-PINV-JE-805 · Create an intercompany sales invoice

`integration` · trigger `whitelisted:make_inter_company_sales_invoice` · applies to Purchase Invoice, Sales Invoice · confidence high

Map a submitted Purchase Invoice of an internal supplier into an unsaved Sales Invoice of the counterpart company using the shared intercompany transaction mapper.

**Conditions**

- The source invoice is submitted and passes the intercompany party and price list validation.

**Steps**

1. Call the shared mapper with Purchase Invoice as source doctype.
2. Link the new Sales Invoice to this invoice and set the counterpart company and customer.
3. Reset conversion rates and fill missing values.
4. Copy rows with positive quantity and the rate, without income account, expense account, cost center or warehouse; with stock update map source warehouse to target warehouse with batch and serial numbers.
5. Refuse if the Purchase Invoice already references a Sales Invoice or no rows remain.

**Refused when**

- The purchase invoice already has an intercompany sales invoice.
- No rows remain to be invoiced.

**Edge cases**

- Negative return rows are not copied.

**Evidence** [purchase_invoice.py L2442–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2442-L2445) `make_inter_company_sales_invoice`; [sales_invoice.py L3261–3281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3261-L3281) `make_inter_company_transaction`; [sales_invoice.py L3296–3297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3296-L3297) `make_inter_company_transaction.update_details`; [sales_invoice.py L3346–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3349) `make_inter_company_transaction.update_details`; [sales_invoice.py L3379–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3379-L3388) `make_inter_company_transaction.get_pending_qty`; [sales_invoice.py L3408–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3408-L3416) `make_inter_company_transaction`; [sales_invoice.py L3425–3432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3425-L3432) `make_inter_company_transaction`; [sales_invoice.py L3440–3470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3440-L3470) `make_inter_company_transaction`; [sales_invoice.py L3235–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3235-L3240) `validate_no_counterpart_sales_invoice`

---

<a id="e-acc-pinv-je-806"></a>

### E-ACC-PINV-JE-806 · Which invoices count as receipt billing

`calculation` · trigger `called-by:validate` · applies to Purchase Invoice · confidence high

A normal invoice always counts as billing its receipts. A debit note counts only when it updates billed amount in the receipt or was made from a purchase return, meaning a referenced receipt row has negative received quantity. Only counting documents run the receipt multiple-billing check.

**Conditions**

- The invoice is not a return, or one of the two debit note conditions holds.

**Evidence** [purchase_invoice.py L2250–2267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2250-L2267) `PurchaseInvoice.counts_as_receipt_billing`; [purchase_invoice.py L333–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L334) `PurchaseInvoice.validate`

---

<a id="e-acc-pinv-je-807"></a>

### E-ACC-PINV-JE-807 · Draft journal for a share movement

`integration` · trigger `whitelisted:make_jv_entry` · applies to Share Transfer, Journal Entry · confidence high

Return an unsaved Journal Entry of type Journal Entry for the given company, dated today, with two rows: a debit of the amount to the first account with the debit party, and a credit of the same amount to the payment account with the credit party, both in account currency.

**Conditions**

- The caller supplies company, both accounts, amount and both party type and party pairs.

**Steps**

1. Create the journal header.
2. Add the debit row, then the credit row.
3. Return the document as data without saving.

**Edge cases**

- The method does not read a Share Transfer, store any link to one or prevent creating the journal repeatedly.
- No exchange rate or cost center is set here.

**Evidence** [share_transfer.py L348–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L348-L382) `make_jv_entry`

---

<a id="e-acc-pinv-je-808"></a>

### E-ACC-PINV-JE-808 · Journal accounts and parties by movement type

`defaulting` · trigger `client:create_journal_entry` · applies to Share Transfer · confidence high

On a submitted Share Transfer with both accounts filled, the form offers journal creation. A Transfer uses the equity or liability account on both sides, debiting the sender and crediting the recipient. An Issue debits the asset account without a party and credits equity or liability with the recipient as party. A Purchase debits equity or liability with the sender as party and credits the asset account without a party. Party type is Shareholder wherever a party is given, and the amount is the transfer amount.

**Conditions**

- `docstatus` is 1.
- `equity_or_liability_account` and `asset_account` are both set.

**Edge cases**

- A Transfer does not require an asset account and its field is hidden, so the button normally does not appear for it.

**Evidence** [share_transfer.js L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L17-L21) `<module>`; [share_transfer.js L72–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L72-L101) `<module>`; [share_transfer.js L102–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L102-L113) `<module>`

---

<a id="e-acc-pinv-je-809"></a>

### E-ACC-PINV-JE-809 · Share transfer form restrictions

`validation` · trigger `client:form` · applies to Share Transfer · confidence high

The form excludes company holders from both party pickers, limits the equity or liability account to leaf Equity or Liability accounts and the asset account to leaf Asset accounts, both of the company and in its default currency, requires the asset account except for Transfer, and recalculates amount as number of shares times rate when either changes.

**Conditions**

- These limits apply in the desk form only.

**Edge cases**

- The server does not repeat the picker filters.

**Formula**

amount = `no_of_shares` × `rate`

**Evidence** [share_transfer.js L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L8-L23) `<module>`; [share_transfer.js L25–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L25-L60) `<module>`; [share_transfer.js L67–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.js#L67-L69) `<module>`

---
