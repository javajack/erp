---
title: "E-STK-LEDGER: rules 481 to 496"
description: "Rule catalogue for Stock ledger, valuation, bins, reposting and stock closing, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Stock ledger, valuation, bins, reposting and stock closing](/kb/inventory/e-stk-ledger/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-ledger-481"></a>

### E-STK-LEDGER-481 · Recover sales rates for internal purchase recalculation

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

On an internal supplier purchase, prefer the linked original purchase row’s sales incoming rate for a return. Next use a referenced delivery Packed Item’s incoming rate when present in the name map. Otherwise use the linked Delivery Note Item for Purchase Receipt or Sales Invoice Item for Purchase Invoice. Without that link request internal incoming pricing for negated stock units in the source warehouse using posting or transaction date, posting time or now, bundle, company, voucher, detail and zero allowance, with missing-rate errors disabled. Multiply all but the original purchase return rate by the conversion factor or one.

**Conditions**

- Only a flagged purchase recalculation for an internal supplier reaches this step. A linked sales detail supplies its incoming rate.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L226-L240) `BuyingController.get_component_incoming_rates`; [buying_controller.py L1255–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1255-L1305) `BuyingController.set_sales_incoming_rate_for_internal_transfer`; [buying_controller.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L909) `BuyingController.update_valuation_rate`

---

<a id="e-stk-ledger-482"></a>

### E-STK-LEDGER-482 · Classify valuation taxes for purchase recalculation

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

For Valuation and Valuation and Total charges take the base amount after discount, negating deductions. Pool On Net Total charges and retain each account and sign. Apply Actual charges marked for full allocation solely to stock and asset items. Use per-item taxes for On Item Quantity and for nonzero On Previous Row Amount or On Previous Row Total charges with item allocation enabled. Take signed floating amounts by tax index and item index from populated transient details or map saved tax and item row names to indices. Spread every other charge independently over all coded items.

**Conditions**

- Only valuation categories affect cost. Shares of nonstock, nonasset rows in a general allocation are not capitalized.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L910–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L910-L944) `BuyingController.update_valuation_rate`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`

---

<a id="e-stk-ledger-483"></a>

### E-STK-LEDGER-483 · Allocate each purchase charge and its rounding remainder

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

For each nonzero charge with eligible coded rows use base net amounts as weights. If they sum to zero use quantity. On a Purchase Receipt outside same-company internal transfer with rejected valuation enabled, substitute rejected quantity on zero accepted rows except returns whose original receipt detail accepted units or had no tax amount. Skip a zero aggregate basis. Compute shares in document order for nonzero weights only and add each to the item index balance. Round each share at item tax amount precision and give the last participating row the rounded remaining charge.

**Conditions**

- Use all coded items or only stock and assets as specified by [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-5/#e-stk-ledger-482).

**Formula**

Nonfinal share = rounded(charge × row basis / aggregate basis). Last share = rounded(charge − preceding rounded shares).

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1121–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1147) `BuyingController._spread_charge_over_items`; [buying_controller.py L1149–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1149-L1165) `BuyingController.get_chargeable_qty`; [buying_controller.py L1167–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1167-L1174) `BuyingController.get_uncharged_receipt_rows`; [accounts_controller.py L3435–3449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3449) `AccountsController.is_internal_transfer`

---

<a id="e-stk-ledger-484"></a>

### E-STK-LEDGER-484 · Recalculate purchase stock-unit value in company currency

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

Zero the rate for missing item or neither accepted nor rejected quantity. Otherwise consume the net-total tax share under [E-STK-LEDGER-485](/kb/rules/e-stk-ledger-5/#e-stk-ledger-485) even for a nonstock, nonasset item whose rate becomes zero. For stock or asset items round the combined tax share at item tax precision, round row floats except conversion factor and replace a zero factor under [E-STK-LEDGER-345](/kb/rules/e-stk-ledger-3/#e-stk-ledger-345). Start from base net amount or, with a truthy sales incoming rate, use separately rounded stock units times that rate divided by conversion factor. For a falsy amount and rejected units with rejected valuation enabled use rejected units times base net rate. Apply the stock denominator of [E-STK-LEDGER-486](/kb/rules/e-stk-ledger-5/#e-stk-ledger-486) and call the default regional hook, which performs no further calculation.

**Conditions**

- The transit amount uses accepted quantity except for a same-company internal supplier stock receipt with zero accepted quantity, when it uses rejected units. Stock receipts are Purchase Receipt and stock-updating Purchase Invoice.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables rejected amount substitution.

**Formula**

Valuation rate = (net amount + item tax + landed costs + purchase invoice amount difference) / valued stock units. For old subcontracting replace invoice difference by supplied material cost.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L902–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1408–1412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1412) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L1414–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1415) `BuyingController.is_internal_receipt`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L2199–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2199-L2200) `update_regional_item_valuation_rate`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L3435–3449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3449) `AccountsController.is_internal_transfer`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`

---

<a id="e-stk-ledger-485"></a>

### E-STK-LEDGER-485 · Consume the On Net Total remainder by purchase row position

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

For coded rows with accepted or rejected quantity, assign the remaining signed On Net Total pool when the iteration position equals the maximum item index, counting from one. Otherwise parse the item tax rate mapping when present and sum signed contributions for the retained tax accounts. Use zero for missing rates and skip `N/A`. Subtract the result from the pool before testing whether the item is stock or an asset. Add the other allocations of [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-5/#e-stk-ledger-482) by item index for eligible items.

**Conditions**

- A skipped final position does not pass its remainder back to earlier rows. A truthy sales incoming rate replaces the base net amount with accepted units times that rate.

**Formula**

Account contribution = net basis × rate / 100 × sign, with negative sign for a deduction.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L919–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L919-L946) `BuyingController.update_valuation_rate`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-stk-ledger-486"></a>

### E-STK-LEDGER-486 · Determine the purchase valuation denominator

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation, Purchase Receipt, Purchase Invoice · confidence high

Convert accepted units at the row conversion factor and round at stock quantity precision. Add separately converted and rounded rejected units only on a stock-updating Purchase Invoice outside a same-company internal transfer with both rejected valuation and rejected billing enabled. On a falsy resulting quantity use converted rounded rejected units, then accepted units times conversion factor without rounding. Do not apply final rate rounding here.

**Conditions**

- Require a stock or asset item with accepted or rejected quantity. The fallback to rejected units also applies when they were excluded initially.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` and `set_valuation_rate_for_rejected_materials` together permit the additional invoice units.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [repost_item_valuation.py L674–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L674-L682) `repost`; [buying_controller.py L952–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L952-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_settings.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L94) `is_rejected_material_valued`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`

**Tests cited** `TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt`

---

<a id="e-stk-ledger-487"></a>

### E-STK-LEDGER-487 · Include supplied costs under old subcontracting

`calculation` · trigger `called-by:RepostItemValuation._recalculate_valuation_rate` · applies to Repost Item Valuation · confidence high

When a qualifying purchase uses the old subcontracting flow, take only supplied children referencing the purchase detail. The recalculation defaults to resetting outgoing rates. For stock raw materials request incoming pricing for negated consumed quantity in the supplier warehouse with posting fields, child identifier, bundle, serial and batch. Replace the child rate in memory only if the retrieved rate is positive. Sum all matching child amounts and assign the sum to the purchase row’s supplied cost.

**Conditions**

- Nonstock supplied children retain their original rate. The repost routine explicitly persists the resulting purchase item valuation rates only.

**Formula**

Child amount = consumed units × rate rounded at child amount precision. A missing group contributes zero.

**Evidence** [repost_item_valuation.py L561–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L561-L568) `RepostItemValuation._recalculate_valuation_rate`; [buying_controller.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L909) `BuyingController.update_valuation_rate`; [buying_controller.py L965–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L965-L989) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1851) `SubcontractingController.get_supplied_items_cost`

---

<a id="e-stk-ledger-488"></a>

### E-STK-LEDGER-488 · Dispatch bundle pricing for returns and inward stock

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

On the document path select rates only for Inward or Outward bundles outside Installation Note, Job Card, Maintenance Schedule and Pick List. For a named Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, POS Invoice or Subcontracting Receipt read the return flag and original number. Both must be truthy to select linked return pricing. Without that link use the ordinary handler for the bundle direction. When original pricing supplies no details only Inward falls back to ordinary pricing.

**Conditions**

- The bundle exists and the movement is nonnegative or is a negative return outside Stock Reconciliation and Asset Capitalization.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L492–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L498) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L575–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L575-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`

---

<a id="e-stk-ledger-489"></a>

### E-STK-LEDGER-489 · Locate original bundle rows for tracked returns

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Without a return detail use no original prices. Resolve the original item link by voucher type, retrying through the packed parent detail on a sales miss. Select submitted children of active bundles for original number, item and original detail by ascending bundle creation then child index. On purchase and subcontract receipts and purchase invoices restrict child warehouse when it matches a submitted original accepted or rejected warehouse. For sales, find one delivered packed bundle via the return packed link matching the detail directly or its parent detail and current bundle, without explicit ordering. Move its rows last so they win repeated keys.

**Conditions**

- Linked returns follow [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-5/#e-stk-ledger-488). A missing Subcontracting Receipt link selects the supplied-material search of [E-STK-LEDGER-490](/kb/rules/e-stk-ledger-5/#e-stk-ledger-490) instead.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L634–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L757–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L757-L780) `SerialandBatchBundle.get_delivered_packed_item_bundle`; [serial_and_batch_bundle.py L782–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L782-L790) `SerialandBatchBundle.get_return_against_packed_item`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`

---

<a id="e-stk-ledger-490"></a>

### E-STK-LEDGER-490 · Recover identity prices from supplied or legacy movements

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For a missing subcontract detail link follow the returned supplied row through the receipt item to its original and consumed material with the same reference and raw item. Restrict consumed rows to the original receipt and submitted children, excluding an item warehouse equal to the original rejected warehouse or its blank substitute. Order by consumed index then child index. For other tracked returns lacking bundle results, read active unbundled ledger rows with null bundle for original number, detail, item and any applicable warehouse, without explicit ordering. Expand inline serials or use the batch, taking incoming rate except on issues where absolute value change per unit applies. Keep the last rate per serial and price each batch from the last contributing bundle only.

**Conditions**

- A linked return requires original detail pricing under [E-STK-LEDGER-489](/kb/rules/e-stk-ledger-5/#e-stk-ledger-489). An empty result gives no price map. Legacy rows carry no weighting quantity.

**Formula**

Batch price = sum of signed units × rate / sum of signed units, using the last rate for one row or zero total units.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L634–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L699–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L699-L729) `SerialandBatchBundle.get_valuation_rate_for_returned_supplied_item`; [serial_and_batch_bundle.py L732–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L732-L755) `SerialandBatchBundle.get_valuation_details`; [serial_and_batch_bundle.py L792–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L792-L838) `SerialandBatchBundle.get_legacy_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L4568–4575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4568-L4575) `get_average_rate`

---

<a id="e-stk-ledger-491"></a>

### E-STK-LEDGER-491 · Apply original tracking rates and update return queues

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

With original pricing validate serial and batch membership unless replaying outside tests. Skip rate writes when serial-wise pricing is disabled for a serialized item. Otherwise take the serial rate or, without a serial, the batch rate. On replay replace a null match with the corresponding sorted key at the child’s one-based index. Apply [E-STK-LEDGER-492](/kb/rules/e-stk-ledger-5/#e-stk-ledger-492) before conversion to float. For nonserialized FIFO or LIFO with unflagged batch children, seed from the prior queue when available and process those children in order.

**Conditions**

- Original prices exist under [E-STK-LEDGER-489](/kb/rules/e-stk-ledger-5/#e-stk-ledger-489) or [E-STK-LEDGER-490](/kb/rules/e-stk-ledger-5/#e-stk-ledger-490). Only a missing price during replay uses positional substitution.

**Steps**

1. For eligible pooled batches append positive units and rate, or remove absolute negative units using the return price and purchase-return matching. Serialize the resulting queue onto the child.
2. Save each priced child’s incoming rate, signed quantity times rate and queue.

**Refused when**

- When membership checks apply, reject a serial absent from the original and identify the serial and original voucher.
- When membership checks apply, reject a batch absent from the original and identify the batch and original voucher.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L492–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L616–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L616-L632) `SerialandBatchBundle.validate_returned_serial_batch_no`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

---

<a id="e-stk-ledger-492"></a>

### E-STK-LEDGER-492 · Override the original outward batch return rate

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For Outward returns without serial tracking collect populated batch identifiers and select only batches with individual valuation enabled. Restrict the outward pricing input to those batches. For each nonserial child with nonzero available quantity replace the original price with the absolute current batch average, including a zero average. Absent or zero availability preserves the original price.

**Conditions**

- Require original return pricing. Skip this override for Moving Average with global batchwise valuation disabled, for serial tracking, for Inward, or when no eligible batches exist.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` suppresses this override for Moving Average.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L492–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L548) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L579–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L579-L614) `SerialandBatchBundle.get_batchwise_return_avg_rates`; [serial_and_batch_bundle.py L964–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L986) `SerialandBatchBundle.get_sle_for_outward_transaction`

---

<a id="e-stk-ledger-493"></a>

### E-STK-LEDGER-493 · Choose the initial inward bundle price

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Start with zero and read a linked detail when both voucher and detail are supplied. Use valuation rate except for Sales Invoice, Delivery Note and Quotation using incoming rate and POS Invoice using rate. Use the voucher Item table except Stock Entry Detail, Asset Capitalization Stock Item, Asset Repair Consumed Item and Quotation Packed Item. Subcontracting Receipt requires a detail and uses rate on the supplied row if present, otherwise the receipt item. On null sales detail pricing try packed incoming rate by parent detail and item then by detail name. For rejected purchase transit stock prefer a truthy sales incoming rate divided by conversion factor or one.

**Conditions**

- Use on ordinary Inward pricing or the Inward fallback under [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-5/#e-stk-ledger-488). A numeric zero sales rate does not start the packed lookup.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L575–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L575-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L1016–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1016-L1085) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1567–1584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1567-L1584) `SerialandBatchBundle.get_transit_rate`; [serial_and_batch_bundle.py L1925–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1925-L1940) `SerialandBatchBundle.child_table`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`

---

<a id="e-stk-ledger-494"></a>

### E-STK-LEDGER-494 · Write inward bundle children and preserve packed prices

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Prefer the transfer identity map from [E-STK-LEDGER-495](/kb/rules/e-stk-ledger-5/#e-stk-ledger-495) or, when empty, original consumed identity rates from [E-STK-LEDGER-469](/kb/rules/e-stk-ledger-4/#e-stk-ledger-469) for nonrejected, nonstandard supplied returns. Default missing keys to the row rate of [E-STK-LEDGER-493](/kb/rules/e-stk-ledger-5/#e-stk-ledger-493). Force rejected units to zero on Subcontracting Receipt or when unvalued under the purchase settings, except transit stock is valued. Otherwise skip a child only for equal rates at incoming precision, no queue, no queue treatment and truthy quantity and value change. A packed fallback preserves a truthy existing child rate even after the zero override. Write a floating rate, recomputing signed value for truthy quantity only.

**Conditions**

- An inward rate refresh is due under [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-5/#e-stk-ledger-488). For FIFO or LIFO with unflagged batches initialize the queue from a populated predecessor queue when available. Append each unflagged batch child’s units and rate and serialize onto the child. Use the grouped writes of [E-STK-LEDGER-307](/kb/rules/e-stk-ledger-3/#e-stk-ledger-307).

**Settings**

- Outside transit, rejected valuation requires Buying Settings `set_valuation_rate_for_rejected_materials` and for Purchase Invoice also `bill_for_rejected_quantity_in_purchase_invoice`.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L1016–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1016-L1118) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1538–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1538-L1565) `SerialandBatchBundle.get_subcontracting_return_rates`; [buying_settings.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L94) `is_rejected_material_valued`; [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`; [serial_and_batch_bundle.py L4539–4556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4539-L4556) `save_entry_rates`; [serial_and_batch_bundle.py L4559–4565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4559-L4565) `group_by_rate`

---

<a id="e-stk-ledger-495"></a>

### E-STK-LEDGER-495 · Carry outward identity rates into transfer receipts

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For an inward bundle with a detail and tracking pricing enabled, select uncancelled Outward bundles by voucher type, detail and item. Use only submitted matches if any, otherwise all matches. Read their children by parent without a specified order and keep the last price per serial and batch combination. Stock Entry needs a source warehouse and adds detail additional cost per transfer unit. Delivery Note and Sales Invoice need a target warehouse and add nothing. Purchase Receipt and Purchase Invoice need a source warehouse and add landed charges per stock unit except for rejected or zero stock quantity which add nothing.

**Conditions**

- Other types, missing warehouse links, no matching bundles or a serialized item with serial-wise pricing disabled yield an empty map.

**Formula**

Identity price = outward child incoming rate + transfer cost per unit.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L1085–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1085-L1092) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1463–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1463-L1499) `SerialandBatchBundle.get_transfer_rates`; [serial_and_batch_bundle.py L1501–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1501-L1536) `SerialandBatchBundle.get_transfer_added_cost_per_unit`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

---

<a id="e-stk-ledger-496"></a>

### E-STK-LEDGER-496 · Check outward bundle batches on the document path

`state` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip ordinary Outward pricing when serial-wise valuation is disabled for a serialized item. Otherwise construct the movement with bundle instant, creation, pair, company, type, detail and bundle, adding voucher number only on submission. Normalize child quantities and values to negative magnitudes, capping serial quantities at one in magnitude, save total quantity and use it as movement. Use serial valuation when tracked and batch valuation otherwise, with child queue pricing under [E-STK-LEDGER-363](/kb/rules/e-stk-ledger-4/#e-stk-ledger-363). For batch pricing round available quantity at child quantity precision and add the separately rounded child quantity only on a submitted bundle. Save child rates, signed changes and queues under [E-STK-LEDGER-307](/kb/rules/e-stk-ledger-3/#e-stk-ledger-307).

**Conditions**

- Only ordinary Outward pricing reached under [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-5/#e-stk-ledger-488) applies. Check batch deficits only when negative stock is disallowed. Exempt an outward Stock Reconciliation detail whose absolute count exactly matches the absolute shortage.

**Refused when**

- Reject a nonexempt negative batch balance and report batch, item, warehouse and negative quantity.

**Evidence** [stock_ledger.py L1797–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1812) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L840–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L840-L852) `SerialandBatchBundle.calculate_total_qty`; [serial_and_batch_bundle.py L867–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L939) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [serial_and_batch_bundle.py L941–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L941-L948) `SerialandBatchBundle.validate_negative_batch`; [serial_and_batch_bundle.py L950–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L950-L961) `SerialandBatchBundle.is_stock_reco_for_valuation_adjustment`; [serial_and_batch_bundle.py L964–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L986) `SerialandBatchBundle.get_sle_for_outward_transaction`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

---
