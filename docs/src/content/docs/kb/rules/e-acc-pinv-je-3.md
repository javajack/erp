---
title: "E-ACC-PINV-JE: rules 243 to 364"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 3 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-243"></a>

### E-ACC-PINV-JE-243 · Landed charges

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For perpetual stock-updating stock or assets look up landed costs by item code and row name. Skip entries with neither base nor account amount. Credit charge expense against item expense, preferring charge dimensions over row and then header for project. Apply custom dimension overrides. Use charge amount for transaction credit when charge currency matches invoice.

**Conditions**

- The item enters the stock branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Skip entries with neither base nor account amount.
- Use charge amount for transaction credit when charge currency matches invoice.

**Steps**

1. For perpetual stock-updating stock or assets look up landed costs by item code and row name.
2. Skip entries with neither base nor account amount.
3. Credit charge expense against item expense, preferring charge dimensions over row and then header for project.
4. Apply custom dimension overrides.
5. Use charge amount for transaction credit when charge currency matches invoice.

**Formula**

Otherwise transaction credit = round(`base_amount` / `conversion_rate`, `net_amount` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense separately | Landed expense | Base and account amounts from charge | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1242–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1246) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1346–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1346-L1375) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_return_with_lcv`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

---

<a id="e-acc-pinv-je-244"></a>

### E-ACC-PINV-JE-244 · Subcontract consumption

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For perpetual stock-updating stock or assets with nonzero supplied material cost credit supplier warehouse inventory against item expense. Use item center and row project before header. Skip zero cost.

**Conditions**

- The item enters the stock branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- For perpetual stock-updating stock or assets with nonzero supplied material cost credit supplier warehouse inventory against item expense.
- Use item center and row project before header.
- Skip zero cost.

**Steps**

1. For perpetual stock-updating stock or assets with nonzero supplied material cost credit supplier warehouse inventory against item expense.
2. Use item center and row project before header.
3. Skip zero cost.

**Refused when**

- Missing supplier inventory ledger requires assigning the warehouse account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense separately | Supplier warehouse | Base `rm_supp_cost` and transaction `net_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1242–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1246) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1377–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1377-L1402) `PurchaseInvoice.make_item_gl_entries`

---

<a id="e-acc-pinv-je-245"></a>

### E-ACC-PINV-JE-245 · Other item expense

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For qualifying rows outside perpetual stock update of stock or assets, choose deferred expense only if enabled and not returning. Otherwise use item expense. Run provisional reversal when enabled before excluding internal transfers from supplier-facing expense. Debit net values without adding discounts back, with item cost center and row project before header.

**Conditions**

- The item enters the other expense branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- For qualifying rows outside perpetual stock update of stock or assets, choose deferred expense only if enabled and not returning.
- Otherwise use item expense.
- Run provisional reversal when enabled before excluding internal transfers from supplier-facing expense.
- Debit net values without adding discounts back, with item cost center and row project before header.

**Steps**

1. For qualifying rows outside perpetual stock update of stock or assets, choose deferred expense only if enabled and not returning.
2. Otherwise use item expense.
3. Run provisional reversal when enabled before excluding internal transfers from supplier-facing expense.
4. Debit net values without adding discounts back, with item cost center and row project before header.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense or deferred account | Supplier separately | `base_net_amount` and `net_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1234–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1234-L1246) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1404–1436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1436) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_without_perpetual_inventory`, `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory_against_pr`, `TestPurchaseInvoice.test_gl_entries_for_non_stock_items_with_perpetual_inventory`, `TestPurchaseInvoice.test_deferred_expense_via_journal_entry`, `TestPurchaseInvoice.test_trx_currency_debit_credit_for_high_precision`

---

<a id="e-acc-pinv-je-246"></a>

### E-ACC-PINV-JE-246 · Receipt rate difference

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

On the noninternal expense path, post an exchange difference when incoming adjustment is off, the row names a receipt, perpetual inventory is on, the receipt has a nonzero exchange rate that differs from the invoice rate, the row net rate equals the receipt row net rate and the item is a stock item. The amount is quantity times net rate, multiplied by the receipt rate less the invoice rate. Debit the expense account and credit the company exchange gain or loss account, both with counterpart supplier, item cost center and item project or header project. Both rows are given the expense account currency. The account-currency amount of each is the base amount in company currency, or otherwise the base amount divided by the invoice conversion rate and rounded to two places.

**Conditions**

- The item enters the other expense branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Within ordinary noninternal expense posting require incoming adjustment disabled, linked receipt, perpetual inventory, stock item, nonzero differing receipt conversion rate and equal net rates.
- Debit expense and credit company exchange account with the signed difference.
- Pass expense currency to both rows and use item center and project with header project fallback.

**Steps**

1. Within ordinary noninternal expense posting require incoming adjustment disabled, linked receipt, perpetual inventory, stock item, nonzero differing receipt conversion rate and equal net rates.
2. Debit expense and credit company exchange account with the signed difference.
3. Pass expense currency to both rows and use item center and project with header project fallback.

**Settings**

- Company `exchange_gain_loss_account` supplies the credit.

**Refused when**

- An absent conversion rate prevents a foreign account posting.

**Edge cases**

- Equal conversion rates add no exchange posting.

**Formula**

Difference = qty × `net_rate` × (receipt `conversion_rate` − invoice `conversion_rate`). Foreign account amount = round(base / `conversion_rate`, 2).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense | Exchange gain or loss | Signed base difference | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1417–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1417-L1417) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1438–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1438-L1479) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1404–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1417) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L1744–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1744-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-247"></a>

### E-ACC-PINV-JE-247 · Valuation clearing

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

Independently for nonopening perpetual stock with item tax, receipt and eligible valuation heads check any receipt ledger row on those heads. Only when absent debit stock clearing against supplier at item tax precision and accumulate that rounded amount as negative expense. Use header cost center and item project before header. A fixed asset clearing lookup does not replace the posted account.

**Conditions**

- Independently for nonopening perpetual stock with item tax, receipt and eligible valuation heads check any receipt ledger row on those heads.
- Only when absent debit stock clearing against supplier at item tax precision and accumulate that rounded amount as negative expense.
- Use header cost center and item project before header.

**Steps**

1. Independently for nonopening perpetual stock with item tax, receipt and eligible valuation heads check any receipt ledger row on those heads.
2. Only when absent debit stock clearing against supplier at item tax precision and accumulate that rounded amount as negative expense.
3. Use header cost center and item project before header.
4. A fixed asset clearing lookup does not replace the posted account.

**Edge cases**

- The receipt ledger lookup does not filter cancelled rows, so a cancelled entry on those heads also suppresses the clearing debit.

**Formula**

Transaction debit = round(`item_tax_amount` / `conversion_rate`, item tax precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock clearing | Valuation tax offset separately | Rounded item tax | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1213–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1213-L1218) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1481–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1481-L1522) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory_against_pr`, `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-248"></a>

### E-ACC-PINV-JE-248 · Asset landed cost

`calculation` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For fixed assets with landed cost update both net and gross purchase amounts on assets matching invoice, item code and either this row name or empty invoice item. Skip all other assets.

**Conditions**

- For fixed assets with landed cost update both net and gross purchase amounts on assets matching invoice, item code and either this row name or empty invoice item.
- Skip all other assets.

**Steps**

1. For fixed assets with landed cost update both net and gross purchase amounts on assets matching invoice, item code and either this row name or empty invoice item.
2. Skip all other assets.

**Formula**

Purchase value = `valuation_rate` × (`conversion_factor` or one) × `asset_quantity`.

**Evidence** [purchase_invoice.py L1524–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1524-L1525) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1606–1627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1606-L1627) `PurchaseInvoice.update_net_purchase_amount_for_linked_assets`

---

<a id="e-acc-pinv-je-249"></a>

### E-ACC-PINV-JE-249 · Provisional evidence

`defaulting` · trigger `called-by:get_provisional_accounts` · applies to Purchase Invoice · confidence high

Initialize order reversals before checking for direct receipt links. For each linked receipt item retain quantity, rate, base rate and provisional expense account or company fallback. Flag only names appearing as detail on uncancelled ledger rows of linked receipts in the collected account set.

**Conditions**

- Initialize order reversals before checking for direct receipt links.
- For each linked receipt item retain quantity, rate, base rate and provisional expense account or company fallback.
- Flag only names appearing as detail on uncancelled ledger rows of linked receipts in the collected account set.

**Steps**

1. Initialize order reversals before checking for direct receipt links.
2. For each linked receipt item retain quantity, rate, base rate and provisional expense account or company fallback.
3. Flag only names appearing as detail on uncancelled ledger rows of linked receipts in the collected account set.

**Settings**

- Company `default_provisional_account` fills absent receipt accounts.

**Edge cases**

- The company default provisional account is required whenever any row links a receipt, even if every receipt row carries its own account.

**Evidence** [purchase_invoice.py L1527–1571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1571) `PurchaseInvoice.get_provisional_accounts`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`

---

<a id="e-acc-pinv-je-250"></a>

### E-ACC-PINV-JE-250 · Direct provision reversal

`posting` · trigger `called-by:make_provisional_gl_entry` · applies to Purchase Invoice · confidence high

For a linked receipt reverse only a detail flagged with a provisional entry. Use invoice date and detail, center and project. Negate provisional credit and receipt expense debit, reading expense currency from the invoice item before resolving receipt expense. Never try order allocation for a direct receipt. The append helper omits the currency argument from the map, so the selected accounts determine their currencies. Use header project when item project is empty. Negative value restores provisional credit and expense debit. 

**Conditions**

- Provision lookup and expense reversal are enabled as described in [E-ACC-PINV-JE-239](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-239) and [E-ACC-PINV-JE-245](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-245).
- For a linked receipt reverse only a detail flagged with a provisional entry.
- Negate provisional credit and receipt expense debit, reading expense currency from the invoice item before resolving receipt expense.

**Steps**

1. For a linked receipt reverse only a detail flagged with a provisional entry.
2. Use invoice date and detail, center and project.
3. Negate provisional credit and receipt expense debit, reading expense currency from the invoice item before resolving receipt expense.
4. Never try order allocation for a direct receipt.

**Porting notes**

- The expense account is replaced after resolving its currency. A port must distinguish the invoice currency lookup from the receipt account identity.

**Formula**

Value = minimum of item and receipt qty × receipt rate × receipt `conversion_rate`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Provisional for positive value, receipt expense for negative | Receipt expense for positive value, provisional for negative | Absolute signed receipt valuation in company currency | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1573–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1573-L1592) `PurchaseInvoice.make_provisional_gl_entry`; [purchase_receipt.py L2169–2215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2169-L2215) `post_provisional_gl_entry`; [purchase_invoice.py L1404–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1417) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1222–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1222-L1232) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [accounts_controller.py L1717–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1717) `AccountsController.get_gl_dict`; [accounts_controller.py L1742–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1742-L1745) `AccountsController.get_gl_dict`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`, `TestPurchaseInvoice.test_provisional_accounting_entry_for_over_billing`, `TestPurchaseInvoice.test_provisional_accounting_entry_for_partial_billing`, `TestPurchaseInvoice.test_provisional_accounting_entry_multi_currency`

---

<a id="e-acc-pinv-je-251"></a>

### E-ACC-PINV-JE-251 · Indirect provision reversal

`posting` · trigger `called-by:make_provisional_gl_entry` · applies to Purchase Invoice · confidence high

For a row with an order detail and no direct receipt, reverse the provision on the receipt rows of that order line. A nonnegative quantity consumes the rows forward and a negative quantity releases them in reverse order, giving negative slices. Consumption is scaled by posted open value over replayed open value. A release is scaled by posted reversal over replayed reversal, except that a return linked to an original invoice row with nonzero quantity uses that row's reversed amount times the returned fraction, capped at one, over the negated released value. Each ratio is zero when either operand rounds to nonpositive at nine places and is otherwise rounded to nine places. Slices whose product with the ratio rounds to zero at nine places are dropped; the surviving unrounded signed quantity is multiplied by receipt rate and receipt conversion rate. The negative of that value is posted as provisional account credit and receipt expense debit, so a positive value debits the provision and credits expense and a release restores the provision. Rows use invoice date, invoice row, item cost center and item project, and read the expense account from the receipt row.

**Conditions**

- Provision lookup and expense reversal are enabled as described in [E-ACC-PINV-JE-239](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-239) and [E-ACC-PINV-JE-245](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-245).
- The invoice item has an order detail without receipt detail, no direct receipt, and a matching receipt allocation.
- The scaled quantity remains nonzero when rounded to nine decimals.

**Edge cases**

- [E-ACC-PINV-JE-644](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-644) through [E-ACC-PINV-JE-648](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-648) specify selection and replay. [E-ACC-PINV-JE-252](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-252) specifies the factors.

**Formula**

Signed value = allocated quantity × factor × receipt rate × receipt conversion rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Provisional account for consumption, receipt expense for release | Receipt expense for consumption, provisional account for release | Absolute scaled quantity times receipt rate and receipt conversion rate in company currency | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1576–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1576-L1604) `PurchaseInvoice.make_provisional_gl_entry`; [purchase_receipt.py L2169–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2169-L2245) `<module>`; [purchase_invoice.py L1404–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1417) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1222–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1222-L1232) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [accounts_controller.py L1717–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1717) `AccountsController.get_gl_dict`; [accounts_controller.py L1742–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1742-L1745) `AccountsController.get_gl_dict`; [purchase_receipt.py L2248–2285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2248-L2285) `get_posted_to_replayed_factors`; [purchase_receipt.py L2480–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2480-L2507) `allocate_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-252"></a>

### E-ACC-PINV-JE-252 · Provision scaling

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice · confidence high

Per order detail value remaining positive quantities and kept less remaining quantities at receipt rate times conversion. For consumption divide booked less reversed by replayed open value. For release divide posted reversed by replayed reversal unless a linked original with quantity exists. Then divide original reversed value times the smaller of unity and negative return quantity over original quantity by negated allocated value.

**Conditions**

- Per order detail value remaining positive quantities and kept less remaining quantities at receipt rate times conversion.
- For release divide posted reversed by replayed reversal unless a linked original with quantity exists.
- Then divide original reversed value times the smaller of unity and negative return quantity over original quantity by negated allocated value.

**Steps**

1. Per order detail value remaining positive quantities and kept less remaining quantities at receipt rate times conversion.
2. For consumption divide booked less reversed by replayed open value.
3. For release divide posted reversed by replayed reversal unless a linked original with quantity exists.
4. Then divide original reversed value times the smaller of unity and negative return quantity over original quantity by negated allocated value.

**Formula**

Each ratio is zero if either operand at nine places is nonpositive, else the quotient rounded to nine places.

**Evidence** [purchase_invoice.py L1594–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1594-L1604) `PurchaseInvoice.make_provisional_gl_entry`; [purchase_receipt.py L2236–2285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2236-L2285) `<module>`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_clears_the_whole_open_provision`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-acc-pinv-je-253"></a>

### E-ACC-PINV-JE-253 · Rejected value

`posting` · trigger `called-by:make_rejected_warehouse_gl_entry` · applies to Purchase Invoice · confidence high

Require rejected warehouse, nonzero rejected quantity and nonzero stock difference there rounded at base net precision. Otherwise return zero without posting. Debit rejected inventory against item expense for internal transfers or supplier otherwise. Use item center and project before header project. Return the posted amount only for internal transfers and zero otherwise.

**Conditions**

- Require rejected warehouse, nonzero rejected quantity and nonzero stock difference there rounded at base net precision.
- Otherwise return zero without posting.
- Debit rejected inventory against item expense for internal transfers or supplier otherwise.
- Use item center and project before header project.
- Return the posted amount only for internal transfers and zero otherwise.

**Steps**

1. Require rejected warehouse, nonzero rejected quantity and nonzero stock difference there rounded at base net precision.
2. Otherwise return zero without posting.
3. Debit rejected inventory against item expense for internal transfers or supplier otherwise.
4. Use item center and project before header project.
5. Return the posted amount only for internal transfers and zero otherwise.

**Formula**

Transaction debit = round(`rejected_amount` / `conversion_rate`, `net_amount` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Rejected inventory | Transit or supplier separately | Rounded warehouse difference | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1629–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1629-L1669) `PurchaseInvoice.make_rejected_warehouse_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`, `TestPurchaseInvoice.test_internal_transfer_invoice_with_every_unit_rejected`, `TestPurchaseInvoice.test_stock_updating_invoice_rejects_every_unit_of_a_row`, `TestPurchaseInvoice.test_return_of_a_stock_updating_invoice_that_rejected_every_unit`, `TestPurchaseInvoice.test_return_of_an_unvalued_fully_rejected_invoice`, `TestPurchaseInvoice.test_return_without_a_reference_books_both_warehouses`

---

<a id="e-acc-pinv-je-254"></a>

### E-ACC-PINV-JE-254 · Transit sign

`calculation` · trigger `called-by:get_transit_stock_value` · applies to Purchase Invoice · confidence high

Only use a populated source on an internal transfer with rejected warehouse different from source. Missing stock difference or failing these conditions yields null. Preserve a numeric zero as available.

**Conditions**

- Only use a populated source on an internal transfer with rejected warehouse different from source.
- Missing stock difference or failing these conditions yields null.

**Steps**

1. Only use a populated source on an internal transfer with rejected warehouse different from source.
2. Missing stock difference or failing these conditions yields null.
3. Preserve a numeric zero as available.

**Edge cases**

- A zero source difference is available for the transit calculation.

**Formula**

Transit value = negative source warehouse stock difference.

**Evidence** [purchase_invoice.py L1671–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1671-L1683) `PurchaseInvoice.get_transit_stock_value`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_that_rejected_everything`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-255"></a>

### E-ACC-PINV-JE-255 · Variance priority

`defaulting` · trigger `called-by:get_stock_variance_account` · applies to Purchase Invoice · confidence high

For coded Standard Cost items request the purchase price variance account. Otherwise prefer company expense, then item expense on returns if present. Next use asset or stock received-but-unbilled according to fixed asset status and finally item expense. Company fallback lookups suppress validation. Resolve valuation method from item then company. For Standard Cost use the first populated purchase price variance account in company-specific item, group and brand defaults, then the company default.

**Conditions**

- Otherwise prefer company expense, then item expense on returns if present.

**Steps**

1. For coded Standard Cost items request the purchase price variance account.
2. Otherwise prefer company expense, then item expense on returns if present.
3. Next use asset or stock received-but-unbilled according to fixed asset status and finally item expense.
4. Company fallback lookups suppress validation.

**Settings**

- Company `default_expense_account` precedes `asset_received_but_not_billed` or `stock_received_but_not_billed`.

**Refused when**

- Missing Standard Cost variance configuration requires setting an item or company variance account.

**Evidence** [purchase_invoice.py L1685–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1685-L1711) `PurchaseInvoice.get_stock_variance_account`; [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L434) `get_variance_account`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Tests cited** `TestPurchaseInvoice.test_stock_adjustment_account_fallbacks_when_default_expense_account_unset`

---

<a id="e-acc-pinv-je-256"></a>

### E-ACC-PINV-JE-256 · Expected warehouse debit

`calculation` · trigger `called-by:make_stock_adjustment_entry` · applies to Purchase Invoice · confidence high

Round quantity times conversion factor at stock quantity precision before multiplying by valuation rate. Round result at base net precision. When transit value exists replace this calculation using separately rounded transit and rejected values, adding landed cost before final rounding.

**Conditions**

- The warehouse adjustment is requested under [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Round quantity times conversion factor at stock quantity precision before multiplying by valuation rate.
- When transit value exists replace this calculation using separately rounded transit and rejected values, adding landed cost before final rounding.

**Steps**

1. Round quantity times conversion factor at stock quantity precision before multiplying by valuation rate.
2. Round result at base net precision.
3. When transit value exists replace this calculation using separately rounded transit and rejected values, adding landed cost before final rounding.

**Formula**

Transfer debit = round(round(transit value) − round(rejected value) + `landed_cost_voucher_amount`), all at base net precision.

**Evidence** [purchase_invoice.py L1713–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1731) `PurchaseInvoice.make_stock_adjustment_entry`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestPurchaseInvoice.test_invoice_qty_below_stock_qty_precision_is_valued`, `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-257"></a>

### E-ACC-PINV-JE-257 · Return variance

`posting` · trigger `called-by:make_stock_adjustment_entry` · applies to Purchase Invoice · confidence high

When there is no transit value and a stock-updating return comes from an internal supplier or names no original, the warehouse debit becomes the rounded ledger value of the accepted warehouse. Expected value is base net plus item tax plus landed cost. When a sales incoming rate exists, base net is replaced by the accepted and rejected transit amounts, each the separately rounded stock quantity times incoming rate divided by conversion factor. Compare the expected value with the accepted value plus the separately rounded rejected value, both at base net precision. Only when they differ, append one signed variance debit of the expected value less the combined ledger value on the variance account. Its counterpart field names the item expense account, but this step adds no credit row; the warehouse entry that follows may itself debit item expense. The transaction debit is the gap divided by the invoice conversion rate without rounding. Use the supplied account currency, item cost center and item project or header project.

**Conditions**

- The warehouse adjustment is requested under [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- With no transit value, stock update and a return from internal supplier or without original, replace warehouse debit with rounded accepted ledger value.
- When sales incoming rate exists substitute accepted and rejected transit amounts for base net, each rounded stock quantity times incoming rate divided by conversion factor.
- Only on rounded mismatch debit variance for the unrounded expected less combined actual value.

**Steps**

1. With no transit value, stock update and a return from internal supplier or without original, replace warehouse debit with rounded accepted ledger value.
2. Compare accepted plus separately rounded rejected value against base net plus item tax and landed cost at base net precision.
3. When sales incoming rate exists substitute accepted and rejected transit amounts for base net, each rounded stock quantity times incoming rate divided by conversion factor.
4. Only on rounded mismatch debit variance for the unrounded expected less combined actual value.

**Formula**

Stock quantity for each portion = round(qty × `conversion_factor`, `stock_qty` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock variance account, signed | No separate credit in this step | Expected value less accepted and rejected ledger value in company currency | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1713–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1714) `PurchaseInvoice.make_stock_adjustment_entry`; [purchase_invoice.py L1733–1774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1733-L1774) `PurchaseInvoice.make_stock_adjustment_entry`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [purchase_invoice.py L1242–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1251) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1713–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1718) `PurchaseInvoice.make_stock_adjustment_entry`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_for_standalone_debit_note`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_that_rejected_everything`, `TestPurchaseInvoice.test_return_without_a_reference_books_both_warehouses`

**Audit** round 1: inaccurate

---

<a id="e-acc-pinv-je-258"></a>

### E-ACC-PINV-JE-258 · Ordinary variance

`posting` · trigger `called-by:make_stock_adjustment_entry` · applies to Purchase Invoice · confidence high

Outside the special return branch require stock update and either available transit or truthy destination ledger value. If expected debit differs from rounded destination value debit variance against expense and replace warehouse debit with actual destination value. Otherwise retain the computed debit. Use row center, row project before header and supplied account currency. Append just one signed variance debit here. Item expense is its `against` reference. The separate warehouse entry can debit item expense. Divide the gap by invoice conversion rate without explicit rounding for the transaction debit. Pass the supplied account currency, item center and item project or header project.

**Conditions**

- The warehouse adjustment is requested under [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Outside the special return branch require stock update and either available transit or truthy destination ledger value.
- If expected debit differs from rounded destination value debit variance against expense and replace warehouse debit with actual destination value.
- Otherwise retain the computed debit.
- Use row center, row project before header and supplied account currency.

**Steps**

1. Outside the special return branch require stock update and either available transit or truthy destination ledger value.
2. If expected debit differs from rounded destination value debit variance against expense and replace warehouse debit with actual destination value.
3. Otherwise retain the computed debit.
4. Use row center, row project before header and supplied account currency.

**Formula**

`stock_adjustment_amt` = `warehouse_debit_amount` − rounded destination value.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock variance, signed | No separate credit in this step | Signed base gap and transaction quotient at invoice conversion rate | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1776–1804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1776-L1804) `PurchaseInvoice.make_stock_adjustment_entry`; [purchase_invoice.py L1242–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1251) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1713–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1718) `PurchaseInvoice.make_stock_adjustment_entry`

**Tests cited** `TestPurchaseInvoice.test_stock_adjustment_account_fallbacks_when_default_expense_account_unset`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`

---

<a id="e-acc-pinv-je-259"></a>

### E-ACC-PINV-JE-259 · Total taxes

`posting` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

Use post-discount amounts. For Total or Valuation and Total with nonzero base, debit additions and credit other charges on the tax head against supplier with tax center. Use base amount for company-currency accounts and transaction amount otherwise.

**Conditions**

- For Total or Valuation and Total with nonzero base, debit additions and credit other charges on the tax head against supplier with tax center.
- Use base amount for company-currency accounts and transaction amount otherwise.

**Steps**

1. Use post-discount amounts.
2. For Total or Valuation and Total with nonzero base, debit additions and credit other charges on the tax head against supplier with tax center.
3. Use base amount for company-currency accounts and transaction amount otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Add tax | Other tax | Post-discount base and transaction amounts | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1806–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1806-L1836) `PurchaseInvoice.make_tax_gl_entries`; [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_apply_discount_on_grand_total`, `TestPurchaseInvoice.test_apply_discount_on_grand_total_with_previous_row_total_tax`

---

<a id="e-acc-pinv-je-260"></a>

### E-ACC-PINV-JE-260 · Valuation tax map

`validation` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

Only for nonopening noninternal documents collect Valuation or Valuation and Total rows with nonzero base by tax row name. Store capitalized amount or zero. Perpetual inventory additionally requires a tax cost center.

**Conditions**

- Only for nonopening noninternal documents collect Valuation or Valuation and Total rows with nonzero base by tax row name.

**Refused when**

- A missing center in perpetual accounting identifies the valuation row and category requiring one.

**Evidence** [purchase_invoice.py L1837–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1837-L1850) `PurchaseInvoice.make_tax_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-261"></a>

### E-ACC-PINV-JE-261 · Capitalizable share

`calculation` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

For valuation or combined categories start from nonzero discounted base negated for deductions. For item quantity charges or previous amount or total charges with `allocate_by_item_wise_tax` use the stock and asset subset of item-wise amounts by tax index or saved tax and item links. For Actual without `allocate_full_amount_to_stock_items` spread across coded items and keep only stock and asset shares. Otherwise keep full signed charge.

**Conditions**

- For item quantity charges or previous amount or total charges with `allocate_by_item_wise_tax` use the stock and asset subset of item-wise amounts by tax index or saved tax and item links.
- For Actual without `allocate_full_amount_to_stock_items` spread across coded items and keep only stock and asset shares.
- Otherwise keep full signed charge.

**Steps**

1. For valuation or combined categories start from nonzero discounted base negated for deductions.
2. For item quantity charges or previous amount or total charges with `allocate_by_item_wise_tax` use the stock and asset subset of item-wise amounts by tax index or saved tax and item links.
3. For Actual without `allocate_full_amount_to_stock_items` spread across coded items and keep only stock and asset shares.
4. Otherwise keep full signed charge.

**Formula**

Capitalized value = sum of qualifying shares when apportioned, else signed base charge.

**Evidence** [purchase_invoice.py L1810–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1810-L1812) `PurchaseInvoice.make_tax_gl_entries`; [buying_controller.py L1176–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1208) `BuyingController.get_capitalized_valuation_tax`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---

<a id="e-acc-pinv-je-262"></a>

### E-ACC-PINV-JE-262 · Valuation allocation residue

`calculation` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

For spread charges weight coded rows by base net, falling back to invoice quantities if net sums to zero. Skip zero charge, no items or zero fallback sum. For nonzero weights round each share at row tax precision and give the final participating row the rounded residual.

**Conditions**

- For spread charges weight coded rows by base net, falling back to invoice quantities if net sums to zero.
- Skip zero charge, no items or zero fallback sum.

**Steps**

1. For spread charges weight coded rows by base net, falling back to invoice quantities if net sums to zero.
2. Skip zero charge, no items or zero fallback sum.
3. For nonzero weights round each share at row tax precision and give the final participating row the rounded residual.

**Formula**

Share = total charge × row basis / total basis.

**Evidence** [purchase_invoice.py L1812–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1812-L1812) `PurchaseInvoice.make_tax_gl_entries`; [buying_controller.py L1121–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1154) `<module>`; [buying_controller.py L1198–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1198-L1204) `BuyingController.get_capitalized_valuation_tax`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---

<a id="e-acc-pinv-je-263"></a>

### E-ACC-PINV-JE-263 · Valuation offset

`posting` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

On nonopenings with accumulated negative expense and a valuation map, credit only nonzero mapped taxes in table order. Use the remaining amount when the one-based participating counter equals full map size, otherwise allocate proportionally and subtract from remainder. Convert by division at invoice item tax precision. Zero entries count toward size even though skipped.

**Conditions**

- The valuation map is populated under [E-ACC-PINV-JE-260](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-260).
- On nonopenings with accumulated negative expense and a valuation map, credit only nonzero mapped taxes in table order.
- Use the remaining amount when the one-based participating counter equals full map size, otherwise allocate proportionally and subtract from remainder.

**Steps**

1. On nonopenings with accumulated negative expense and a valuation map, credit only nonzero mapped taxes in table order.
2. Use the remaining amount when the one-based participating counter equals full map size, otherwise allocate proportionally and subtract from remainder.
3. Convert by division at invoice item tax precision.
4. Zero entries count toward size even though skipped.

**Edge cases**

- A zero signed sum with nonzero components risks division by zero.
- Skipped zero-value entries can prevent the last participating row from receiving the remainder.

**Porting notes**

- The loop advances only on nonzero values, while its last-row test counts the entire map.

**Formula**

Share = `negative_expense_to_be_booked` × row value / sum of map values.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Clearing separately | Tax account at tax cost center | Allocated base and converted transaction amount | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1852–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1852-L1886) `PurchaseInvoice.make_tax_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---

<a id="e-acc-pinv-je-264"></a>

### E-ACC-PINV-JE-264 · Stock capitalization offset

`posting` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

With perpetual inventory, stock update and valuation map, separately credit each tax head for its nonzero capitalized value against supplier using tax center. Omit zero shares.

**Conditions**

- The valuation map is populated under [E-ACC-PINV-JE-260](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-260).
- With perpetual inventory, stock update and valuation map, separately credit each tax head for its nonzero capitalized value against supplier using tax center.

**Steps**

1. With perpetual inventory, stock update and valuation map, separately credit each tax head for its nonzero capitalized value against supplier using tax center.
2. Omit zero shares.

**Formula**

Transaction credit = mapped value / `conversion_rate` rounded at `item_tax_amount` precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock separately | Valuation tax | Mapped signed amount | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1888–1906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1888-L1906) `PurchaseInvoice.make_tax_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`, `TestPurchaseInvoice.test_purchase_invoice_update_stock_gl_entry_with_perpetual_inventory`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-265"></a>

### E-ACC-PINV-JE-265 · Internal tax offset

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

For internal transfers with nonzero base tax total credit the unrealized profit or loss account against supplier at header cost center. The base credit and transaction credit both receive the transaction tax total while account credit receives the base tax total.

**Conditions**

- For internal transfers with nonzero base tax total credit the unrealized profit or loss account against supplier at header cost center.
- The base credit and transaction credit both receive the transaction tax total while account credit receives the base tax total.

**Steps**

1. For internal transfers with nonzero base tax total credit the unrealized profit or loss account against supplier at header cost center.
2. The base credit and transaction credit both receive the transaction tax total while account credit receives the base tax total.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Tax separately | Unrealized profit or loss | `total_taxes_and_charges` and `base_total_taxes_and_charges` as described | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1908–1924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1908-L1924) `PurchaseInvoice.make_internal_transfer_gl_entries`

---

<a id="e-acc-pinv-je-266"></a>

### E-ACC-PINV-JE-266 · Withholding split

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Only with `apply_tds` enabled, for every tax marked as withholding with nonzero `tax_amount` add one normal supplier credit for post-discount values and one equal negative supplier credit against the tax head. Give the negative leg a deduction remark and exclude it from merging.

**Conditions**

- Only with `apply_tds` enabled, for every tax marked as withholding with nonzero `tax_amount` add one normal supplier credit for post-discount values and one equal negative supplier credit against the tax head.
- Give the negative leg a deduction remark and exclude it from merging.

**Steps**

1. Only with `apply_tds` enabled, for every tax marked as withholding with nonzero `tax_amount` add one normal supplier credit for post-discount values and one equal negative supplier credit against the tax head.
2. Give the negative leg a deduction remark and exclude it from merging.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier via negative credit | Supplier | Opposite discounted base and transaction values | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1926–1949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1926-L1949) `PurchaseInvoice.make_gl_entries_for_tax_withholding`

**Tests cited** `TestPurchaseInvoice.test_purchase_gl_with_tax_withholding_tax`

---

<a id="e-acc-pinv-je-267"></a>

### E-ACC-PINV-JE-267 · Immediate payment

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Require paid flag, bank or cash ledger and nonzero payment. Debit supplier payable against cash and credit cash against supplier. Reference original for linked returns unless updating own outstanding, otherwise self. Use header center and supplier-side project. Each account uses base paid for company currency or payment amount otherwise.

**Conditions**

- Require paid flag, bank or cash ledger and nonzero payment.
- Reference original for linked returns unless updating own outstanding, otherwise self.
- Each account uses base paid for company currency or payment amount otherwise.

**Steps**

1. Require paid flag, bank or cash ledger and nonzero payment.
2. Debit supplier payable against cash and credit cash against supplier.
3. Reference original for linked returns unless updating own outstanding, otherwise self.
4. Use header center and supplier-side project.
5. Each account uses base paid for company currency or payment amount otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Cash or bank | `base_paid_amount` in base and `paid_amount` in transaction | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1951–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1951-L1996) `PurchaseInvoice.make_payment_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_for_is_paid_and_update_stock_gl_entry_with_perpetual_inventory`

---

<a id="e-acc-pinv-je-268"></a>

### E-ACC-PINV-JE-268 · Write-off pair

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Require account and nonzero write-off. Debit supplier payable with header cost center and project against the original for linked returns or self otherwise. Credit write-off ledger with header center before write-off center. Use base amount for company-currency accounts and transaction amount otherwise.

**Conditions**

- Require account and nonzero write-off.
- Debit supplier payable with header cost center and project against the original for linked returns or self otherwise.
- Credit write-off ledger with header center before write-off center.
- Use base amount for company-currency accounts and transaction amount otherwise.

**Steps**

1. Require account and nonzero write-off.
2. Debit supplier payable with header cost center and project against the original for linked returns or self otherwise.
3. Credit write-off ledger with header center before write-off center.
4. Use base amount for company-currency accounts and transaction amount otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1998–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1998-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-269"></a>

### E-ACC-PINV-JE-269 · Precision residual

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Resolve company round-off or fallback default expense and round-off center even before checking loss. Unless company center is forced prefer persisted invoice center and use document center before resolved fallback for posting. Credit round-off against supplier only for nonzero signed loss.

**Conditions**

- Resolve company round-off or fallback default expense and round-off center even before checking loss.
- Unless company center is forced prefer persisted invoice center and use document center before resolved fallback for posting.
- Credit round-off against supplier only for nonzero signed loss.

**Steps**

1. Resolve company round-off or fallback default expense and round-off center even before checking loss.
2. Unless company center is forced prefer persisted invoice center and use document center before resolved fallback for posting.
3. Credit round-off against supplier only for nonzero signed loss.

**Settings**

- Company `round_off_account` falls back to `default_expense_account` and `round_off_cost_center` supplies the default center.

**Refused when**

- No account after fallback requires a company round-off account.
- Missing resolved center requires a company round-off center.

**Edge cases**

- Missing configuration can fail before the loss is tested for zero.

**Formula**

Loss = `base_net_total` − round(`net_total` × `conversion_rate`, `net_total` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Net items separately | Round-off | Signed base precision loss | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1116–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1116-L1116) `PurchaseInvoice.get_gl_entries`; [accounts_controller.py L2086–2115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2115) `AccountsController.make_precision_loss_gl_entry`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`

**Tests cited** `TestPurchaseInvoice.test_trx_currency_debit_credit_for_high_precision`

---

<a id="e-acc-pinv-je-270"></a>

### E-ACC-PINV-JE-270 · Rounding adjustment

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Skip internal transfers and any zero adjustment in either currency. Use resolved round-off account except openings require the special opening account. Debit signed base, transaction adjustment at field precision and account amount in base for local currency or transaction otherwise. Use resolved center when company choice forced else invoice center before resolved center.

**Conditions**

- Skip internal transfers and any zero adjustment in either currency.
- Use resolved round-off account except openings require the special opening account.
- Debit signed base, transaction adjustment at field precision and account amount in base for local currency or transaction otherwise.
- Use resolved center when company choice forced else invoice center before resolved center.

**Steps**

1. Skip internal transfers and any zero adjustment in either currency.
2. Use resolved round-off account except openings require the special opening account.
3. Debit signed base, transaction adjustment at field precision and account amount in base for local currency or transaction otherwise.
4. Use resolved center when company choice forced else invoice center before resolved center.

**Settings**

- `use_company_roundoff_cost_center` forces the resolved company center.

**Refused when**

- An opening without opening round-off ledger requires configuring one or disabling rounded total.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Round-off | Supplier separately | Signed rounding adjustments | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L2043–2092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2043-L2092) `PurchaseInvoice.make_gle_for_rounding_adjustment`

**Tests cited** `TestPurchaseInvoice.test_opening_invoice_rounding_adjustment_validation`, `TestPurchaseInvoice.test_rounding_adjustment_in_foreign_currency`, `TestPurchaseInvoice.test_ledger_entries_of_opening_invoice_with_rounding_adjustment`

---

<a id="e-acc-pinv-je-271"></a>

### E-ACC-PINV-JE-271 · Multi-invoice payment guard

`validation` · trigger `on_cancel` · applies to Purchase Invoice · confidence high

When automatic unlinking is enabled look for submitted payments with negative allocation by reference name, using the original for linked returns or current name otherwise. Only payments with multiple references block cancellation.

**Conditions**

- When automatic unlinking is enabled look for submitted payments with negative allocation by reference name, using the original for linked returns or current name otherwise.
- Only payments with multiple references block cancellation.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` enables the check.

**Refused when**

- Such payments must be cancelled and amended to release allocations first.

**Evidence** [purchase_invoice.py L2094–2095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2095) `PurchaseInvoice.on_cancel`; [sales_invoice.py L3910–3951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3910-L3951) `check_if_return_invoice_linked_with_payment_entry`

**Tests cited** `TestPurchaseInvoice.test_payment_entry_unlink_against_purchase_invoice`

---

<a id="e-acc-pinv-je-272"></a>

### E-ACC-PINV-JE-272 · Restore receipt state

`state` · trigger `on_cancel` · applies to Purchase Invoice · confidence high

For internal supplier returns revalidate transfer quantity before parent and withholding cancellation. Check held or closed orders for nonreturns excluding receipt-linked rows. Returns without order billing clear billing configuration. Rebuild trackers, update previous statuses, refresh zero-value receipt and order billing only for nonreturns and refresh receipt billing. With stock update reverse stock, delete generated batches and refresh consumption for legacy subcontracting. Cancellation quantity checking uses the original invoice’s intercompany reference and excludes the cancelled document’s own items. The nonreturn parent also refreshes last rates and handles assets under [E-ACC-PINV-JE-757](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-757) through [E-ACC-PINV-JE-759](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-759).

**Conditions**

- For internal supplier returns revalidate transfer quantity before parent and withholding cancellation.
- Returns without order billing clear billing configuration.
- Rebuild trackers, update previous statuses, refresh zero-value receipt and order billing only for nonreturns and refresh receipt billing.
- With stock update reverse stock, delete generated batches and refresh consumption for legacy subcontracting.

**Steps**

1. For internal supplier returns revalidate transfer quantity before parent and withholding cancellation.
2. Check held or closed orders for nonreturns excluding receipt-linked rows.
3. Returns without order billing clear billing configuration.
4. Rebuild trackers, update previous statuses, refresh zero-value receipt and order billing only for nonreturns and refresh receipt billing.
5. With stock update reverse stock, delete generated batches and refresh consumption for legacy subcontracting.

**Evidence** [purchase_invoice.py L2096–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2096-L2125) `PurchaseInvoice.on_cancel`; [buying_controller.py L1848–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1848-L1854) `BuyingController.check_purchase_order_on_hold_or_close`; [stock_controller.py L2270–2320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2270-L2320) `StockController`; [stock_controller.py L2373–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2373-L2397) `StockController.get_item_wise_inter_received_qty`

**Tests cited** `TestPurchaseInvoice.test_update_stock_and_purchase_return`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_that_rejected_everything`

---

<a id="e-acc-pinv-je-273"></a>

### E-ACC-PINV-JE-273 · Final cancellation

`state` · trigger `on_cancel` · applies to Purchase Invoice · confidence high

Cancel accounting then repost future stock and accounting only for stock updates. Refresh distinct item projects in per-transaction mode, persist Cancelled and unlink intercompany invoice. Exclude general, stock and payment ledgers, valuation and payment or accounting reposts and items, unreconciliation and entries, serial bundles, quality inspections and withholding entries from linked checks. Refresh original status for linked returns.

**Conditions**

- Cancel accounting then repost future stock and accounting only for stock updates.

**Steps**

1. Cancel accounting then repost future stock and accounting only for stock updates.
2. Refresh distinct item projects in per-transaction mode, persist Cancelled and unlink intercompany invoice.
3. Exclude general, stock and payment ledgers, valuation and payment or accounting reposts and items, unreconciliation and entries, serial bundles, quality inspections and withholding entries from linked checks.
4. Refresh original status for linked returns.

**Settings**

- Buying Settings `project_update_frequency` equal to Each Transaction triggers project refresh.

**Evidence** [purchase_invoice.py L2127–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2127-L2154) `PurchaseInvoice.on_cancel`; [purchase_invoice.py L2156–2157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2156-L2157) `PurchaseInvoice.update_project`

**Tests cited** `TestPurchaseInvoice.test_total_purchase_cost_for_project`, `TestPurchaseInvoice.test_purchase_invoice_cancellation_post_account_freezing_date`, `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`

---

<a id="e-acc-pinv-je-274"></a>

### E-ACC-PINV-JE-274 · Supplier bill uniqueness

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For nonreturns with bill number and uniqueness enabled derive fiscal year from posting date and company. Search other invoices with same bill number and supplier, status below cancelled and posting within inclusive year. The query has no company predicate. The setting defaults off. Fiscal selection can fail before the search under [E-ACC-PINV-JE-712](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-712). The duplicate search specifies neither ordering nor limit.

**Conditions**

- For nonreturns with bill number and uniqueness enabled derive fiscal year from posting date and company.
- Search other invoices with same bill number and supplier, status below cancelled and posting within inclusive year.

**Settings**

- Accounts Settings `check_supplier_invoice_uniqueness` enables the search.

**Refused when**

- A match blocks reuse and links the first matching purchase invoice.

**Edge cases**

- An otherwise matching invoice in another company can satisfy the duplicate search.

**Porting notes**

- A search followed by save is vulnerable to concurrent duplicate bills. The date window is company-derived but the search is not company-scoped.

**Evidence** [purchase_invoice.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L306-L309) `PurchaseInvoice.validate`; [purchase_invoice.py L2159–2188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2159-L2188) `PurchaseInvoice.validate_supplier_invoice`; [accounts_settings.json L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L140-L144) `<module>`

---

<a id="e-acc-pinv-je-275"></a>

### E-ACC-PINV-JE-275 · Refresh receipt billing

`state` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

Skip returns without `update_billed_amount_in_purchase_receipt`. Persist direct billed amounts as sums of submitted invoice amounts including only billing-enabled returns. For lines without receipt detail update by order detail. Recompute each affected receipt percentage once with incoming adjustment preference. When adjusting also refresh other order receipts, then invoke returned receipt landed-cost refresh. Propagate `update_modified`, true by default.

**Conditions**

- Skip returns without `update_billed_amount_in_purchase_receipt`.
- Persist direct billed amounts as sums of submitted invoice amounts including only billing-enabled returns.
- For lines without receipt detail update by order detail.
- Recompute each affected receipt percentage once with incoming adjustment preference.
- When adjusting also refresh other order receipts, then invoke returned receipt landed-cost refresh.
- Propagate `update_modified`, true by default.

**Steps**

1. Skip returns without `update_billed_amount_in_purchase_receipt`.
2. Persist direct billed amounts as sums of submitted invoice amounts including only billing-enabled returns.
3. For lines without receipt detail update by order detail.
4. Recompute each affected receipt percentage once with incoming adjustment preference.
5. When adjusting also refresh other order receipts, then invoke returned receipt landed-cost refresh.
6. Propagate `update_modified`, true by default.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` enables incoming adjustments.

**Evidence** [purchase_invoice.py L2190–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2190-L2235) `PurchaseInvoice.update_billing_status_in_pr`; [purchase_receipt.py L1362–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1362-L1383) `get_billed_amount_against_pr`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`

**Tests cited** `TestPurchaseInvoice.test_adjust_incoming_rate`, `TestPurchaseInvoice.test_adjust_incoming_rate_for_rejected_item`, `TestPurchaseInvoice.test_adjust_incoming_rate_keeps_discounted_pr_value`, `TestPurchaseInvoice.test_adjust_incoming_rate_from_pi_with_multi_currency`, `TestPurchaseInvoice.test_adjust_incoming_rate_from_pi_with_multi_currency_and_partial_billing`, `TestPurchaseInvoice.test_pr_status_rate_adjusted_from_pi`

---

<a id="e-acc-pinv-je-276"></a>

### E-ACC-PINV-JE-276 · Sibling receipts

`state` · trigger `called-by:update_billing_status_in_pr` · applies to Purchase Invoice · confidence high

When incoming adjustment is enabled gather all unique order detail links. For receipts on those lines excluding already updated parents refresh billing percentage with modification flag but omit explicit adjustment flag. Skip without order details.

**Conditions**

- When incoming adjustment is enabled gather all unique order detail links.
- For receipts on those lines excluding already updated parents refresh billing percentage with modification flag but omit explicit adjustment flag.
- Skip without order details.

**Steps**

1. When incoming adjustment is enabled gather all unique order detail links.
2. For receipts on those lines excluding already updated parents refresh billing percentage with modification flag but omit explicit adjustment flag.
3. Skip without order details.

**Evidence** [purchase_invoice.py L2232–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2232-L2235) `PurchaseInvoice.update_billing_status_in_pr`; [purchase_invoice.py L2237–2248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2237-L2248) `PurchaseInvoice.update_billing_status_in_receipts_on_po_lines`

**Tests cited** `TestPurchaseInvoice.test_pr_status_rate_adjusted_from_pi`

---

<a id="e-acc-pinv-je-277"></a>

### E-ACC-PINV-JE-277 · Receipt billing basis

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Check ordinary invoices, returns enabling receipt billing and any return with a referenced receipt detail having negative received quantity. Otherwise skip. Normally compare amount. With invoice-rate landed costing compare quantity against receipt quantity or received quantity if billing rejects.

**Conditions**

- Check ordinary invoices, returns enabling receipt billing and any return with a referenced receipt detail having negative received quantity.
- Otherwise skip.
- With invoice-rate landed costing compare quantity against receipt quantity or received quantity if billing rejects.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` selects quantity and `bill_for_rejected_quantity_in_purchase_invoice` includes rejects.

**Evidence** [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [purchase_invoice.py L2250–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2250-L2256) `PurchaseInvoice.counts_as_receipt_billing`; [purchase_invoice.py L2258–2267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2258-L2267) `PurchaseInvoice.has_purchase_return_reference`

**Tests cited** `TestPurchaseInvoice.test_pr_pi_over_billing`, `TestPurchaseInvoice.test_receipt_over_billing_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseInvoice.test_qty_over_billing_counts_billed_rejected_qty`, `TestPurchaseInvoice.test_non_updating_debit_note_gives_no_qty_billing_room`, `TestPurchaseInvoice.test_non_updating_debit_note_capped_by_purchase_return`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-278"></a>

### E-ACC-PINV-JE-278 · Prior receipt usage

`calculation` · trigger `called-by:validate_multiple_billing` · applies to Purchase Invoice · confidence high

Unless the debit note references a receipt detail with negative received quantity, leave out returns that do not update receipt billing. Amount mode sums the field over other submitted invoice items by selected receipt detail. Quantity mode sums submitted rows and has no current-parent exclusion; it keeps non-stock-updating returns linked to an original invoice item apart. Only for details whose negated linked return quantity has a nonzero sum, subtract the smaller of that sum and the unused physical returns under [E-ACC-PINV-JE-279](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-279), then set a result that rounds to zero at nine places to zero. All other quantity sums are left exactly as summed.

**Conditions**

- Only selected submitted details count.
- A purchase-return reference lifts the return billing filter.
- Only a nonzero linked net triggers the cap and residue check.

**Edge cases**

- The quantity query omits the current-parent exclusion used for amounts.

**Formula**

For nonzero linked net, billed quantity = other quantity − minimum of linked net and unused physical returns. Otherwise retain the other quantity.

**Evidence** [purchase_invoice.py L2269–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2269-L2278) `PurchaseInvoice.get_already_billed_amount`; [accounts_controller.py L2729–2753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2753) `AccountsController.get_already_billed_amount`; [purchase_receipt.py L1641–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1641-L1693) `<module>`; [purchase_invoice.py L2258–2267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2258-L2267) `PurchaseInvoice.has_purchase_return_reference`; [purchase_receipt.py L1696–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1696-L1728) `get_returned_qty_left_for_invoice_debit_notes`; [purchase_receipt.py L1831–1857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1831-L1857) `get_returned_qty_of_rows`

**Tests cited** `TestPurchaseInvoice.test_non_updating_debit_note_gives_no_qty_billing_room`, `TestPurchaseInvoice.test_non_updating_debit_note_capped_by_purchase_return`, `TestPurchaseInvoice.test_rate_only_debit_note_gives_no_qty_billing_room`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-279"></a>

### E-ACC-PINV-JE-279 · Physical return capacity

`calculation` · trigger `called-by:get_already_billed_amount` · applies to Purchase Invoice · confidence high

For each original receipt line sum submitted return movements excluding returns from rejected warehouse. Subtract submitted invoice quantities linked directly to those return lines. Normalize both sums from stock units to original receipt unit and floor remaining capacity at zero.

**Conditions**

- For each original receipt line sum submitted return movements excluding returns from rejected warehouse.

**Steps**

1. For each original receipt line sum submitted return movements excluding returns from rejected warehouse.
2. Subtract submitted invoice quantities linked directly to those return lines.
3. Normalize both sums from stock units to original receipt unit and floor remaining capacity at zero.

**Formula**

Each sum = sum of absolute qty × respective `conversion_factor` divided by original `conversion_factor`.

**Evidence** [purchase_invoice.py L2277–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2277-L2278) `PurchaseInvoice.get_already_billed_amount`; [purchase_receipt.py L1696–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1696-L1728) `get_returned_qty_left_for_invoice_debit_notes`; [purchase_receipt.py L1831–1858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1831-L1858) `get_returned_qty_of_rows`

**Tests cited** `TestPurchaseInvoice.test_non_updating_debit_note_capped_by_purchase_return`, `TestPurchaseInvoice.test_receipt_is_net_of_debit_notes_at_a_fractional_conversion_factor`

---

<a id="e-acc-pinv-je-280"></a>

### E-ACC-PINV-JE-280 · Billing aggregation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For each linked receipt detail round reference and current values at invoice basis precision. Skip zero reference, warning only for nonzero current value. Sum current values per detail and add prior usage once at the same precision. Skip absent references.

**Conditions**

- For each linked receipt detail round reference and current values at invoice basis precision.
- Skip zero reference, warning only for nonzero current value.
- Skip absent references.

**Steps**

1. For each linked receipt detail round reference and current values at invoice basis precision.
2. Skip zero reference, warning only for nonzero current value.
3. Sum current values per detail and add prior usage once at the same precision.
4. Skip absent references.

**Edge cases**

- A nonzero bill against a zero reference warns but skips the calculation.

**Formula**

Billed = sum of rounded current values + rounded prior billed value.

**Evidence** [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [accounts_controller.py L2676–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2676-L2727) `AccountsController.get_reference_wise_billed_amt`

**Tests cited** `TestPurchaseInvoice.test_pr_pi_over_billing`, `TestPurchaseInvoice.test_pr_pi_billing_exactly_the_over_billing_allowance`

---

<a id="e-acc-pinv-je-281"></a>

### E-ACC-PINV-JE-281 · Overbilling tolerance

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use item overbilling percentage or global fallback even for quantity checks. If billed and maximum are both negative compare magnitudes. Without bypass role flag excess strictly above one basis precision unit unless amount-based rejected billing is enabled. With role warn only when summed signed excess exceeds 0.1.

**Conditions**

- If billed and maximum are both negative compare magnitudes.
- Without bypass role flag excess strictly above one basis precision unit unless amount-based rejected billing is enabled.
- With role warn only when summed signed excess exceeds 0.1.

**Settings**

- Accounts Settings `over_billing_allowance` supplies missing or zero item allowance and `role_allowed_to_over_bill` grants bypass.
- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` exempts amount comparisons.

**Refused when**

- Flagged rows cause a combined overbilling error identifying excess above permissible billing.

**Formula**

Maximum = reference × (100 + allowance) / 100. Tolerance = 1 / 10 raised to basis precision.

**Evidence** [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [accounts_controller.py L2605–2664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2664) `<module>`; [status_updater.py L943–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L943-L965) `get_allowance_for`

**Tests cited** `TestPurchaseInvoice.test_pr_pi_over_billing`, `TestPurchaseInvoice.test_pr_pi_billing_exactly_the_over_billing_allowance`, `TestPurchaseInvoice.test_receipt_over_billing_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseInvoice.test_qty_over_billing_counts_billed_rejected_qty`

---

<a id="e-acc-pinv-je-282"></a>

### E-ACC-PINV-JE-282 · Repeat dates

`defaulting` · trigger `on_recurring` · applies to Purchase Invoice · confidence high

Run inherited recurrence handling, clear due date and request shifting service dates using the reference and automatic repeat document.

**Evidence** [purchase_invoice.py L2280–2283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2280-L2283) `PurchaseInvoice.on_recurring`

---

<a id="e-acc-pinv-je-283"></a>

### E-ACC-PINV-JE-283 · Place hold

`state` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.PurchaseInvoice.block_invoice` · applies to Purchase Invoice · confidence high

POST requires write permission. Stage `on_hold` and supplied optional release date in memory, validate blocking, then persist flag, text-converted comment and date together. A failed check leaves the database unchanged.

**Conditions**

- The caller uses POST with write permission.

**Steps**

1. POST requires write permission.
2. Stage `on_hold` and supplied optional release date in memory, validate blocking, then persist flag, text-converted comment and date together.
3. A failed check leaves the database unchanged.

**Refused when**

- Missing write rights prevent holding the invoice.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [purchase_invoice.py L2285–2292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2285-L2292) `PurchaseInvoice.block_invoice`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_explicit_block`, `TestPurchaseInvoice.test_rejected_hold_does_not_partially_update_invoice`, `TestPurchaseInvoice.test_hold_methods_are_whitelisted_document_methods`, `TestPurchaseInvoice.test_hold_methods_require_write_permission`

---

<a id="e-acc-pinv-je-284"></a>

### E-ACC-PINV-JE-284 · Lift hold

`state` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.PurchaseInvoice.unblock_invoice` · applies to Purchase Invoice · confidence high

POST requires write permission and directly clears hold and release date without clearing the comment or requiring a current hold.

**Conditions**

- The caller uses POST with write permission.
- POST requires write permission and directly clears hold and release date without clearing the comment or requiring a current hold.

**Refused when**

- Missing write rights prevent release.

**Edge cases**

- The prior hold comment survives release.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [purchase_invoice.py L2294–2297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2294-L2297) `PurchaseInvoice.unblock_invoice`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_explicit_block`, `TestPurchaseInvoice.test_hold_methods_are_whitelisted_document_methods`, `TestPurchaseInvoice.test_hold_methods_require_write_permission`

---

<a id="e-acc-pinv-je-285"></a>

### E-ACC-PINV-JE-285 · Reschedule hold

`state` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.PurchaseInvoice.change_release_date` · applies to Purchase Invoice · confidence high

POST requires write access and a set hold flag. Stage optional date and run full block validation before persisting only `release_date`.

**Conditions**

- The caller uses POST with write permission.
- Stage optional date and run full block validation before persisting only `release_date`.

**Steps**

1. POST requires write access and a set hold flag.
2. Stage optional date and run full block validation before persisting only `release_date`.

**Refused when**

- Write denial prevents changing release.
- An unheld invoice must be placed on hold first.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [purchase_invoice.py L2299–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2299-L2309) `PurchaseInvoice.change_release_date`

**Tests cited** `TestPurchaseInvoice.test_change_release_date_of_held_invoice`, `TestPurchaseInvoice.test_release_date_cannot_be_changed_on_an_invoice_that_is_not_held`, `TestPurchaseInvoice.test_hold_methods_are_whitelisted_document_methods`, `TestPurchaseInvoice.test_hold_methods_require_write_permission`

---

<a id="e-acc-pinv-je-286"></a>

### E-ACC-PINV-JE-286 · Outstanding gate

`validation` · trigger `called-by:validate_block_invoice` · applies to Purchase Invoice · confidence high

Run invoice hold eligibility before testing outstanding. Only a strictly positive outstanding amount proceeds to release date validation.

**Conditions**

- Run invoice hold eligibility before testing outstanding.
- Only a strictly positive outstanding amount proceeds to release date validation.

**Refused when**

- Settled, zero or negative outstanding prevents holding the invoice.

**Evidence** [purchase_invoice.py L2311–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2311-L2316) `PurchaseInvoice.validate_block_invoice`

**Tests cited** `TestPurchaseInvoice.test_settled_purchase_invoice_cannot_be_held`, `TestPurchaseInvoice.test_release_date_of_held_invoice_must_be_in_future`

---

<a id="e-acc-pinv-je-287"></a>

### E-ACC-PINV-JE-287 · Status assignment quirks

`state` · trigger `called-by:set_status` · applies to Purchase Invoice · confidence high

A new amendment starts in Draft. All new invoices leave the helper before persistence. For existing invoices a supplied nonempty status prevents derivation without assigning that value. Otherwise the cancellation branch sets only a local value, submitted invoices follow [E-ACC-PINV-JE-288](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-288) and remaining invoices become Draft. If the caller requests persistence, the helper writes the invoice's actual status and respects the caller's timestamp choice.

**Conditions**

- New documents return immediately after the amendment check.
- Existing documents derive status only when no nonempty status was supplied.
- Persistence requires an update request.

**Steps**

1. New amendments become Draft and all new documents return immediately.
2. On existing documents a supplied nonempty status suppresses derivation without assigning it.
3. Cancellation assigns a local status only.
4. Existing nonsubmitted noncancelled documents default to Draft.
5. When update is requested persist the document's actual status with caller's modification flag.

**Edge cases**

- A caller-supplied status can prevent recalculation without replacing the stored value.

**Porting notes**

- The persisted attribute can differ from the local status variable. The cancellation hook also writes the cancelled state explicitly.

**Evidence** [purchase_invoice.py L2318–2329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2318-L2329) `PurchaseInvoice.set_status`; [purchase_invoice.py L2350–2354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2350-L2354) `PurchaseInvoice.set_status`; [purchase_invoice.py L2324–2349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2324-L2349) `PurchaseInvoice.set_status`; [sales_invoice.py L2896–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2927) `<module>`

**Tests cited** `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`

---

<a id="e-acc-pinv-je-288"></a>

### E-ACC-PINV-JE-288 · Submitted precedence

`state` · trigger `called-by:set_status` · applies to Purchase Invoice · confidence high

For an existing submitted invoice given no status, round outstanding at its precision. The party total is the rounded total, or the grand total when rounding is disabled, in base currency when the party currency differs from the invoice currency, rounded at its own precision. Internal transfers take status Internal Transfer. Otherwise the invoice is Overdue only if outstanding is positive and either, for point of sale or without a payment schedule, the header due date is past, or total less outstanding is below the sum of installments due before today. A schedule shortfall therefore applies even when the header date is in the future. Next come Partly Paid for positive outstanding below the total, Unpaid for positive outstanding due today or later, Debit Note Issued for a nonreturn with a submitted linked return, Return for a return, Paid for nonpositive outstanding and finally Submitted.

**Conditions**

- Derivation requires an existing submitted invoice and no explicit status.
- Internal transfers take precedence.
- Overdue requires positive rounded outstanding and the applicable date or installment shortfall.

**Steps**

1. Without explicit status on submitted documents prioritize Internal Transfer then Overdue.
2. Next use Partly Paid for positive rounded outstanding below party total, then Unpaid for positive balance due today or later.
3. Next a nonreturn with submitted linked return becomes Debit Note Issued, then a return becomes Return.
4. Otherwise nonpositive balance becomes Paid and remaining cases Submitted.

**Evidence** [purchase_invoice.py L2324–2349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2324-L2349) `PurchaseInvoice.set_status`; [sales_invoice.py L2896–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2927) `<module>`; [purchase_invoice.py L2318–2323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2318-L2323) `PurchaseInvoice.set_status`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`, `TestPurchaseInvoice.test_debit_note`, `TestPurchaseInvoice.test_is_paid_default_paid_amount_is_in_invoice_currency`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-289"></a>

### E-ACC-PINV-JE-289 · Overdue test

`calculation` · trigger `called-by:set_status` · applies to Purchase Invoice · confidence high

Use rounded total unless rounding disabled, choosing base fields when party currency differs from invoice currency. Round selected total at its precision and outstanding at its own. Nonpositive outstanding is never overdue. For point of sale or no schedule require due date strictly before today. Otherwise sum only earlier installments using base amounts for currency mismatch. With installments, the invoice is overdue only if the amount already paid falls short of the earlier installments after rounding both at outstanding precision.

**Conditions**

- The rounded outstanding must be positive for either overdue path.
- Use the header date for point of sale or an absent schedule and the installment sum otherwise.
- Use company amounts for a mismatch between party and invoice currencies.
- Use the grand total when rounding is disabled.

**Steps**

1. Use rounded total unless rounding disabled, choosing base fields when party currency differs from invoice currency.
2. Round selected total at its precision and outstanding at its own.
3. Nonpositive outstanding is never overdue.
4. For point of sale or no schedule require due date strictly before today.
5. Otherwise sum only earlier installments using base amounts for currency mismatch.

**Edge cases**

- Installments due today are outside the overdue sum.

**Formula**

Overdue when total less outstanding rounded at outstanding precision is below past-due installment sum rounded at that precision.

**Evidence** [purchase_invoice.py L2324–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2324-L2334) `PurchaseInvoice.set_status`; [sales_invoice.py L2896–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2896-L2927) `<module>`

**Tests cited** `TestPurchaseInvoice.test_payment_term_outstanding_without_invoice_portion`, `TestPurchaseInvoice.test_payment_term_outstanding_fetched_from_order_without_invoice_portion`

---

<a id="e-acc-pinv-je-290"></a>

### E-ACC-PINV-JE-290 · Scheduled delinquency

`automation` · trigger `scheduler:daily_maintenance` · applies to Purchase Invoice · confidence high

For submitted positive balances with status beginning Unpaid or Partly Paid compare total less outstanding to summed installments due before today. Use base when party currency differs from invoice and rounded totals unless disabled. For purchases update only when paid is lower, choosing Overdue and Discounted for a Discounted suffix and Overdue otherwise. This query has no purchase fallback to header date.

**Conditions**

- For submitted positive balances with status beginning Unpaid or Partly Paid compare total less outstanding to summed installments due before today.
- Use base when party currency differs from invoice and rounded totals unless disabled.
- For purchases update only when paid is lower, choosing Overdue and Discounted for a Discounted suffix and Overdue otherwise.

**Steps**

1. For submitted positive balances with status beginning Unpaid or Partly Paid compare total less outstanding to summed installments due before today.
2. Use base when party currency differs from invoice and rounded totals unless disabled.
3. For purchases update only when paid is lower, choosing Overdue and Discounted for a Discounted suffix and Overdue otherwise.
4. This query has no purchase fallback to header date.

**Edge cases**

- A purchase without past-due installments has no fallback to its header due date here.

**Evidence** [purchase_invoice.py L2333–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2333-L2334) `PurchaseInvoice.set_status`; [hooks.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L572) `<module>`; [accounts_controller.py L4338–4391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4338-L4391) `update_invoice_status`

---

<a id="e-acc-pinv-je-291"></a>

### E-ACC-PINV-JE-291 · Linked rate maps

`defaulting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

On purchase invoices collect populated receipt and receipt detail links. Otherwise collect purchase invoice and invoice item links. Return two bulk mappings from parent names to conversion rates and item names to net rates.

**Conditions**

- On purchase invoices collect populated receipt and receipt detail links.
- Otherwise collect purchase invoice and invoice item links.

**Steps**

1. On purchase invoices collect populated receipt and receipt detail links.
2. Otherwise collect purchase invoice and invoice item links.
3. Return two bulk mappings from parent names to conversion rates and item names to net rates.

**Evidence** [purchase_invoice.py L2358–2392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2358-L2392) `get_purchase_document_details`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference`

**Audit** round 1: faithful

---

<a id="e-acc-pinv-je-292"></a>

### E-ACC-PINV-JE-292 · Supplier portal list

`integration` · trigger `called-by:get_list_context` · applies to Purchase Invoice · confidence high

Extend the contact list context with sidebar and search, suppress breadcrumbs and select the purchase invoice heading and shared list template.

**Conditions**

- Extend the contact list context with sidebar and search, suppress breadcrumbs and select the purchase invoice heading and shared list template.

**Evidence** [purchase_invoice.py L2395–2408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2395-L2408) `get_list_context`

---

<a id="e-acc-pinv-je-293"></a>

### E-ACC-PINV-JE-293 · UAE reverse charge

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

The default regional handler preserves rows. For United Arab Emirates companies with `reverse_charge` Y process Total and Valuation and Total taxes on configured VAT heads with nonzero discounted base. Credit Add and debit others against supplier using tax center and invoice date. Use discounted base for local account and discounted transaction amount otherwise.

**Conditions**

- The default regional handler preserves rows.
- For United Arab Emirates companies with `reverse_charge` Y process Total and Valuation and Total taxes on configured VAT heads with nonzero discounted base.
- Use discounted base for local account and discounted transaction amount otherwise.

**Steps**

1. The default regional handler preserves rows.
2. For United Arab Emirates companies with `reverse_charge` Y process Total and Valuation and Total taxes on configured VAT heads with nonzero discounted base.
3. Credit Add and debit others against supplier using tax center and invoice date.
4. Use discounted base for local account and discounted transaction amount otherwise.

**Settings**

- UAE VAT Account rows for the company select applicable taxes.

**Refused when**

- Outside tests missing VAT accounts require configuring company VAT settings.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Deduction tax head | Addition tax head | Discounted tax | Reverse invoice |

**Evidence** [purchase_invoice.py L2411–2413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2411-L2413) `make_regional_gl_entries`; [hooks.py L718–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L718-L723) `<module>`; [utils.py L77–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L77-L88) `get_tax_accounts`; [utils.py L146–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L146-L183) `<module>`

---

<a id="e-acc-pinv-je-294"></a>

### E-ACC-PINV-JE-294 · UAE reverse charge totals

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For UAE reverse charge Y with nonzero tax total sum discounted taxes on configured VAT heads in total or combined categories with nonzero discounted base. Reduce added taxes, total taxes and grand totals separately in both currencies. With rounded field available use grand total as outstanding if rounding disabled, else round by smallest currency fraction at rounded field precision and use rounded total or grand total. Refresh amounts in words and payment schedule. Independently check reverse charge expenses.

**Conditions**

- For UAE reverse charge Y with nonzero tax total sum discounted taxes on configured VAT heads in total or combined categories with nonzero discounted base.
- With rounded field available use grand total as outstanding if rounding disabled, else round by smallest currency fraction at rounded field precision and use rounded total or grand total.

**Steps**

1. For UAE reverse charge Y with nonzero tax total sum discounted taxes on configured VAT heads in total or combined categories with nonzero discounted base.
2. Reduce added taxes, total taxes and grand totals separately in both currencies.
3. With rounded field available use grand total as outstanding if rounding disabled, else round by smallest currency fraction at rounded field precision and use rounded total or grand total.
4. Refresh amounts in words and payment schedule.
5. Independently check reverse charge expenses.

**Refused when**

- Outside tests a missing VAT account list requires configuration.
- UAE reverse charge with nonzero recoverable standard-rated expenses requires clearing them.

**Formula**

`rounding_adjustment` = `rounded_total` − `grand_total` at adjustment precision.

**Evidence** [purchase_invoice.py L296–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L303) `PurchaseInvoice.validate`; [hooks.py L482–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L482-L487) `<module>`; [utils.py L77–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L77-L143) `<module>`; [utils.py L186–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L186-L194) `validate_returns`

---

<a id="e-acc-pinv-je-295"></a>

### E-ACC-PINV-JE-295 · Intercompany identity

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Skip absent supplier. With linked sales invoice require the enabled supplier representing its company and a customer representing this company. Without linkage an internal supplier must allow this company.

**Conditions**

- Skip absent supplier.
- With linked sales invoice require the enabled supplier representing its company and a customer representing this company.
- Without linkage an internal supplier must allow this company.

**Refused when**

- Wrong supplier requires a valid representative.
- Wrong customer representation reports an invalid company.
- An unlisted company must be added to allowed transactions.

**Evidence** [purchase_invoice.py L349–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L349-L351) `PurchaseInvoice.validate`; [sales_invoice.py L2954–2996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2954-L2996) `validate_inter_company_party`

---

<a id="e-acc-pinv-je-296"></a>

### E-ACC-PINV-JE-296 · Debit note mapping

`integration` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.make_debit_note` · applies to Purchase Invoice · confidence high

Pass the source identifier, Purchase Invoice type and optional target to the shared return builder and return its result.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [purchase_invoice.py L2416–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2416-L2420) `make_debit_note`

**Tests cited** `TestPurchaseInvoice.test_debit_note`

---

<a id="e-acc-pinv-je-297"></a>

### E-ACC-PINV-JE-297 · Stock entry mapping

`integration` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.make_stock_entry` · applies to Purchase Invoice · confidence high

Map submitted invoice to stock entry and items to stock entry details using the optional target. Copy stock quantity to transfer quantity and retain batch number.

**Conditions**

- The source is submitted.

**Steps**

1. Map submitted invoice to stock entry and items to stock entry details using the optional target.
2. Copy stock quantity to transfer quantity and retain batch number.

**Refused when**

- Mapping requires a submitted invoice.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [purchase_invoice.py L2423–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2423-L2438) `make_stock_entry`

---

<a id="e-acc-pinv-je-298"></a>

### E-ACC-PINV-JE-298 · Intercompany sales mapping

`integration` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.make_inter_company_sales_invoice` · applies to Purchase Invoice · confidence high

Return the shared intercompany transaction builder result for Purchase Invoice with the supplied source and optional target.

**Conditions**

- Return the shared intercompany transaction builder result for Purchase Invoice with the supplied source and optional target.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [purchase_invoice.py L2441–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2441-L2445) `make_inter_company_sales_invoice`

---

<a id="e-acc-pinv-je-299"></a>

### E-ACC-PINV-JE-299 · Receipt selection

`integration` · trigger `api:erpnext.accounts.doctype.purchase_invoice.purchase_invoice.make_purchase_receipt` · applies to Purchase Invoice · confidence high

Build or extend a Purchase Receipt from a submitted Purchase Invoice. Parse string arguments and treat absent arguments as an empty map. Total the quantity already on the target document per source invoice row, including rows of an unsaved target passed as text. Select an invoice row when the absolute value of received quantity plus that mapped total is below the absolute invoiced quantity and, if `filtered_children` is nonempty, the row is listed in it. Carry the invoice and row links, bill of materials, order and order line, material request and line and composite asset. Compute quantities under [E-ACC-PINV-JE-301](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-301), remove zero rows and set defaults under [E-ACC-PINV-JE-302](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-302). With `merge_taxes` the ordinary tax mapping is skipped and source taxes are merged under [E-ACC-PINV-JE-351](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-351); otherwise tax rows are mapped with value reset.

**Conditions**

- The source invoice is submitted.
- The invoice screen offers the action only when `per_received` is below 100 and `update_stock` is off and the user may create a receipt.
- The receipt screen offers it on a draft receipt with a supplier, listing submitted invoices of that supplier and company with `per_received` below 100 and `update_stock` off.
- Bulk creation reaches the same mapper and inserts the result ignoring validation and mandatory fields.

**Steps**

1. Parse string arguments or use an empty mapping when absent.
2. Sum existing target quantities by source invoice row, including an unsaved serialized target.
3. Map submitted invoices only.
4. Select rows whose absolute received plus mapped total is below absolute invoiced quantity and whose name is in `filtered_children` if nonempty.
5. Carry invoice and detail links, bill of materials, order and line, request and line and composite asset.

**Refused when**

- Receipt mapping requires a submitted source.

**Edge cases**

- The server mapper itself does not test stock update or percent received.
- A selected row can still vanish when debit notes leave no pending quantity.

**Porting notes**

- Include unsaved target rows when repeatedly mapping one invoice into a receipt.

**Evidence** [purchase_invoice.py L2448–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2448-L2458) `make_purchase_receipt`; [purchase_invoice.py L2457–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2457-L2458) `make_purchase_receipt.received_and_mapped_qty`; [purchase_invoice.py L2500–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2500-L2542) `make_purchase_receipt`; [purchase_invoice.py L2500–2503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2500-L2503) `make_purchase_receipt.select_item`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`; [purchase_invoice.py L2460–2498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2460-L2498) `make_purchase_receipt.post_parent_process`; [purchase_invoice.js L649–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L649-L655) `<module>`; [purchase_invoice.js L740–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L740-L743) `<module>`; [purchase_receipt.js L117–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L117-L143) `<module>`; [bulk_transaction.py L207–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L207-L209) `task`; [bulk_transaction.py L224–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L224-L227) `task`; [mapper.py L17–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L17-L23) `get_qty_already_mapped`

**Tests cited** `TestPurchaseInvoice.test_purchase_receipt_maps_qty_left_after_receipt_and_debit_note`, `TestPurchaseInvoice.test_purchase_receipt_from_invoice_after_update_stock_turned_off`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-300"></a>

### E-ACC-PINV-JE-300 · Debit note quantity

`calculation` · trigger `called-by:make_purchase_receipt` · applies to Purchase Invoice · confidence high

For each source row sum negated stock quantities on submitted returns against the source invoice linking that exact item. Convert back using source conversion factor or one.

**Conditions**

- For each source row sum negated stock quantities on submitted returns against the source invoice linking that exact item.

**Steps**

1. For each source row sum negated stock quantities on submitted returns against the source invoice linking that exact item.
2. Convert back using source conversion factor or one.

**Edge cases**

- Debit notes reduce the pending quantity whether or not they update stock.
- With no matching debit note the returned quantity is zero.

**Formula**

Returned = sum of −qty × return `conversion_factor` divided by source factor.

**Evidence** [purchase_invoice.py L2473–2489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2473-L2489) `make_purchase_receipt`; [purchase_invoice.py L2473–2489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2473-L2489) `make_purchase_receipt.get_returned_qty`

**Tests cited** `TestPurchaseInvoice.test_receipt_is_net_of_debit_notes_at_a_fractional_conversion_factor`, `TestPurchaseInvoice.test_purchase_receipt_maps_qty_left_after_receipt_and_debit_note`

---

<a id="e-acc-pinv-je-301"></a>

### E-ACC-PINV-JE-301 · Pending receipt value

`calculation` · trigger `called-by:make_purchase_receipt` · applies to Purchase Invoice · confidence high

For each selected row subtract received quantity, quantity already on the target and debit note quantity from the invoiced quantity. Round at the target quantity precision and floor at zero. Set quantity and received quantity to the result, stock quantity to the result times the source conversion factor, amount to the result times rate and base amount to that times the source conversion rate, without further rounding here.

**Steps**

1. Subtract received, already mapped and debit note quantities from source quantity.
2. Round at target quantity precision and floor at zero.
3. Set both quantity and received quantity to this result and stock quantity to result times source conversion factor.

**Edge cases**

- A negative calculated remainder produces a zero receipt quantity.

**Formula**

amount = `pending_qty` × rate and `base_amount` = amount × source `conversion_rate`.

**Evidence** [purchase_invoice.py L2457–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2457-L2458) `make_purchase_receipt`; [purchase_invoice.py L2457–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2457-L2458) `make_purchase_receipt.received_and_mapped_qty`; [purchase_invoice.py L2491–2498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2491-L2498) `make_purchase_receipt`; [purchase_invoice.py L2491–2498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2491-L2498) `make_purchase_receipt.update_item`

**Tests cited** `TestPurchaseInvoice.test_purchase_receipt_maps_qty_left_after_receipt_and_debit_note`, `TestPurchaseInvoice.test_purchase_receipt_from_invoice_after_update_stock_turned_off`

---

<a id="e-acc-pinv-je-302"></a>

### E-ACC-PINV-JE-302 · Receipt completion

`integration` · trigger `called-by:make_purchase_receipt` · applies to Purchase Invoice · confidence high

After mapping, remove every target row whose quantity equals zero, then request the receipt's missing defaults, merge source taxes when `merge_taxes` is set and recalculate taxes and totals.

**Conditions**

- Runs after all rows are mapped.

**Steps**

1. Filter out zero-quantity rows from the whole target.
2. Run `set_missing_values` on the receipt.
3. Merge taxes when requested, as in [E-ACC-PINV-JE-351](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-351).
4. Run `calculate_taxes_and_totals`.

**Edge cases**

- The zero-row filter also removes zero-quantity rows that were already on the target.

**Evidence** [purchase_invoice.py L2460–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2460-L2471) `make_purchase_receipt`; [purchase_invoice.py L2532–2540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2532-L2540) `make_purchase_receipt`

**Tests cited** `TestPurchaseInvoice.test_purchase_receipt_maps_qty_left_after_receipt_and_debit_note`

---

<a id="e-acc-pinv-je-303"></a>

### E-ACC-PINV-JE-303 · Setup and load

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

Install shared payment, buying, tax, dimension and time handlers. Stock-updating forms mark quantity at most received green and others orange. Limit unrealized accounts to company Liability leaves and expenses to enabled company choices. Exclude journals, payments, purchase invoices, payment and accounting reposts, unreconciliation records and entries, serial bundles and bank transactions from bulk cancellation. Print payable for saved supplierless invoices with account. Trigger supplier on prefilled new invoices. Expense lookup respects permissions and selects enabled leaves in the chosen company when supplied. Require Profit and Loss reporting or type Expense Account, Fixed Asset, Temporary, Asset Received But Not Billed or Capital Work in Progress. Filter populated search text anywhere in the name, without explicit ordering, offset or limit.

**Conditions**

- Print payable for saved supplierless invoices with account.
- Trigger supplier on prefilled new invoices.

**Steps**

1. Install shared payment, buying, tax, dimension and time handlers.
2. Stock-updating forms mark quantity at most received green and others orange.
3. Limit unrealized accounts to company Liability leaves and expenses to enabled company choices.
4. Exclude journals, payments, purchase invoices, payment and accounting reposts, unreconciliation records and entries, serial bundles and bank transactions from bulk cancellation.
5. Print payable for saved supplierless invoices with account.
6. Trigger supplier on prefilled new invoices.

**Evidence** [purchase_invoice.js L6–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L6-L45) `<module>`; [purchase_invoice.js L48–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L48-L76) `<module>`; [queries.py L898–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L898-L931) `get_expense_account`

---

<a id="e-acc-pinv-je-304"></a>

### E-ACC-PINV-JE-304 · Hold controls

`state` · trigger `client` · applies to Purchase Invoice · confidence high

Offer hold actions to writers on submitted nonreturns with nonzero outstanding. An unheld invoice opens a required date dialog with optional reason. Held invoices offer unblock or optional date change. The change dialog rejects dates earlier than today but permits today. Reload after each successful call. Default both dialogs to the current release date and start the blocking comment empty. Only the change dialog calls the local date comparison.

**Conditions**

- Offer hold actions to writers on submitted nonreturns with nonzero outstanding.
- An unheld invoice opens a required date dialog with optional reason.
- Reload after each successful call.

**Steps**

1. Offer hold actions to writers on submitted nonreturns with nonzero outstanding.
2. An unheld invoice opens a required date dialog with optional reason.
3. Held invoices offer unblock or optional date change.
4. The change dialog rejects dates earlier than today but permits today.
5. Reload after each successful call.

**Refused when**

- A past replacement date prompts for a future date.

**Edge cases**

- The date-change dialog allows today.

**Evidence** [purchase_invoice.js L78–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L78-L122) `<module>`; [purchase_invoice.js L251–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L251-L274) `<module>`; [purchase_invoice.js L276–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L276-L355) `<module>`; [purchase_invoice.js L276–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L276-L317) `<module>`; [purchase_invoice.js L320–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L320-L355) `<module>`

---

<a id="e-acc-pinv-je-305"></a>

### E-ACC-PINV-JE-305 · Payments and returns

`integration` · trigger `client` · applies to Purchase Invoice · confidence high

Request accounting preview and ledger, adding stock equivalents for stock updates. On submitted unheld invoices allow payment creation with permission and nonzero outstanding. Scheduled payment requests also require positive outstanding, nonreturn and request creation access. Offer debit notes for submitted nonreturns with invoice creation rights if outstanding is nonnegative or its magnitude is below grand total.

**Conditions**

- On submitted unheld invoices allow payment creation with permission and nonzero outstanding.
- Scheduled payment requests also require positive outstanding, nonreturn and request creation access.
- Offer debit notes for submitted nonreturns with invoice creation rights if outstanding is nonnegative or its magnitude is below grand total.

**Steps**

1. Request accounting preview and ledger, adding stock equivalents for stock updates.
2. On submitted unheld invoices allow payment creation with permission and nonzero outstanding.
3. Scheduled payment requests also require positive outstanding, nonreturn and request creation access.
4. Offer debit notes for submitted nonreturns with invoice creation rights if outstanding is nonnegative or its magnitude is below grand total.

**Evidence** [purchase_invoice.js L84–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L84-L91) `<module>`; [purchase_invoice.js L124–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L124-L158) `<module>`

---

<a id="e-acc-pinv-je-306"></a>

### E-ACC-PINV-JE-306 · Source pickers

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

Drafts allow child selection from submitted company orders excluding Closed and On Hold and requiring `per_billed` below 99.99. Receipts must be submitted company nonreturns excluding Closed, Completed and Return Issued. Prefill supplier when available. For nonreturn drafts enforcing rate maintenance update grid rate read-only property per row according to presence of both receipt links. Offer order schedule date or receipt posting date as initially blank filters. Display item code, name, quantity, amount and billed amount for selection. The rate lock writes a shared grid property repeatedly, so the last row can determine the result.

**Conditions**

- Prefill supplier when available.
- For nonreturn drafts enforcing rate maintenance update grid rate read-only property per row according to presence of both receipt links.

**Steps**

1. Drafts allow child selection from submitted company orders excluding Closed and On Hold and requiring `per_billed` below 99.99.
2. Receipts must be submitted company nonreturns excluding Closed, Completed and Return Issued.
3. Prefill supplier when available.
4. For nonreturn drafts enforcing rate maintenance update grid rate read-only property per row according to presence of both receipt links.

**Settings**

- Buying Settings `maintain_same_rate` activates the grid update.

**Evidence** [purchase_invoice.js L160–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L160-L224) `<module>`; [purchase_invoice.js L160–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L160-L224) `<module>`

---

<a id="e-acc-pinv-je-307"></a>

### E-ACC-PINV-JE-307 · Counterpart action

`integration` · trigger `client` · applies to Purchase Invoice · confidence high

Offer mapped intercompany sales invoice only on submission without an existing reciprocal invoice and with sales creation rights and an enabled internal supplier. Require supplier warehouse when subcontracted and call the unreconciliation action helper.

**Conditions**

- Offer mapped intercompany sales invoice only on submission without an existing reciprocal invoice and with sales creation rights and an enabled internal supplier.
- Require supplier warehouse when subcontracted and call the unreconciliation action helper.

**Steps**

1. Offer mapped intercompany sales invoice only on submission without an existing reciprocal invoice and with sales creation rights and an enabled internal supplier.
2. Require supplier warehouse when subcontracted and call the unreconciliation action helper.

**Evidence** [purchase_invoice.js L225–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L225-L248) `<module>`; [purchase_invoice.js L422–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L422-L427) `<module>`

---

<a id="e-acc-pinv-je-308"></a>

### E-ACC-PINV-JE-308 · Supplier selection

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

Skip during party refresh, with intercompany reference or when `load_after_mapping` is marked. Request supplier details with dates, payable and price list, requesting payment template only for nonreturns without default suppression. Apply pricing and set `apply_tds` from form withholding category or group. Clear withholding rows here and on withholding toggle. Restore original template when link triggers are explicitly false.

**Conditions**

- Skip during party refresh, with intercompany reference or when `load_after_mapping` is marked.
- Request supplier details with dates, payable and price list, requesting payment template only for nonreturns without default suppression.
- Restore original template when link triggers are explicitly false.

**Steps**

1. Skip during party refresh, with intercompany reference or when `load_after_mapping` is marked.
2. Request supplier details with dates, payable and price list, requesting payment template only for nonreturns without default suppression.
3. Apply pricing and set `apply_tds` from form withholding category or group.
4. Clear withholding rows here and on withholding toggle.
5. Restore original template when link triggers are explicitly false.

**Evidence** [purchase_invoice.js L358–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L358-L400) `<module>`

---

<a id="e-acc-pinv-je-309"></a>

### E-ACC-PINV-JE-309 · Account refresh

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

Company change updates dimensions and clears withholding rows. With company fetch supplier payable and assign the response. Selecting payable fetches its currency and refreshes labels. Payment mode selection assigns the resolved cash or bank account. Check company before skipping a blank payment mode. Require company selection permission and a permitted mode name from a list query limited to one. Read the default account by mode parent and company with no explicit order and require account selection permission before applying a successful response.

**Conditions**

- With company fetch supplier payable and assign the response.

**Steps**

1. Company change updates dimensions and clears withholding rows.
2. With company fetch supplier payable and assign the response.
3. Selecting payable fetches its currency and refreshes labels.
4. Payment mode selection assigns the resolved cash or bank account.

**Refused when**

- Without company the mode lookup requests one.
- Company selection denial blocks lookup.
- A missing or inaccessible mode denies selection.
- Missing default account requires configuring the mode.
- Account selection denial blocks the result.

**Evidence** [purchase_invoice.js L402–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L402-L420) `<module>`; [purchase_invoice.js L643–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L643-L647) `<module>`; [purchase_invoice.js L748–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L748-L766) `<module>`; [accounts.js L271–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L271-L293) `<module>`; [sales_invoice.py L3047–3077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3047-L3077) `get_bank_cash_account`

---

<a id="e-acc-pinv-je-310"></a>

### E-ACC-PINV-JE-310 · Paid mode

`state` · trigger `client` · applies to Purchase Invoice · confidence high

Turning paid on disables automatic advances and clears terms and schedule. Without company revert the flag with a prompt. Turning paid off clears paid amount. Recalculate outstanding and hide due date, opening, advances and period fields while paid, restoring only nonhidden fields otherwise. Payment edits convert paid then write-off values to base and recompute outstanding. Allocation edits recompute total advances. For each payment or write-off conversion round at source precision, multiply by invoice conversion rate, then round at the respective base precision. A direct write-off edit converts only the write-off before outstanding calculation. See [E-ACC-PINV-JE-734](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-734) through [E-ACC-PINV-JE-736](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-736).

**Conditions**

- Without company revert the flag with a prompt.
- Recalculate outstanding and hide due date, opening, advances and period fields while paid, restoring only nonhidden fields otherwise.

**Steps**

1. Turning paid on disables automatic advances and clears terms and schedule.
2. Without company revert the flag with a prompt.
3. Turning paid off clears paid amount.
4. Recalculate outstanding and hide due date, opening, advances and period fields while paid, restoring only nonhidden fields otherwise.
5. Payment edits convert paid then write-off values to base and recompute outstanding.
6. Allocation edits recompute total advances.

**Evidence** [purchase_invoice.js L429–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L429-L461) `<module>`; [purchase_invoice.js L494–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L494-L514) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`

---

<a id="e-acc-pinv-je-311"></a>

### E-ACC-PINV-JE-311 · Item inheritance

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

New rows copy first-row expense, discount and center and use header project or first-row project. A populated first-row expense fills only missing expenses across rows. After submission evict linked receipts from browser cache.

**Conditions**

- A populated first-row expense fills only missing expenses across rows.
- After submission evict linked receipts from browser cache.

**Steps**

1. New rows copy first-row expense, discount and center and use header project or first-row project.
2. A populated first-row expense fills only missing expenses across rows.
3. After submission evict linked receipts from browser cache.

**Evidence** [purchase_invoice.js L463–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L463-L480) `<module>`; [purchase_invoice.js L558–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L558-L567) `<module>`

---

<a id="e-acc-pinv-je-312"></a>

### E-ACC-PINV-JE-312 · Invoice pickers

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

Require company leaves for balance sheet Cash or Bank accounts, Payable accounts, profit and loss additional discount, item discount and write-off accounts, Asset deferred expense and row and write-off cost centers. Restrict item selection to purchasable items, headings to noncancelled and composite assets to drafts. Include landed cost action label for stock updates.

**Conditions**

- Require company leaves for balance sheet Cash or Bank accounts, Payable accounts, profit and loss additional discount, item discount and write-off accounts, Asset deferred expense and row and write-off cost centers.

**Steps**

1. Require company leaves for balance sheet Cash or Bank accounts, Payable accounts, profit and loss additional discount, item discount and write-off accounts, Asset deferred expense and row and write-off cost centers.
2. Restrict item selection to purchasable items, headings to noncancelled and composite assets to drafts.
3. Include landed cost action label for stock updates.

**Evidence** [purchase_invoice.js L516–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L516-L556) `<module>`; [purchase_invoice.js L569–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L569-L637) `<module>`

---

<a id="e-acc-pinv-je-313"></a>

### E-ACC-PINV-JE-313 · Receipt actions

`integration` · trigger `client` · applies to Purchase Invoice · confidence high

On submitted invoices allow receipt creation with permission, stock update off and receipt percentage below 100. Show linked receipts above zero. With stock update and creation rights offer landed cost and open the returned voucher. Viewing sets a receipt list filter by the current invoice. Pass invoice type and name to the landed cost request, synchronize a returned document and open the first result.

**Conditions**

- On submitted invoices allow receipt creation with permission, stock update off and receipt percentage below 100.
- With stock update and creation rights offer landed cost and open the returned voucher.

**Steps**

1. On submitted invoices allow receipt creation with permission, stock update off and receipt percentage below 100.
2. Show linked receipts above zero.
3. With stock update and creation rights offer landed cost and open the returned voucher.

**Evidence** [purchase_invoice.js L649–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L649-L709) `<module>`; [purchase_invoice.js L740–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L740-L746) `<module>`; [purchase_invoice.js L665–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L665-L709) `<module>`

---

<a id="e-acc-pinv-je-314"></a>

### E-ACC-PINV-JE-314 · Stock toggles

`defaulting` · trigger `client` · applies to Purchase Invoice · confidence high

On new invoices with supplier and load data initialize withholding from load hint. Clear new withholding rows and install warehouse queries. Subcontract changes request default bill of materials for legacy flow and require supplier warehouse while subcontracted. Stock update requires item code and displays warehouse and receipt quantity columns only while enabled. Warehouse selectors allow only leaves with a blank or matching company. On the legacy subcontract change fetch a bill only for coded items with an exactly empty string in the bill field. Query one submitted active default bill for the item without explicit order, falling back to its variant parent. Assign the returned name or empty result.

**Conditions**

- On new invoices with supplier and load data initialize withholding from load hint.
- Subcontract changes request default bill of materials for legacy flow and require supplier warehouse while subcontracted.
- Stock update requires item code and displays warehouse and receipt quantity columns only while enabled.

**Steps**

1. On new invoices with supplier and load data initialize withholding from load hint.
2. Clear new withholding rows and install warehouse queries.
3. Subcontract changes request default bill of materials for legacy flow and require supplier warehouse while subcontracted.
4. Stock update requires item code and displays warehouse and receipt quantity columns only while enabled.

**Evidence** [purchase_invoice.js L507–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L507-L514) `<module>`; [purchase_invoice.js L711–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L711-L738) `<module>`; [queries.js L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L180-L187) `<module>`; [buying.js L607–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L607-L624) `<module>`; [get_item_details.py L2129–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2143) `get_default_bom`

---

<a id="e-acc-pinv-je-315"></a>

### E-ACC-PINV-JE-315 · Invoice indicators

`state` · trigger `client` · applies to Purchase Invoice · confidence high

Prioritize gray Debit Note Issued. Submitted held invoices with positive balance display dark gray indefinite hold without release or temporary hold for a future date. Otherwise show Unpaid orange, Paid green, Return gray, Overdue red, Partly Paid yellow or Internal Transfer dark gray, filtering by status.

**Conditions**

- Submitted held invoices with positive balance display dark gray indefinite hold without release or temporary hold for a future date.
- Otherwise show Unpaid orange, Paid green, Return gray, Overdue red, Partly Paid yellow or Internal Transfer dark gray, filtering by status.

**Steps**

1. Prioritize gray Debit Note Issued.
2. Submitted held invoices with positive balance display dark gray indefinite hold without release or temporary hold for a future date.
3. Otherwise show Unpaid orange, Paid green, Return gray, Overdue red, Partly Paid yellow or Internal Transfer dark gray, filtering by status.

**Evidence** [purchase_invoice_list.js L20–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice_list.js#L20-L48) `<module>`

---

<a id="e-acc-pinv-je-316"></a>

### E-ACC-PINV-JE-316 · Bulk actions

`permission` · trigger `client` · applies to Purchase Invoice · confidence high

On list load expose bulk receipt and payment creation independently according to create rights on Purchase Receipt and Payment Entry respectively.

**Conditions**

- On list load expose bulk receipt and payment creation independently according to create rights on Purchase Receipt and Payment Entry respectively.

**Evidence** [purchase_invoice_list.js L51–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice_list.js#L51-L64) `<module>`

---

<a id="e-acc-pinv-je-317"></a>

### E-ACC-PINV-JE-317 · Payment hold scope

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Only when some Bank or Cash row has account-currency credit greater than debit, check distinct nonblank suppliers with account-currency debit greater than credit. Require no active supplier hold for Payments or All. A missing release date or one after today keeps a flagged hold active. Only rows whose party type is Supplier are considered.

**Conditions**

- Only when some Bank or Cash row has account-currency credit greater than debit, check distinct nonblank suppliers with account-currency debit greater than credit.
- Require no active supplier hold for Payments or All.
- A missing release date or one after today keeps a flagged hold active.

**Refused when**

- An active supplier payment hold identifies the blocked supplier and prevents the transaction.

**Evidence** [journal_entry.py L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L143-L143) `JournalEntry.validate`; [accounts_controller.py L210–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L243) `<module>`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`

---

<a id="e-acc-pinv-je-318"></a>

### E-ACC-PINV-JE-318 · Dimension ownership

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Check project, cost center and configured dimensions with company fields on header and every child. Skip empty dimensions and dimensions without a populated company. The field looked up for a configured dimension is named after its dimension document type.

**Conditions**

- Check project, cost center and configured dimensions with company fields on header and every child.
- Skip empty dimensions and dimensions without a populated company.

**Refused when**

- A dimension belonging elsewhere identifies the value and required company.

**Evidence** [journal_entry.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L163-L163) `JournalEntry.validate`; [accounts_controller.py L658–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L658-L689) `<module>`

**Tests cited** `TestJournalEntry.test_jv_with_cost_centre`, `TestJournalEntry.test_jv_with_project`

---

<a id="e-acc-pinv-je-319"></a>

### E-ACC-PINV-JE-319 · Journal withholding gate

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Only debit or credit notes with `apply_tds` and a withholding category enter the withholding calculation. Otherwise clear the withholding entry table and return without calculation. Unlike invoice withholding, this journal test does not look at the opening-entry flag.

**Conditions**

- Only debit or credit notes with `apply_tds` and a withholding category enter the withholding calculation.
- Otherwise clear the withholding entry table and return without calculation.

**Evidence** [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`; [tax_withholding_entry.py L1398–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1398-L1399) `JournalTaxWithholding._should_apply_tds`; [tax_withholding_entry.py L1517–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1517-L1526) `JournalTaxWithholding._is_tax_withholding_applicable`; [tax_withholding_entry.py L1172–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1172-L1174) `TaxWithholdingController._is_tax_withholding_applicable`

---

<a id="e-acc-pinv-je-320"></a>

### E-ACC-PINV-JE-320 · Journal withholding basis

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

During journal validation collect all marked withholding rows and retain the first named customer or supplier, its row and account. A later different party name flags multiple parties. Take normal-side precision from supplier credit or customer debit and default only an absent party exchange rate key to unity. Calculate only for debit and credit notes with withholding enabled and a category, otherwise clear withholding entries. When category details exist assign the first category the sum of opposite less normal base movements rounded at that precision, excluding the party account, marked rows and accounts classified Tax or Chargeable by the company account map.

**Conditions**

- Scan every account row before the eligibility test.
- Taxable amount requires an eligible note and category details.

**Formula**

Taxable amount = rounded sum of opposite side minus normal side on eligible rows.

**Evidence** [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`; [tax_withholding_entry.py L1304–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1304-L1367) `<module>`; [tax_withholding_entry.py L1289–1303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1289-L1303) `JournalTaxWithholding.__init__`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`; [tax_withholding_entry.py L1398–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1398-L1399) `JournalTaxWithholding._should_apply_tds`; [tax_withholding_entry.py L1517–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1517-L1526) `JournalTaxWithholding._is_tax_withholding_applicable`; [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [general_ledger.py L639–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L639-L644) `get_account_type_map`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-321"></a>

### E-ACC-PINV-JE-321 · Journal withholding adjustments

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

During tax row update clear marked rows when tax does not apply. Otherwise check multiple parties and skip empty account map. Undo previous nonzero rounded credit less debit, clear those movements and apply nonzero mapped taxes. Use normal side if populated or opposite side with inverted sign, adding for customers and subtracting for suppliers, inverting for reversal. Round movements and updated balances at party precision. Group entries naming this journal as withholding document by category account and sum withholding amounts. A nonempty map triggers reset even when every sum is zero. The validation gate in [E-ACC-PINV-JE-319](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-319) runs before this update, so clearing the entry table there does not itself remove marked journal accounts.

**Conditions**

- During tax row update clear marked rows when tax does not apply.
- Otherwise check multiple parties and skip empty account map.
- Use normal side if populated or opposite side with inverted sign, adding for customers and subtracting for suppliers, inverting for reversal.

**Steps**

1. During tax row update clear marked rows when tax does not apply.
2. Otherwise check multiple parties and skip empty account map.
3. Undo previous nonzero rounded credit less debit, clear those movements and apply nonzero mapped taxes.
4. Use normal side if populated or opposite side with inverted sign, adding for customers and subtracting for suppliers, inverting for reversal.
5. Round movements and updated balances at party precision.

**Refused when**

- Multiple parties preclude withholding in a single journal.

**Formula**

Party currency adjustment magnitude = rounded base tax divided by party `exchange_rate` and rounded again.

**Evidence** [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`; [tax_withholding_entry.py L1374–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1374-L1454) `<module>`; [tax_withholding_entry.py L914–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L914-L923) `TaxWithholdingController._calculate_account_wise_amount`; [tax_withholding_entry.py L1517–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1517-L1526) `JournalTaxWithholding._is_tax_withholding_applicable`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`

---

<a id="e-acc-pinv-je-322"></a>

### E-ACC-PINV-JE-322 · Journal withholding row

`posting` · trigger `validate` · applies to Journal Entry · confidence high

With an eligible single-party debit or credit note and a nonempty account map undo old marked movements under [E-ACC-PINV-JE-321](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-321). For each nonzero sum fetch a fresh account-to-company rate at posting date, round tax at party precision and divide by the fresh rate, rounding again at that precision. Reuse the first matching marked account without changing its currency, rate or center, otherwise append a marked row with these defaults and header or company center. Set both credits and zero both debits, remove every other marked row on each pass and increase customer debit or decrease supplier credit with inverted sign on the opposite side. Finally round account amounts at their own precisions, multiply by stored rates and round at base field precisions before recomputing totals, difference and counterparties. A retained rate can change the final base credit.

**Conditions**

- Withholding is enabled for a debit or credit note with category and a nonempty map.
- Only nonzero account sums update tax and party rows.
- Recalculation follows the whole map.

**Refused when**

- Multiple parties prevent withholding.
- A row with both sides populated blocks retotaling.

**Edge cases**

- Disabled exchange fetching can yield zero. The division has no zero-rate guard.

**Formula**

Initial account credit = round(round(tax, party precision) / fresh rate, party precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customer debit increases or supplier credit decreases, with opposite-side sign inversion | Withholding account | Account credit at fresh rate, final base at stored rate | Through journal cancellation |

**Evidence** [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`; [tax_withholding_entry.py L1456–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1456-L1515) `<module>`; [tax_withholding_entry.py L1374–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1374-L1454) `JournalTaxWithholding.update_tax_rows`; [tax_withholding_entry.py L1517–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1517-L1526) `JournalTaxWithholding._is_tax_withholding_applicable`; [tax_withholding_entry.py L914–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L914-L923) `TaxWithholdingController._calculate_account_wise_amount`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [journal_entry.py L952–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L952-L973) `JournalEntry.set_against_account`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [utils.py L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L137) `get_exchange_rate`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-324"></a>

### E-ACC-PINV-JE-324 · Buying hints

`defaulting` · trigger `onload` · applies to Purchase Invoice · confidence high

Expose backflush policy and, only for submitted purchases, post-submission inspection permission. For drafts with company but no terms fill missing template from company and populate display terms only for enabled buying templates.

**Conditions**

- Expose backflush policy and, only for submitted purchases, post-submission inspection permission.
- For drafts with company but no terms fill missing template from company and populate display terms only for enabled buying templates.

**Steps**

1. Expose backflush policy and, only for submitted purchases, post-submission inspection permission.
2. For drafts with company but no terms fill missing template from company and populate display terms only for enabled buying templates.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` and Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` supply load hints.
- Company `default_buying_terms` fills a missing template.

**Evidence** [purchase_invoice.py L278–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L278-L279) `PurchaseInvoice.onload`; [buying_controller.py L130–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L130-L150) `BuyingController.onload`

**Tests cited** `TestPurchaseInvoice.test_terms_added_after_save`, `TestPurchaseInvoice.test_update_after_submit_with_company_default_terms`

---

<a id="e-acc-pinv-je-325"></a>

### E-ACC-PINV-JE-325 · Parent buying sequence

`automation` · trigger `validate` · applies to Purchase Invoice · confidence high

Validate buying terms and standalone debit note rates before inherited validation. Fill missing supplier name and check items, units, received and stock quantities, valuation tax, warehouses, addresses, assets, subscription dates and transfer packaging. Check receipt conflict and run duplicate checks only without stock update. For stock updates validate returns, rejected warehouse, quantities, items, capacity and subcontracting, build legacy supplied materials when applicable and set landed cost. Finally set item-wise tax allocation, valuation, packages and bundles. [E-ACC-PINV-JE-737](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-737) through [E-ACC-PINV-JE-752](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-752) and [E-ACC-PINV-JE-754](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-754) detail the buying checks and valuation steps.

**Conditions**

- Validate buying terms and standalone debit note rates before inherited validation.
- Fill missing supplier name and check items, units, received and stock quantities, valuation tax, warehouses, addresses, assets, subscription dates and transfer packaging.
- Check receipt conflict and run duplicate checks only without stock update.
- For stock updates validate returns, rejected warehouse, quantities, items, capacity and subcontracting, build legacy supplied materials when applicable and set landed cost.

**Steps**

1. Validate buying terms and standalone debit note rates before inherited validation.
2. Fill missing supplier name and check items, units, received and stock quantities, valuation tax, warehouses, addresses, assets, subscription dates and transfer packaging.
3. Check receipt conflict and run duplicate checks only without stock update.
4. For stock updates validate returns, rejected warehouse, quantities, items, capacity and subcontracting, build legacy supplied materials when applicable and set landed cost.
5. Finally set item-wise tax allocation, valuation, packages and bundles.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L100) `BuyingController.validate`

**Tests cited** `TestPurchaseInvoice.test_duplicate_items_without_update_stock`, `TestPurchaseInvoice.test_rejected_serial_no`, `TestPurchaseInvoice.test_internal_transfer_invoice_resizes_package_without_package_permission`

---

<a id="e-acc-pinv-je-326"></a>

### E-ACC-PINV-JE-326 · Manufacturer change

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

For a saved line whose manufacturer changes to a populated value, replace an unchanged part number only if there is no item manufacturer record matching the new combination. Use the new lookup result or keep the old number when empty. Ignore new rows and manual number edits.

**Conditions**

- For a saved line whose manufacturer changes to a populated value, replace an unchanged part number only if there is no item manufacturer record matching the new combination.
- Use the new lookup result or keep the old number when empty.

**Steps**

1. For a saved line whose manufacturer changes to a populated value, replace an unchanged part number only if there is no item manufacturer record matching the new combination.
2. Use the new lookup result or keep the old number when empty.
3. Ignore new rows and manual number edits.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L102–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L102-L128) `BuyingController.set_manufacturer_part_no`

---

<a id="e-acc-pinv-je-327"></a>

### E-ACC-PINV-JE-327 · Supplier invoice hold

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Skip returns and blank supplier. A flagged supplier hold for Invoices or All is active indefinitely without release and otherwise only until the day before release. A payments-only hold does not block this check.

**Conditions**

- Skip returns and blank supplier.
- A flagged supplier hold for Invoices or All is active indefinitely without release and otherwise only until the day before release.
- A payments-only hold does not block this check.

**Refused when**

- An active invoice hold identifies the blocked supplier and prevents saving.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L325–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L325-L325) `AccountsController.validate`; [accounts_controller.py L210–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L225) `<module>`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_for_blocked_supplier`, `TestPurchaseInvoice.test_purchase_invoice_for_blocked_supplier_invoice`, `TestPurchaseInvoice.test_purchase_invoice_for_blocked_supplier_payment`, `TestPurchaseInvoice.test_purchase_invoice_for_supplier_released_today`, `TestPurchaseInvoice.test_purchase_invoice_for_blocked_supplier_payment_past_date`, `TestPurchaseInvoice.test_return_purchase_invoice_is_not_affected_by_hold_validations`

---

<a id="e-acc-pinv-je-328"></a>

### E-ACC-PINV-JE-328 · Invoice conversion

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Require a company currency and truthy conversion rate. For matching currencies require numeric unity. A foreign rate of unity warns without blocking.

**Conditions**

- Require a company currency and truthy conversion rate.
- For matching currencies require numeric unity.
- A foreign rate of unity warns without blocking.

**Refused when**

- Missing company currency requires configuring it.
- A zero or missing rate requires a conversion rate.
- Local currency requires a unit rate.

**Edge cases**

- A foreign rate of unity warns but does not block this check.

**Evidence** [purchase_invoice.py L319–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L319-L319) `PurchaseInvoice.validate`; [accounts_controller.py L3569–3583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3569-L3583) `AccountsController.check_conversion_rate`

**Tests cited** `TestPurchaseInvoice.test_multi_currency_gle`

---

<a id="e-acc-pinv-je-329"></a>

### E-ACC-PINV-JE-329 · Order status gate

`validation` · trigger `validate,on_cancel` · applies to Purchase Invoice · confidence high

Skip returns. Gather distinct orders from rows with an order but without receipt. Check statuses in bulk and collect failures in first-occurrence order.

**Conditions**

- Skip returns.
- Gather distinct orders from rows with an order but without receipt.

**Refused when**

- Closed or held orders prevent processing and are listed with their status.

**Evidence** [purchase_invoice.py L322–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L322-L322) `PurchaseInvoice.validate`; [purchase_invoice.py L2103–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2103-L2103) `PurchaseInvoice.on_cancel`; [buying_controller.py L1848–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1848-L1854) `BuyingController.check_purchase_order_on_hold_or_close`; [stock_controller.py L2859–2894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2894) `StockController.check_for_on_hold_or_closed_status`

---

<a id="e-acc-pinv-je-331"></a>

### E-ACC-PINV-JE-331 · Rate control

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Rate maintenance (`maintain_same_rate` in Buying Settings) is checked during validation on invoices that are not returns, and it is skipped for internal transfers. For each linked order and receipt line the absolute difference between the two rates is rounded at the precision of the line rate. A difference of 0.01 or more raises a warning when the configured action is not Stop; under Stop the invoice is refused with all mismatched rows listed, unless the user holds the override role, in which case nothing is shown. The compared rates are shown only to users with access to the source.

**Conditions**

- When rate maintenance applies to nonreturns skip internal transfers.
- For each linked order and receipt row compare the absolute rate difference rounded to line rate precision.
- At or above 0.01 warn for non-Stop actions.
- Stop is silent for users with override role.
- Show compared rates only with source access.

**Settings**

- Buying Settings `maintain_same_rate` enables checking, `maintain_same_rate_action` sets severity and `role_to_override_stop_action` permits override.

**Refused when**

- Stop without override blocks the invoice with a list of mismatched rows.

**Edge cases**

- An authorized override suppresses the stop without producing a warning.

**Evidence** [purchase_invoice.py L613–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L613-L619) `PurchaseInvoice.validate_with_previous_doc`; [transaction_base.py L170–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L219) `<module>`; [purchase_invoice.py L324–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L324-L324) `PurchaseInvoice.validate`; [transaction_base.py L170–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L211) `TransactionBase.validate_rate_with_reference_doc`; [buying_settings.json L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L91-L95) `<module>`; [buying_settings.json L124–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L124-L137) `<module>`

---

<a id="e-acc-pinv-je-332"></a>

### E-ACC-PINV-JE-332 · Whole units

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Check invoice and stock units separately for disabled units. Cache whole-unit classifications by distinct sorted nonblank units. For each classified row skip zero quantity, otherwise round the corresponding quantity at field precision before comparing with its integer part.

**Conditions**

- For each classified row skip zero quantity, otherwise round the corresponding quantity at field precision before comparing with its integer part.

**Settings**

- UOM `must_be_whole_number` activates fraction checking.

**Refused when**

- Disabled units are listed and rejected.
- A remaining fraction identifies row and unit and requires whole quantities or relaxed unit policy.

**Evidence** [purchase_invoice.py L325–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L325-L326) `PurchaseInvoice.validate`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `<module>`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

---

<a id="e-acc-pinv-je-333"></a>

### E-ACC-PINV-JE-333 · Deferred periods

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On nonreturns clear all service dates and deferred account on nondeferred items. Deferred rows require both service bounds, nondecreasing dates and service end on or after posting. Returns skip these checks.

**Conditions**

- Deferred rows require both service bounds, nondecreasing dates and service end on or after posting.
- Returns skip these checks.

**Refused when**

- Missing bounds require both dates.
- Start after end requires correcting date order.
- End before invoice posting must be extended.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L334) `AccountsController.validate`; [accounts_controller.py L771–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L771-L806) `<module>`

**Tests cited** `TestPurchaseInvoice.test_deferred_expense_via_journal_entry`

---

<a id="e-acc-pinv-je-334"></a>

### E-ACC-PINV-JE-334 · Deferred defaults and subscription

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Fill missing deferred expense accounts for enabled rows using the corresponding company default. Separately require a populated subscription range to be chronological, allowing identical dates.

**Conditions**

- Fill missing deferred expense accounts for enabled rows using the corresponding company default.
- Separately require a populated subscription range to be chronological, allowing identical dates.

**Refused when**

- Missing both row and default account requires configuring deferred expense.
- An end before start requires a valid repeat period.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L387–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L387-L387) `AccountsController.validate`; [accounts_controller.py L746–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L746-L769) `<module>`; [buying_controller.py L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L75-L75) `BuyingController.validate`

**Tests cited** `TestPurchaseInvoice.test_deferred_expense_via_journal_entry`

---

<a id="e-acc-pinv-je-335"></a>

### E-ACC-PINV-JE-335 · Return payable

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For returns linked to an original invoice require the same `credit_to` account. A standalone return bypasses this test.

**Conditions**

- For returns linked to an original invoice require the same `credit_to` account.

**Refused when**

- A differing account requires selecting the named original payable.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L372–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L372-L372) `AccountsController.validate`; [accounts_controller.py L731–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L731-L744) `AccountsController.validate_return_against_account`

**Tests cited** `TestPurchaseInvoice.test_debit_note_with_account_mismatch`

---

<a id="e-acc-pinv-je-336"></a>

### E-ACC-PINV-JE-336 · Advance cleanup

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Before cleanup check every advance for type and name. Later retain in memory only rows whose allocated amount is neither zero, null nor empty. Delete stored zero allocations for this parent and field.

**Conditions**

- Before cleanup check every advance for type and name.
- Later retain in memory only rows whose allocated amount is neither zero, null nor empty.

**Refused when**

- Incomplete references report affected rows and require payment or journal references.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [purchase_invoice.py L321–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L321-L321) `PurchaseInvoice.validate`; [accounts_controller.py L374–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L374-L383) `AccountsController.validate`; [accounts_controller.py L1874–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1874-L1882) `AccountsController.clear_unallocated_advances`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_advance`, `TestPurchaseInvoice.test_invoice_with_advance_and_multi_payment_terms`

---

<a id="e-acc-pinv-je-337"></a>

### E-ACC-PINV-JE-337 · Totals and schedules

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

After totals with advances validate applied pricing on save and submit. Nonreturns require nonnegative base total. Validate returns then clear terms template and schedule on returns, paid or opening invoices. Returns stop schedule processing there. Others validate schedule dates, set schedule and due date and check schedule value and due date unless ignoring default terms, then validate advances. For automatic advance allocation on unpaid purchases, empty the advances, calculate totals, fetch fresh allocations and recalculate only if any were added. Other invoices calculate once in this step.

**Conditions**

- After totals with advances validate applied pricing on save and submit.
- Nonreturns require nonnegative base total.
- Others validate schedule dates, set schedule and due date and check schedule value and due date unless ignoring default terms, then validate advances.

**Refused when**

- A negative base grand total on an ordinary invoice requires correction.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L355–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L366) `AccountsController.validate`; [accounts_controller.py L286–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L286-L301) `AccountsController.is_negative_grand_total_allowed`; [accounts_controller.py L808–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L834–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L837) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L1017–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1017-L1034) `AccountsController.calculate_taxes_and_totals_with_advances`

**Tests cited** `TestPurchaseInvoice.test_duplicate_due_date_in_terms`, `TestPurchaseInvoice.test_payment_term_outstanding_without_invoice_portion`

---

<a id="e-acc-pinv-je-338"></a>

### E-ACC-PINV-JE-338 · Paid invoice defaults

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Clear both payment amounts when unpaid. For paid purchases require cash or bank. On returns with grand total above paid amount replace paid by grand total at paid precision. Otherwise for zero payment and nonzero outstanding default from outstanding, dividing by conversion rate only for differing party and invoice currencies. Round at paid precision and deduct the amount converted back to party currency from outstanding at outstanding precision only in that default branch.

**Conditions**

- Clear both payment amounts when unpaid.
- For paid purchases require cash or bank.
- On returns with grand total above paid amount replace paid by grand total at paid precision.
- Otherwise for zero payment and nonzero outstanding default from outstanding, dividing by conversion rate only for differing party and invoice currencies.
- Round at paid precision and deduct the amount converted back to party currency from outstanding at outstanding precision only in that default branch.

**Steps**

1. Clear both payment amounts when unpaid.
2. For paid purchases require cash or bank.
3. On returns with grand total above paid amount replace paid by grand total at paid precision.
4. Otherwise for zero payment and nonzero outstanding default from outstanding, dividing by conversion rate only for differing party and invoice currencies.
5. Round at paid precision and deduct the amount converted back to party currency from outstanding at outstanding precision only in that default branch.

**Refused when**

- Paid mode without a cash or bank ledger prevents creating the payment.

**Formula**

`base_paid_amount` = round(`paid_amount` × `conversion_rate`, base paid precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L390–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L390-L391) `AccountsController.validate`; [accounts_controller.py L952–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L952-L995) `<module>`

**Tests cited** `TestPurchaseInvoice.test_is_paid_default_paid_amount_is_in_invoice_currency`

---

<a id="e-acc-pinv-je-339"></a>

### E-ACC-PINV-JE-339 · Party currency outstanding

`calculation` · trigger `called-by:calculate_outstanding_amount` · applies to Purchase Invoice · confidence high

Zero outstanding for internal invoices or linked non-point-of-sale returns without self updating. Otherwise round totals, advances, write-off and payment and convert write-off to base. Prefer nonzero rounded total to grand total, using base totals, base write-off and base paid when party and invoice currencies differ. Subtract advances and write-off at corresponding grand total precision before subtracting payment at outstanding precision.

**Conditions**

- Zero outstanding for internal invoices or linked non-point-of-sale returns without self updating.
- Otherwise round totals, advances, write-off and payment and convert write-off to base.
- Prefer nonzero rounded total to grand total, using base totals, base write-off and base paid when party and invoice currencies differ.
- Subtract advances and write-off at corresponding grand total precision before subtracting payment at outstanding precision.

**Steps**

1. Zero outstanding for internal invoices or linked non-point-of-sale returns without self updating.
2. Otherwise round totals, advances, write-off and payment and convert write-off to base.
3. Prefer nonzero rounded total to grand total, using base totals, base write-off and base paid when party and invoice currencies differ.
4. Subtract advances and write-off at corresponding grand total precision before subtracting payment at outstanding precision.

**Formula**

`outstanding_amount` = round(round(chosen total − `total_advance` − chosen write-off) − chosen payment).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [accounts_controller.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L356) `AccountsController.validate`; [taxes_and_totals.py L1243–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1243-L1319) `<module>`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_advance`, `TestPurchaseInvoice.test_is_paid_default_paid_amount_is_in_invoice_currency`, `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`

---

<a id="e-acc-pinv-je-340"></a>

### E-ACC-PINV-JE-340 · Standalone debit note pricing

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

On stock-updating returns without an original, fill a missing supplier from the first item with a company item default or failing that its group default. Apply buying list and currency defaults before processing nonpositive rates only. A missing unit becomes purchase or stock unit and forces conversion lookup, rejecting a missing conversion for stock. Use one for stock unit, otherwise the supplied nonzero factor or the first matching item or variant-template conversion with the same stock unit ordered by variant-parent flag, then general conversion or unity. Request incoming valuation by item, warehouse, posting date and time, bundle, company, voucher and row with quantity times factor rounded at stock quantity precision and missing-rate errors suppressed. Prefer invoice then supplier then company currency. Use one locally or the invoice rate or one abroad. Round valuation times factor divided by that rate at row rate precision. Reject a positive valuation rounded to zero, otherwise clear both discounts and margin value.

**Conditions**

- Only an unlinked return updating stock enters this path.
- Only nonpositive rates are replaced.
- Missing-unit resolution is strict for stock.
- A positive valuation producing a zero price fails.

**Refused when**

- Missing required unit conversion prevents resolving the default unit.
- Positive valuation rounding to zero requires higher precision or manual rate.

**Edge cases**

- A positive valuation can still yield a zero price after rounding.

**Formula**

rate = round(`valuation_rate` × `conversion_factor` / `exchange_rate`, row rate precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L501–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L501-L567) `<module>`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [buying_controller.py L621–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L621-L634) `BuyingController.set_supplier_from_item_default`; [accounts_controller.py L1275–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1275-L1317) `AccountsController.set_price_list_currency`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [utils.py L415–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L482) `_get_incoming_rate`; [utils.py L511–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L532) `_get_incoming_rate`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_for_standalone_debit_note`, `TestPurchaseInvoice.test_standalone_debit_note_rate_is_in_the_row_uom`, `TestPurchaseInvoice.test_standalone_debit_note_rate_rounding_to_zero_is_rejected`, `TestPurchaseInvoice.test_standalone_debit_note_rate_is_in_the_invoice_currency`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-341"></a>

### E-ACC-PINV-JE-341 · Authorization precedence

`permission` · trigger `on_submit` · applies to Purchase Invoice · confidence high

With authorization rules present evaluate noncancelled purchase invoice rules matching company or blank company. Consider user-specific bases first, then remaining role bases then global bases, retaining item and group bases at each stage. This caller passes no document object, so item loops do not run. Grand Total uses `base_grand_total` and average and customer discount checks receive zero.

**Conditions**

- With authorization rules present evaluate noncancelled purchase invoice rules matching company or blank company.

**Evidence** [purchase_invoice.py L994–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L994-L996) `PurchaseInvoice.on_submit`; [authorization_control.py L122–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L122-L162) `<module>`; [authorization_control.py L163–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L163-L242) `AuthorizationControl.validate_approving_authority`

---

<a id="e-acc-pinv-je-342"></a>

### E-ACC-PINV-JE-342 · Approval thresholds

`permission` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Within a selected nonitem basis find noncancelled thresholds at or below the tested value, preferring company over blank company. Skip if none. Seek approvers at the maximum qualifying threshold or at thresholds above the tested value, again preferring company. Accept any matching role or user.

**Conditions**

- Skip if none.

**Refused when**

- If neither user nor role qualifies, report exceeded basis and permitted approvers.

**Evidence** [purchase_invoice.py L994–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L994-L996) `PurchaseInvoice.on_submit`; [authorization_control.py L23–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L23-L64) `<module>`; [authorization_control.py L95–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L95-L121) `<module>`

---

<a id="e-acc-pinv-je-343"></a>

### E-ACC-PINV-JE-343 · Purchase withholding gate

`state` · trigger `validate` · applies to Purchase Invoice · confidence medium

Initialize supplier withholding and clear existing marked tax amounts, discounted base and fixed base override. If `apply_tds` is off, opening is Yes or categories are absent clear withholding entries. Otherwise invoke withholding calculation with invoice conversion rate or unity.

**Conditions**

- If `apply_tds` is off, opening is Yes or categories are absent clear withholding entries.
- Otherwise invoke withholding calculation with invoice conversion rate or unity.

**Steps**

1. Initialize supplier withholding and clear existing marked tax amounts, discounted base and fixed base override.
2. If `apply_tds` is off, opening is Yes or categories are absent clear withholding entries.
3. Otherwise invoke withholding calculation with invoice conversion rate or unity.

**Open questions**

- How are applicable categories, thresholds and adjustments calculated in the shared withholding engine?

**Evidence** [purchase_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L355-L355) `PurchaseInvoice.validate`; [tax_withholding_entry.py L1168–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1168-L1205) `<module>`

**Tests cited** `TestPurchaseInvoice.test_purchase_gl_with_tax_withholding_tax`

---

<a id="e-acc-pinv-je-344"></a>

### E-ACC-PINV-JE-344 · Withholding lifecycle

`state` · trigger `on_submit,on_cancel` · applies to Purchase Invoice, Journal Entry · confidence high

On purchase invoice or journal submission process withholding adjustments per entry. On cancellation clear each entry's previous references and recalculate its status.

**Conditions**

- On purchase invoice or journal submission process withholding adjustments per entry.
- On cancellation clear each entry's previous references and recalculate its status.

**Steps**

1. On purchase invoice or journal submission process withholding adjustments per entry.
2. On cancellation clear each entry's previous references and recalculate its status.

**Evidence** [purchase_invoice.py L983–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L983-L983) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2101–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2101-L2101) `PurchaseInvoice.on_cancel`; [journal_entry.py L224–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L224-L224) `JournalEntry.on_submit`; [journal_entry.py L334–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L334-L334) `JournalEntry.on_cancel`; [tax_withholding_entry.py L1157–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1157-L1167) `<module>`

**Tests cited** `TestPurchaseInvoice.test_purchase_gl_with_tax_withholding_tax`

---

<a id="e-acc-pinv-je-345"></a>

### E-ACC-PINV-JE-345 · Shift service periods

`calculation` · trigger `on_recurring` · applies to Purchase Invoice · confidence high

Require both old and new period bounds. Pair items strictly by position, shifting populated start and end dates. Map old period end to new end. For frequencies outside the month map use day offset, otherwise shift whole months preserving month ends and cap dates originally before old end at new end. If resulting end precedes start set end one day after new period end.

**Conditions**

- Require both old and new period bounds.
- For frequencies outside the month map use day offset, otherwise shift whole months preserving month ends and cap dates originally before old end at new end.
- If resulting end precedes start set end one day after new period end.

**Steps**

1. Require both old and new period bounds.
2. Pair items strictly by position, shifting populated start and end dates.
3. Map old period end to new end.
4. For frequencies outside the month map use day offset, otherwise shift whole months preserving month ends and cap dates originally before old end at new end.
5. If resulting end precedes start set end one day after new period end.

**Refused when**

- Unequal item counts cause strict pairing failure.

**Edge cases**

- An item count mismatch prevents position-by-position pairing.

**Formula**

Month offset = year difference × 12 + month difference between period starts.

**Evidence** [purchase_invoice.py L2280–2283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2280-L2283) `PurchaseInvoice.on_recurring`; [accounts_controller.py L840–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L840-L886) `AccountsController.shift_service_dates`

---

<a id="e-acc-pinv-je-346"></a>

### E-ACC-PINV-JE-346 · Return header

`integration` · trigger `called-by:make_debit_note` · applies to Purchase Invoice · confidence high

For a submitted purchase invoice map rows with accepted or rejected quantity, bill of materials and zero valuation permission. Initially copy serial and batch, then clear both on bundled rows without legacy mode or with no serial and either no batch or a serialized item. Enable legacy mode for unbundled numbers and replace tracked legacy serial lists separately with nonempty differences after submitted linked returns. Mark the return, link the source, suppress pricing and empty the rules, warehouse default, advances, automatic allocation, payment terms and schedule. Select the debit note heading, copy withholding group and threshold choice, negate Actual taxes and both paid amounts, and negate the source discount only for a populated target discount. Recalculate taxes and totals.

**Conditions**

- The ordinary debit note endpoint requires a submitted invoice.
- Only rows with accepted or rejected quantity qualify.
- Discount reversal tests the target.

**Refused when**

- Mapping requires a submitted source invoice.

**Evidence** [purchase_invoice.py L2416–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2416-L2420) `make_debit_note`; [sales_and_purchase_return.py L846–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L846-L852) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L862–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L862-L880) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L913–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L913-L929) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L1155–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1193) `make_return_doc`; [sales_and_purchase_return.py L1071–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1150) `make_return_doc.update_item`; [sales_and_purchase_return.py L942–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L945) `make_return_doc.update_item`; [sales_and_purchase_return.py L998–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L998-L1025) `make_return_doc.update_item`

**Tests cited** `TestPurchaseInvoice.test_stock_return_after_a_debit_note_without_update_stock_takes_back_its_own_qty`, `TestPurchaseInvoice.test_debit_note`

**Audit** round 1: inaccurate

---

<a id="e-acc-pinv-je-347"></a>

### E-ACC-PINV-JE-347 · Return line units

`calculation` · trigger `called-by:make_debit_note` · applies to Purchase Invoice · confidence high

Subtract earlier stock-unit returns separately from accepted and rejected source quantities converted at source factor or unity. For nonstock units require representability after quantity rounding, whole-unit compliance and round-trip equality at stock precision. If either fails divide rate, list rate, discount, margin-inclusive rate and amount-type margin by factor at respective precisions and switch to stock unit at unity. Negate remaining quantities divided by target factor or unity at their precisions. Retain order, receipt, rejected warehouse, source row and withholding links.

**Conditions**

- The caller requests a Purchase Invoice debit note under [E-ACC-PINV-JE-296](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-296).
- For nonstock units require representability after quantity rounding, whole-unit compliance and round-trip equality at stock precision.
- If either fails divide rate, list rate, discount, margin-inclusive rate and amount-type margin by factor at respective precisions and switch to stock unit at unity.

**Steps**

1. Subtract earlier stock-unit returns separately from accepted and rejected source quantities converted at source factor or unity.
2. For nonstock units require representability after quantity rounding, whole-unit compliance and round-trip equality at stock precision.
3. If either fails divide rate, list rate, discount, margin-inclusive rate and amount-type margin by factor at respective precisions and switch to stock unit at unity.
4. Negate remaining quantities divided by target factor or unity at their precisions.
5. Retain order, receipt, rejected warehouse, source row and withholding links.

**Formula**

`received_qty` = round(qty + `rejected_qty`, received precision). `stock_qty` equals prior returned stock quantity minus source stock quantity.

**Evidence** [purchase_invoice.py L2416–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2416-L2420) `make_debit_note`; [sales_and_purchase_return.py L784–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L825) `<module>`; [sales_and_purchase_return.py L998–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L998-L1024) `make_return_doc.update_item`

**Tests cited** `TestPurchaseInvoice.test_stock_return_after_a_debit_note_without_update_stock_takes_back_its_own_qty`, `TestPurchaseInvoice.test_partial_debit_note_against_a_receipt_sets_received_qty_from_its_qty`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_in_another_uom`

---

<a id="e-acc-pinv-je-348"></a>

### E-ACC-PINV-JE-348 · Return serials

`defaulting` · trigger `called-by:make_debit_note` · applies to Purchase Invoice · confidence high

Clear legacy numbers for a bundle without legacy mode. Enable legacy mode for serial or batch without bundle. For bundles in legacy mode disable and clear if missing serial and either batch missing or item serialized. For tracked coded legacy rows subtract previously returned serial sets separately for accepted and rejected using submitted returns linked to this invoice and line. Assign nonempty differences joined by newline without sorting.

**Conditions**

- The caller requests a Purchase Invoice debit note under [E-ACC-PINV-JE-296](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-296).
- Clear legacy numbers for a bundle without legacy mode.
- Enable legacy mode for serial or batch without bundle.
- For bundles in legacy mode disable and clear if missing serial and either batch missing or item serialized.
- Assign nonempty differences joined by newline without sorting.

**Steps**

1. Clear legacy numbers for a bundle without legacy mode.
2. Enable legacy mode for serial or batch without bundle.
3. For bundles in legacy mode disable and clear if missing serial and either batch missing or item serialized.
4. For tracked coded legacy rows subtract previously returned serial sets separately for accepted and rejected using submitted returns linked to this invoice and line.
5. Assign nonempty differences joined by newline without sorting.

**Edge cases**

- When every serial number of a line was already returned the difference is empty and nothing is assigned, so the list copied from the source line stays on the return row.

**Evidence** [purchase_invoice.py L2416–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2416-L2420) `make_debit_note`; [sales_and_purchase_return.py L1071–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1150) `make_return_doc`

**Tests cited** `TestPurchaseInvoice.test_rejected_serial_no`, `TestPurchaseInvoice.test_purchase_invoice_with_use_serial_batch_field_for_rejected_qty`

---

<a id="e-acc-pinv-je-349"></a>

### E-ACC-PINV-JE-349 · Sales counterpart eligibility

`validation` · trigger `called-by:make_inter_company_sales_invoice` · applies to Purchase Invoice · confidence high

Use supplier's represented company and enabled internal customers representing the source company. With multiple choices prefer the customer linked to company address or fallback shipping address, otherwise the first. Require a dual-use price list except on internal transfers. After mapping check existing header counterpart and surviving items.

**Conditions**

- The caller maps a purchase invoice to its sales counterpart under [E-ACC-PINV-JE-298](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-298).
- With multiple choices prefer the customer linked to company address or fallback shipping address, otherwise the first.
- Require a dual-use price list except on internal transfers.
- After mapping check existing header counterpart and surviving items.

**Refused when**

- No representative requires an internal customer.
- An incompatible buying price list must allow selling too.
- Missing resolved party requires a customer.
- An existing counterpart prevents another sales invoice.
- No items reports that source lines are exhausted.

**Evidence** [purchase_invoice.py L2441–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2441-L2445) `make_inter_company_sales_invoice`; [sales_invoice.py L3172–3213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3172-L3213) `<module>`; [sales_invoice.py L3216–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3216-L3240) `<module>`; [sales_invoice.py L3456–3472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3456-L3472) `make_inter_company_transaction`

---

<a id="e-acc-pinv-je-350"></a>

### E-ACC-PINV-JE-350 · Sales counterpart fields

`integration` · trigger `called-by:make_inter_company_sales_invoice` · applies to Purchase Invoice · confidence high

Map a submitted invoice with positive quantities and source rate, excluding income, expense, center and warehouse defaults. With stock update map source to target warehouse and retain batch and serial. Enable legacy fields for identifiers without bundle and clear foreign tax templates. Set reference, clear inapplicable terms, use resolved company and customer and buying list as selling list. Use supplier address for linked company and shipping address for both linked customer addresses. Update taxes, reset both exchange rates to zero, run defaults and set purchase references.

**Conditions**

- The caller maps a purchase invoice to its sales counterpart under [E-ACC-PINV-JE-298](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-298).
- Map a submitted invoice with positive quantities and source rate, excluding income, expense, center and warehouse defaults.
- With stock update map source to target warehouse and retain batch and serial.
- Enable legacy fields for identifiers without bundle and clear foreign tax templates.

**Steps**

1. Map a submitted invoice with positive quantities and source rate, excluding income, expense, center and warehouse defaults.
2. With stock update map source to target warehouse and retain batch and serial.
3. Enable legacy fields for identifiers without bundle and clear foreign tax templates.
4. Set reference, clear inapplicable terms, use resolved company and customer and buying list as selling list.
5. Use supplier address for linked company and shipping address for both linked customer addresses.
6. Update taxes, reset both exchange rates to zero, run defaults and set purchase references.

**Refused when**

- A draft or cancelled source fails submitted-source mapping.

**Evidence** [purchase_invoice.py L2441–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2441-L2445) `make_inter_company_sales_invoice`; [sales_invoice.py L3262–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3262-L3298) `make_inter_company_transaction`; [sales_invoice.py L3346–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3388) `make_inter_company_transaction`; [sales_invoice.py L3403–3455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3403-L3455) `make_inter_company_transaction`

---

<a id="e-acc-pinv-je-351"></a>

### E-ACC-PINV-JE-351 · Receipt tax merge

`integration` · trigger `called-by:make_purchase_receipt` · applies to Purchase Invoice · confidence high

When merging, add each source tax's discounted transaction and base values to every target row matching head and cost center. If unmatched append as Actual with discounted amounts, no print inclusion or recomputation and cleared index and dependency. Map details only where both original item identity and tax link resolve, retaining rate, amount and taxable amount.

**Conditions**

- When merging, add each source tax's discounted transaction and base values to every target row matching head and cost center.
- If unmatched append as Actual with discounted amounts, no print inclusion or recomputation and cleared index and dependency.
- Map details only where both original item identity and tax link resolve, retaining rate, amount and taxable amount.
- The user can request merging from the multiple-document selection dialog.

**Steps**

1. When merging, add each source tax's discounted transaction and base values to every target row matching head and cost center.
2. If unmatched append as Actual with discounted amounts, no print inclusion or recomputation and cleared index and dependency.
3. Map details only where both original item identity and tax link resolve, retaining rate, amount and taxable amount.

**Edge cases**

- Multiple matching target charges each receive the same source increment.

**Open questions**

- A matching row that is percentage based may be recomputed by the later total calculation, discarding the added amount; this depends on the tax calculator.

**Evidence** [purchase_invoice.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2467-L2471) `make_purchase_receipt`; [purchase_invoice.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2467-L2471) `make_purchase_receipt.set_missing_values`; [accounts_controller.py L5508–5548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5508-L5548) `merge_taxes`; [utils.js L1206–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1206-L1213) `<module>`

---

<a id="e-acc-pinv-je-352"></a>

### E-ACC-PINV-JE-352 · Revaluation dashboard

`integration` · trigger `client` · applies to Exchange Rate Revaluation · confidence high

Use `reference_name` to navigate from exchange revaluations to associated journal entries.

**Evidence** [exchange_rate_revaluation_dashboard.py L1–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation_dashboard.py#L1-L2) `get_data`

---

<a id="e-acc-pinv-je-353"></a>

### E-ACC-PINV-JE-353 · Discount dashboard

`integration` · trigger `client` · applies to Invoice Discounting · confidence high

Link sales invoices through the invoices table's `sales_invoice` field and expose payments and journals by `reference_name`.

**Evidence** [invoice_discounting_dashboard.py L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting_dashboard.py#L4-L12) `get_data`

---

<a id="e-acc-pinv-je-354"></a>

### E-ACC-PINV-JE-354 · Purchase dashboard

`integration` · trigger `client` · applies to Purchase Invoice · confidence high

Link orders and receipts by item references. Use `reference_name` for journals, payments and requests, `receipt_document` for landed costs, `return_against` for returns and `reference_document` for repetition. Include assets using `purchase_invoice`.

**Steps**

1. Link orders and receipts by item references.
2. Use `reference_name` for journals, payments and requests, `receipt_document` for landed costs, `return_against` for returns and `reference_document` for repetition.
3. Include assets using `purchase_invoice`.

**Evidence** [purchase_invoice_dashboard.py L4–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice_dashboard.py#L4-L28) `get_data`

---

<a id="e-acc-pinv-je-355"></a>

### E-ACC-PINV-JE-355 · Share class dashboard

`integration` · trigger `client` · applies to Share Type · confidence high

Display linked share transfers and holders using the `share_type` relationship.

**Evidence** [share_type_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type_dashboard.py#L4-L8) `get_data`

---

<a id="e-acc-pinv-je-356"></a>

### E-ACC-PINV-JE-356 · Holder dashboard

`integration` · trigger `client` · applies to Shareholder · confidence high

The holder dashboard links to transfers by `to_shareholder`, so the relation is oriented toward the recipient.

**Evidence** [shareholder_dashboard.py L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder_dashboard.py#L1-L6) `get_data`

---

<a id="e-acc-pinv-je-357"></a>

### E-ACC-PINV-JE-357 · Accepted stock quantity

`calculation` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

For stock updates refresh ordered and reserved quantities then process stock items. For nonreturns and bundled rows use rounded stock quantity. Unbundled return cancellation uses posted quantity. Otherwise compute remaining posted stock from original and other submitted linked rows, flooring at zero, and remaining unrounded movements including rejects in the warehouse but excluding nonstock updates. Replay earlier current rows. Without original movement use normal rounded conversion, otherwise consume all posted remainder when the running unrounded remainder rounds to zero or below after this row and cap other returns at available stock.

**Conditions**

- Otherwise compute remaining posted stock from original and other submitted linked rows, flooring at zero, and remaining unrounded movements including rejects in the warehouse but excluding nonstock updates.
- Without original movement use normal rounded conversion, otherwise consume all posted remainder when the running unrounded remainder rounds to zero or below after this row and cap other returns at available stock.

**Steps**

1. For stock updates refresh ordered and reserved quantities then process stock items.
2. For nonreturns and bundled rows use rounded stock quantity.
3. Unbundled return cancellation uses posted quantity.
4. Otherwise compute remaining posted stock from original and other submitted linked rows, flooring at zero, and remaining unrounded movements including rejects in the warehouse but excluding nonstock updates.
5. Replay earlier current rows.
6. Without original movement use normal rounded conversion, otherwise consume all posted remainder when the running unrounded remainder rounds to zero or below after this row and cap other returns at available stock.

**Formula**

Normal movement = round(qty × `conversion_factor`, `stock_qty` precision). Capped movement = maximum of normal signed movement and negative remaining posted stock.

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2122) `PurchaseInvoice.on_cancel`; [buying_controller.py L1679–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1679-L1694) `BuyingController.update_stock_ledger`; [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [stock_controller.py L1449–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1477) `<module>`; [stock_controller.py L1479–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1479-L1542) `StockController.get_row_left_to_return`

**Tests cited** `TestPurchaseInvoice.test_stock_return_after_a_debit_note_without_update_stock_takes_back_its_own_qty`, `TestPurchaseInvoice.test_update_stock_and_purchase_return`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_in_another_uom`

---

<a id="e-acc-pinv-je-358"></a>

### E-ACC-PINV-JE-358 · Source quantity

`calculation` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

On stock updates start with accepted stock units under [E-ACC-PINV-JE-357](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-357). For an internal receipt with nonzero separately rounded rejected stock include rejects and round the combined conversion once, except when only the accepted bundle exists. Cap only internal receipts with neither bundle and a purchase receipt item link on returns or delivery note item otherwise. Use the earliest created source movement by detail and warehouse, negative on ordinary receipts and positive on returns. On cancellation negate the active movement or retain computed quantity if absent. Otherwise negate a matching cancelled movement if nonzero, then only in its absence apply the positive remaining-capacity limits in [E-ACC-PINV-JE-728](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-728).

**Conditions**

- Stock update is enabled.
- Internal caps require the directional detail link and neither bundle.
- Cancellation precedes repost recovery and fresh allocation.

**Open questions**

- The standard Purchase Invoice Item definition appears to declare neither of the two transit link fields that select the capped branch, so whether the cap is ever reached for this document without site customisation was not established.

**Formula**

Combined source = round((qty + `rejected_qty`) × `conversion_factor`, `stock_qty` precision).

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1414–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1423) `<module>`; [buying_controller.py L1434–1440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1434-L1440) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1458–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1458-L1467) `BuyingController.is_capped_in_transit`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L1414–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1467) `BuyingController.is_internal_receipt`; [buying_controller.py L1555–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1555-L1579) `BuyingController`; [stock_controller.py L1449–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1477) `StockController.get_return_stock_qty`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`, `TestPurchaseInvoice.test_internal_transfer_invoice_with_every_unit_rejected`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-359"></a>

### E-ACC-PINV-JE-359 · Stock movement order

`posting` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

When source quantity exists and destination exists or accepted quantity is zero, post source removal before accepted stock for ordinary submission and return cancellation if source is set. Use negative source quantity and recalculate. For accepted stock use valuation rate on receipt and recalculate for sourced rows or subcontracting with bill of materials or finished item. Returns use outgoing return rate unless serial valuation disabled, then zero. For regular cancellation or return submission append the source reversal after rejects, using return rate on internal returns.

**Conditions**

- When source quantity exists and destination exists or accepted quantity is zero, post source removal before accepted stock for ordinary submission and return cancellation if source is set.
- Use negative source quantity and recalculate.
- For accepted stock use valuation rate on receipt and recalculate for sourced rows or subcontracting with bill of materials or finished item.
- Returns use outgoing return rate unless serial valuation disabled, then zero.
- For regular cancellation or return submission append the source reversal after rejects, using return rate on internal returns.

**Steps**

1. When source quantity exists and destination exists or accepted quantity is zero, post source removal before accepted stock for ordinary submission and return cancellation if source is set.
2. Use negative source quantity and recalculate.
3. For accepted stock use valuation rate on receipt and recalculate for sourced rows or subcontracting with bill of materials or finished item.
4. Returns use outgoing return rate unless serial valuation disabled, then zero.
5. For regular cancellation or return submission append the source reversal after rejects, using return rate on internal returns.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Accepted warehouse | Source warehouse if supplied | Signed accepted and negated source quantities in stock units | Stock cancellation reverses movement signs |

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1685–1762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1685-L1762) `BuyingController.update_stock_ledger`; [buying_controller.py L1764–1792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1764-L1792) `BuyingController.update_stock_ledger`; [buying_controller.py L1810–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1820) `BuyingController.update_stock_ledger`

**Tests cited** `TestPurchaseInvoice.test_update_stock_and_purchase_return`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_that_rejected_everything`

---

<a id="e-acc-pinv-je-360"></a>

### E-ACC-PINV-JE-360 · Rejected stock movement

`posting` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

For nonzero rejects use their own warehouse and bundle. A saved row with source warehouse is valued. Otherwise require both rejected valuation and billing switches, using zero rate when excluded. If valued use valuation rate for internal transfer or zero accepted quantity and base net rate divided by factor or unity otherwise. Set incoming rate for ordinary movement or outgoing for returns and zero the opposite. Rejected valuation defaults off, while billing rejects defaults on. A persisted source warehouse bypasses both switches.

**Conditions**

- A saved row with source warehouse is valued.
- Otherwise require both rejected valuation and billing switches, using zero rate when excluded.
- If valued use valuation rate for internal transfer or zero accepted quantity and base net rate divided by factor or unity otherwise.

**Steps**

1. For nonzero rejects use their own warehouse and bundle.
2. A saved row with source warehouse is valued.
3. Otherwise require both rejected valuation and billing switches, using zero rate when excluded.
4. If valued use valuation rate for internal transfer or zero accepted quantity and base net rate divided by factor or unity otherwise.
5. Set incoming rate for ordinary movement or outgoing for returns and zero the opposite.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` jointly enable ordinary reject valuation.

**Formula**

Rejected units = round(`rejected_qty` × `conversion_factor`, `stock_qty` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Rejected warehouse on receipt | Rejected warehouse on return | Rounded stock units at rejected rate | Reverse stock quantities |

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1794–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1794-L1808) `BuyingController.update_stock_ledger`; [buying_controller.py L1017–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1017-L1024) `BuyingController.get_rejected_valuation_rate`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_settings.py L77–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L100) `<module>`; [buying_settings.json L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L141-L145) `<module>`; [buying_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L248-L254) `<module>`; [buying_settings.py L77–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L101) `is_rejected_material_valued`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_rejects_every_unit_of_a_row`, `TestPurchaseInvoice.test_return_of_a_stock_updating_invoice_that_rejected_every_unit`, `TestPurchaseInvoice.test_return_of_an_unvalued_fully_rejected_invoice`, `TestPurchaseInvoice.test_stock_updating_invoice_bills_the_rejected_quantity`, `TestPurchaseInvoice.test_rejected_material_is_reposted_after_the_setting_changes`, `TestPurchaseInvoice.test_rejected_material_is_not_valued_on_a_stock_updating_invoice`

---

<a id="e-acc-pinv-je-361"></a>

### E-ACC-PINV-JE-361 · Stock batch dispatch

`posting` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

Append any pending source reversal and legacy subcontract supplier warehouse entries before submitting movements with negative stock and landed-cost flags. For nonempty batches check stock closure and standard-cost date, mark closing outdated and invalidate future caches. For cancellation validate and mark original voucher cancelled, negate quantities and recover missing directional rates, clearing opposite rates when recovered. Skip zero movements. Update batch quantities and validate reservations after dispatch.

**Conditions**

- Append any pending source reversal and legacy subcontract supplier warehouse entries before submitting movements with negative stock and landed-cost flags.
- For cancellation validate and mark original voucher cancelled, negate quantities and recover missing directional rates, clearing opposite rates when recovered.
- Skip zero movements.
- Update batch quantities and validate reservations after dispatch.

**Steps**

1. Append any pending source reversal and legacy subcontract supplier warehouse entries before submitting movements with negative stock and landed-cost flags.
2. For nonempty batches check stock closure and standard-cost date, mark closing outdated and invalidate future caches.
3. For cancellation validate and mark original voucher cancelled, negate quantities and recover missing directional rates, clearing opposite rates when recovered.
4. Skip zero movements.
5. Update batch quantities and validate reservations after dispatch.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Positive warehouse movement | Negative warehouse movement | Signed stock units | Negate each original movement |

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1810–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1820) `BuyingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L275–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L307) `make_sl_entries`

**Tests cited** `TestPurchaseInvoice.test_auto_batch`, `TestPurchaseInvoice.test_update_stock_and_purchase_return`, `TestPurchaseInvoice.test_rejected_serial_no`

---

<a id="e-acc-pinv-je-362"></a>

### E-ACC-PINV-JE-362 · Future valuation repost

`automation` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

For stock updates on cancellation stop without any stock ledger history, otherwise force repost. On submit require force, later ledger rows found with update lock or queue requirement. Request unchanged entries be skipped. Create per-item reposts when enabled, falling back to accounting repost for forced submitted vouchers without resulting entries. Otherwise create voucher valuation repost.

**Conditions**

- For stock updates on cancellation stop without any stock ledger history, otherwise force repost.
- On submit require force, later ledger rows found with update lock or queue requirement.
- Create per-item reposts when enabled, falling back to accounting repost for forced submitted vouchers without resulting entries.
- Otherwise create voucher valuation repost.

**Steps**

1. For stock updates on cancellation stop without any stock ledger history, otherwise force repost.
2. On submit require force, later ledger rows found with update lock or queue requirement.
3. Request unchanged entries be skipped.
4. Create per-item reposts when enabled, falling back to accounting repost for forced submitted vouchers without resulting entries.
5. Otherwise create voucher valuation repost.

**Settings**

- Stock Reposting Settings `item_based_reposting` selects per-item work.

**Evidence** [purchase_invoice.py L1018–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1018-L1019) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2129–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2129-L2130) `PurchaseInvoice.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`

---

<a id="e-acc-pinv-je-363"></a>

### E-ACC-PINV-JE-363 · Shared ledger pipeline

`posting` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice, Journal Entry · confidence high

For nonempty noncancellation purchase and journal maps run new budget validation unless legacy mode, then dimension offsets, period and disabled checks. Distribute by cost center, merge if requested and normalize negative movements. For more than one surviving entry create payment ledger before saving general ledger, passing outstanding, advance and repost choices. Empty results do nothing. Cancellation sends the original map to reversal.

**Conditions**

- For nonempty noncancellation purchase and journal maps run new budget validation unless legacy mode, then dimension offsets, period and disabled checks.
- Distribute by cost center, merge if requested and normalize negative movements.
- For more than one surviving entry create payment ledger before saving general ledger, passing outstanding, advance and repost choices.

**Steps**

1. For nonempty noncancellation purchase and journal maps run new budget validation unless legacy mode, then dimension offsets, period and disabled checks.
2. Distribute by cost center, merge if requested and normalize negative movements.
3. For more than one surviving entry create payment ledger before saving general ledger, passing outstanding, advance and repost choices.
4. Empty results do nothing.
5. Cancellation sends the original map to reversal.

**Settings**

- Accounts Settings `use_legacy_budget_controller` suppresses the new budget check.

**Refused when**

- A single surviving row reports invalid ledger composition and asks to check accounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Obligation reductions | Obligation increases | Processed ledger amounts | Cancel payment ledger with general reversal |
| payment | Obligation reductions | Obligation increases | Processed ledger amounts | Cancel payment ledger with general reversal |

**Evidence** [purchase_invoice.py L1055–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1055-L1061) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_without_perpetual_inventory`, `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestJournalEntry.test_multi_currency`

---

<a id="e-acc-pinv-je-364"></a>

### E-ACC-PINV-JE-364 · Offset dimensions

`posting` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice, Journal Entry · confidence high

Select enabled dimensions with automatic balancing for the company and more than one distinct value across the map. For each original and each qualifying dimension append a copy using its offset account and currency. Clear party and against voucher identity. Reverse sides and divide base and transaction amounts independently by qualifying dimension count. Account amounts use divided base values. No eligible dimensions adds nothing.

**Conditions**

- Select enabled dimensions with automatic balancing for the company and more than one distinct value across the map.
- For each original and each qualifying dimension append a copy using its offset account and currency.
- No eligible dimensions adds nothing.

**Steps**

1. Select enabled dimensions with automatic balancing for the company and more than one distinct value across the map.
2. For each original and each qualifying dimension append a copy using its offset account and currency.
3. Clear party and against voucher identity.
4. Reverse sides and divide base and transaction amounts independently by qualifying dimension count.
5. Account amounts use divided base values.
6. No eligible dimensions adds nothing.

**Settings**

- Accounting Dimension Detail `automatically_post_balancing_accounting_entry` selects candidates and `offsetting_account` supplies ledger.

**Formula**

Offset debit = original credit / dimension count and offset credit = original debit / dimension count.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Offset for original credit | Offset for original debit | Equal shares across dimensions | Reverse with voucher |

**Evidence** [purchase_invoice.py L1055–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1055-L1061) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L73–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L138) `<module>`

**Tests cited** `TestPurchaseInvoice.test_offsetting_entries_for_accounting_dimensions`, `TestPurchaseInvoice.test_offsetting_entries_swap_transaction_currency_amounts`

---
