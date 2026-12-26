---
title: "E-STK-RCPT-DLV: rules 307 to 426"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 4 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-307"></a>

### E-STK-RCPT-DLV-307 · Residual valuation

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Skip fixed assets. Add outgoing rounded at base net precision to landed amount, supplied cost, item tax and invoice difference. Subtract stock difference then round at base net precision. For separately booked rejections subtract rejected stock difference afterwards without another explicit rounding.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Skip fixed assets.
- For separately booked rejections subtract rejected stock difference afterwards without another explicit rounding.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. Skip fixed assets.
2. Add outgoing rounded at base net precision to landed amount, supplied cost, item tax and invoice difference.
3. Subtract stock difference then round at base net precision.
4. For separately booked rejections subtract rejected stock difference afterwards without another explicit rounding.

**Edge cases**

- Skip fixed assets.

**Formula**

`divisional_loss` = rounded document valuation less stock change, minus separate rejected value

**Evidence** [purchase_receipt.py L717–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L717-L736) `PurchaseReceipt.make_item_gl_entries.make_divisional_loss_gl_entry`

**Tests cited** `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`, `TestPurchaseReceipt.test_rejected_material_is_valued_without_the_valuation_charges`

---

<a id="e-stk-rcpt-dlv-308"></a>

### E-STK-RCPT-DLV-308 · Residual account

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Debit nonzero difference with item or company center and item project. For Standard Cost from item then company use purchase price variance from item, group, brand then company. Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Debit nonzero difference with item or company center and item project.
- For Standard Cost from item then company use purchase price variance from item, group, brand then company.
- Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. Debit nonzero difference with item or company center and item project.
2. For Standard Cost from item then company use purchase price variance from item, group, brand then company.
3. Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.

**Refused when**

- Absent standard cost variance account requires item or company configuration.

**Edge cases**

- Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Variance or expense | Inward account counterpart | Signed residual in company currency | Reverse on cancellation |

**Evidence** [purchase_receipt.py L738–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L738-L756) `PurchaseReceipt.make_item_gl_entries.make_divisional_loss_gl_entry`; [purchase_receipt.py L864–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L864-L885) `PurchaseReceipt.get_divisional_loss_account`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entry`

---

<a id="e-stk-rcpt-dlv-309"></a>

### E-STK-RCPT-DLV-309 · Missing posting notice

`state` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

When neither earlier branch runs collect an unlisted warehouse with quantity or unlisted rejected warehouse if rejection valuation disabled, appending main warehouse preferentially. For surviving asset rows with landed cost refresh asset valuation.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- When neither earlier branch runs collect an unlisted warehouse with quantity or unlisted rejected warehouse if rejection valuation disabled, appending main warehouse preferentially.
- For surviving asset rows with landed cost refresh asset valuation.

**Steps**

1. When neither earlier branch runs collect an unlisted warehouse with quantity or unlisted rejected warehouse if rejection valuation disabled, appending main warehouse preferentially.
2. For surviving asset rows with landed cost refresh asset valuation.

**Refused when**

- A nonempty collection gives an informational warehouse notice.

**Evidence** [purchase_receipt.py L830–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L830-L839) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L857–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L857-L862) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestLandedCostVoucher.test_asset_lcv`

---

<a id="e-stk-rcpt-dlv-310"></a>

### E-STK-RCPT-DLV-310 · Rejected inward posting

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

After the accepted-quantity branch, a row whose item is a stock item and whose rejected material is separately booked ([E-STK-RCPT-DLV-293](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-293)) debits the rejected warehouse's inventory account with that warehouse's signed stock value difference, against the received-but-not-billed account chosen by asset or stock row. Only when the row's accepted `qty` is zero is the offset routine of [E-STK-RCPT-DLV-300](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-300) and [E-STK-RCPT-DLV-301](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-301) also run for it; otherwise the rejected value was already included in the accepted row's offset. This step is not itself conditioned on perpetual inventory or on a valuation rate.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- The row was not skipped earlier by the accepted-quantity branch.

**Edge cases**

- A wholly rejected row gets no landed cost, expenses-added-to-stock, invoice difference, subcontracting or residual entries, because those belong to the accepted branch.
- A row with accepted quantity but zero valuation rate and value difference (not a return) skips the accepted branch yet still reaches this debit without its offset.

**Open questions**

- Whether a row with accepted quantity, no accepted value and a valued rejection can occur and leave the voucher unbalanced.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Rejected stock | Source or unbilled | Rejected stock value change | Reverse rejection with receipt |

**Evidence** [purchase_receipt.py L840–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L840-L855) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L780–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L780-L785) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_for_rejected_gle_without_accepted_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials_without_accepted_materials`

---

<a id="e-stk-rcpt-dlv-311"></a>

### E-STK-RCPT-DLV-311 · Landed presence

`calculation` · trigger `called-by:PurchaseReceipt.is_landed_cost_booked_for_any_item` · applies to Purchase Receipt · confidence high

`is_landed_cost_booked_for_any_item` returns true as soon as one item row's `landed_cost_voucher_amount` is not equal to 0, and false otherwise. An unset value also counts as not equal to 0.

**Conditions**

- No caller of this method was found in the repository search.

**Open questions**

- Whether an application outside the repository calls this method.

**Evidence** [purchase_receipt.py L894–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L894-L899) `PurchaseReceipt.is_landed_cost_booked_for_any_item`

**Tests cited** `TestPurchaseReceipt.test_lcv_for_internal_transfer`

---

<a id="e-stk-rcpt-dlv-312"></a>

### E-STK-RCPT-DLV-312 · Capitalized taxes

`validation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Valuation tax entries start from the tax rows of category `Valuation` or `Valuation and Total`. Such a row with a non-zero `base_tax_amount_after_discount_amount` must have a cost center. The amount capitalised per tax row is that base amount, negated for `Deduct`. A charge valued by item-wise tax amounts (On Item Quantity, or a previous-row charge with `allocate_by_item_wise_tax` and a non-zero amount) capitalises only the shares of stock and asset rows. An `Actual` charge without `allocate_full_amount_to_stock_items` is spread over all rows with an item code ([E-STK-RCPT-DLV-313](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-313)) and only the stock and asset shares are kept. Every other valuation charge is capitalised in full. Rows with a zero amount are skipped.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).

**Refused when**

- A valuation tax row with a non-zero base amount has no cost center: the row and category are reported.

**Evidence** [purchase_receipt.py L901–922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L901-L922) `PurchaseReceipt.make_tax_gl_entries`; [buying_controller.py L1176–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1208) `BuyingController.get_capitalized_valuation_tax`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`; [buying_controller.py L1176–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1208) `BuyingController.get_capitalized_valuation_tax`

**Tests cited** `TestPurchaseReceipt.test_valuation_tax_distribution_with_non_stock_item`, `TestPurchaseReceipt.test_full_actual_charge_capitalized_on_stock_items_only`, `TestPurchaseReceipt.test_actual_charge_distribution_with_both_allocation_modes`

---

<a id="e-stk-rcpt-dlv-313"></a>

### E-STK-RCPT-DLV-313 · Actual valuation spread

`calculation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Skip absent items or zero charge. Weight by base net amounts or when sum zero use quantity. On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax. Skip zero basis totals and rows. Round each proportional charge to item tax precision, assigning rounded remainder to final participating row.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Skip absent items or zero charge.
- Weight by base net amounts or when sum zero use quantity.
- On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax.
- Skip zero basis totals and rows.

**Steps**

1. Skip absent items or zero charge.
2. Weight by base net amounts or when sum zero use quantity.
3. On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax.
4. Skip zero basis totals and rows.
5. Round each proportional charge to item tax precision, assigning rounded remainder to final participating row.

**Edge cases**

- Skip absent items or zero charge.
- Weight by base net amounts or when sum zero use quantity.
- On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax.
- Skip zero basis totals and rows.

**Formula**

charge = round(row basis / total basis × total charge, item tax precision)

**Evidence** [purchase_receipt.py L907–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L907-L907) `PurchaseReceipt.make_tax_gl_entries`; [buying_controller.py L1121–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1174) `BuyingController._spread_charge_over_items`

**Tests cited** `TestPurchaseReceipt.test_valuation_charge_on_receipt_with_only_rejected_qty`, `TestPurchaseReceipt.test_return_of_rejected_qty_leaves_out_the_accepted_valuation_charge`, `TestPurchaseReceipt.test_return_of_rejected_only_row_leaves_out_the_charge_of_other_rows`, `TestPurchaseReceipt.test_valuation_charge_remainder_skips_rows_without_a_share`

---

<a id="e-stk-rcpt-dlv-314"></a>

### E-STK-RCPT-DLV-314 · Valuation tax allocation

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

With nonzero item tax sum and populated valuation map, list positive debit accounts as counterparts. For each truthy capitalized row in tax order credit its account and center with item tax sum times capitalized fraction, subtracting from remaining. Use remainder when processed index equals map size. Zero entries count toward size but never advance index. The fraction divides the charge's signed capitalization by the signed map total. There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- With nonzero item tax sum and populated valuation map, list positive debit accounts as counterparts.
- For each truthy capitalized row in tax order credit its account and center with item tax sum times capitalized fraction, subtracting from remaining.
- Use remainder when processed index equals map size.
- There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Steps**

1. With nonzero item tax sum and populated valuation map, list positive debit accounts as counterparts.
2. For each truthy capitalized row in tax order credit its account and center with item tax sum times capitalized fraction, subtracting from remaining.
3. Use remainder when processed index equals map size.
4. Zero entries count toward size but never advance index.
5. The fraction divides the charge's signed capitalization by the signed map total.
6. There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Edge cases**

- Zero entries count toward size but never advance index.
- There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Formula**

`applicable_amount` = item tax sum × row capitalization / total capitalization except final residual

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock and asset accounts | Tax account head | Company currency capitalized allocation | Reverse on cancellation |

**Evidence** [purchase_receipt.py L924–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L924-L954) `PurchaseReceipt.make_tax_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_multiple_actual_charges_per_item_matches_gl_per_account`, `TestPurchaseReceipt.test_valuation_taxes_lcv_repost_after_billing`, `TestPurchaseReceipt.test_tax_account_heads_on_lcv_and_item_repost`

---

<a id="e-stk-rcpt-dlv-315"></a>

### E-STK-RCPT-DLV-315 · Purchase expense pair

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Purchase Receipt · confidence high

When Accounts Settings `book_stock_expense_gl_entries` is on, each stock item row of the receipt gets a purchase expense pair. The accounts `purchase_expense_account` and `purchase_expense_contra_account` come from the Item defaults; while the expense account is missing the whole pair is taken from the Item Group and then the Brand defaults; any still missing account is taken from the Company. The amount is `valuation_rate` times `stock_qty` rounded at the precision of `base_amount`, minus `landed_cost_voucher_amount` rounded at the same precision when set. A zero amount posts nothing. Otherwise the expense account is debited and the contra account credited with the row's cost center.

**Conditions**

- The receipt qualifies for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Non-stock item rows are skipped.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` controls the pair. The schema defaults `book_stock_expense_gl_entries` to disabled.

**Refused when**

- Either account cannot be resolved for a stock row: the user is asked to set it on the Company or the Item defaults. This is checked even when the amount would be zero.

**Edge cases**

- Return rows give negative amounts, whose sides are normalised by [E-STK-RCPT-DLV-979](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-979).

**Formula**

amount = round(`valuation_rate` x `stock_qty`) - round(`landed_cost_voucher_amount`)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase expense | Purchase expense contra | Company valuation excluding landed charges | Reverse both |

**Evidence** [purchase_receipt.py L470–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L470-L473) `PurchaseReceipt.get_gl_entries`; [buying_controller.py L828–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L828-L881) `BuyingController.set_gl_entry_for_purchase_expense`; [accounts_settings.json L782–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L788) `<module>`; [buying_controller.py L810–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L826) `BuyingController.get_validated_purchase_expense_details`; [buying_controller.py L2217–2241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2217-L2241) `get_purchase_expense_account`

**Tests cited** `TestPurchaseReceipt.test_purchase_expense_account`

---

<a id="e-stk-rcpt-dlv-316"></a>

### E-STK-RCPT-DLV-316 · Asset writeback

`state` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

While building item entries, a fixed asset row with a non-zero `landed_cost_voucher_amount` rewrites the value of its assets. Assets are those with this receipt in `purchase_receipt`, the row's item code and `purchase_receipt_item` equal to the row or an empty string, in any document status. Each gets `purchase_amount` and `net_purchase_amount` set to the numeric `valuation_rate` times `conversion_factor` (1 when missing or zero) times `asset_quantity`, written directly without rounding.

**Conditions**

- The document qualifies for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- The row is a fixed asset with a landed cost amount and was not skipped by the accepted-quantity branch ([E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297)).

**Edge cases**

- Because it sits in ledger building, the rewrite happens again each time the entries are rebuilt, for example on reposting.
- An asset whose row link is null rather than empty text is not matched by the filter as written.

**Formula**

`purchase_amount` = `valuation_rate` x `conversion_factor` x `asset_quantity`

**Evidence** [purchase_receipt.py L956–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L956-L976) `PurchaseReceipt.update_assets`; [purchase_receipt.py L837–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L837-L838) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestLandedCostVoucher.test_asset_lcv`, `TestPurchaseReceipt.test_assets_bought_in_a_purchase_uom_carry_the_full_value`

---

<a id="e-stk-rcpt-dlv-317"></a>

### E-STK-RCPT-DLV-317 · Receipt status

`state` · trigger `called-by:update_purchase_receipt_status` · applies to Purchase Receipt · confidence high

Status is derived when a saved receipt is validated (except during submission), when billing is refreshed with timestamp updates, and when a submitted receipt is closed or reopened. A new unsaved receipt only becomes Draft if it is an amendment. The first matching test wins: Closed (current or requested status is Closed and the receipt is not cancelled); Cancelled; Completed (submitted and `per_billed` at least 100, or submitted non-return with zero `grand_total` and `per_returned` not 100); Return Issued (submitted and `per_returned` 100); Return (submitted return with `per_billed` 0); Partly Billed (`per_billed` above 0 and below 100); To Bill (`per_billed` 0); otherwise Draft. A changed status adds a comment with the new label (not for Cancelled) and is written to the database only for an update call. The close or reopen path additionally notifies listeners and clears notifications.

**Conditions**

- Reopening passes a requested status other than Closed, which is then recalculated by these tests.

**Refused when**

- Closing or reopening a receipt that is not submitted is refused (see [E-STK-RCPT-DLV-364](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-364)).
- Closing or reopening without submit permission is refused.

**Evidence** [purchase_receipt.py L978–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L978-L981) `PurchaseReceipt.update_status`; [status_updater.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L120-L132) `<module>`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [status_updater.py L236–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L236-L281) `StatusUpdater.get_status`; [purchase_receipt.py L292–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L292-L293) `PurchaseReceipt.validate`; [purchase_receipt.py L1424–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1424-L1426) `update_billing_percentage`; [purchase_receipt.py L2060–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2060-L2065) `update_purchase_receipt_status`

**Tests cited** `TestPurchaseReceipt.test_closed_purchase_receipt`, `TestPurchaseReceipt.test_status_mapping`

---

<a id="e-stk-rcpt-dlv-318"></a>

### E-STK-RCPT-DLV-318 · Billing cascade

`state` · trigger `called-by:PurchaseReceipt.on_cancel` · applies to Purchase Receipt · confidence high

Recalculating a receipt's billing handles each item row. A row with both `purchase_invoice` and `purchase_invoice_item` gets `billed_amt` set to its full `amount`. Otherwise a row with `purchase_order_item` contributes that order row to the FIFO redistribution of [E-STK-RCPT-DLV-328](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-328), [E-STK-RCPT-DLV-329](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-329) and [E-STK-RCPT-DLV-330](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-330). Rows with neither are not touched. Then `per_billed` is recalculated for this receipt and each other receipt whose rows changed ([E-STK-RCPT-DLV-335](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-335)), passing on the timestamp option. For a return, landed cost of the returned receipts is also refreshed ([E-STK-RCPT-DLV-349](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-349)).

**Conditions**

- Called on submission only while `per_billed` is below 100, and on every cancellation.

**Edge cases**

- On cancellation the direct-invoice rows are still set to their full amount, while the cancelled receipt is no longer in the FIFO query, so its order-linked rows keep their old `billed_amt`.
- A return's own rows are not part of the FIFO query.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.on_cancel`, `PurchaseReceipt.on_submit`.

**Evidence** [purchase_receipt.py L983–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L983-L1000) `PurchaseReceipt.update_billing_status`; [purchase_receipt.py L406–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L406-L409) `PurchaseReceipt.on_submit`; [purchase_receipt.py L428–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L428-L428) `PurchaseReceipt.on_cancel`; [purchase_receipt.py L1349–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1349-L1353) `get_purchase_receipts_against_po_details`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status`, `TestPurchaseReceipt.test_pr_billing_status_for_po_invoice_across_multiple_receipts`, `TestPurchaseReceipt.test_pr_billing_status_with_mixed_direct_and_po_invoice`

---

<a id="e-stk-rcpt-dlv-319"></a>

### E-STK-RCPT-DLV-319 · Reserve orders

`automation` · trigger `called-by:PurchaseReceipt.reserve_stock` · applies to Purchase Receipt · confidence high

Skip returns or disabled stock or automatic purchase reservation. Reload and group rows with order and detail by sales order carrying item, warehouse, stock quantity, receipt and detail names and bundle. With groups skip future posting datetimes. Otherwise request notified reservations per order from this receipt.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Skip returns or disabled stock or automatic purchase reservation.
- Reload and group rows with order and detail by sales order carrying item, warehouse, stock quantity, receipt and detail names and bundle.
- With groups skip future posting datetimes.
- Otherwise request notified reservations per order from this receipt.

**Steps**

1. Skip returns or disabled stock or automatic purchase reservation.
2. Reload and group rows with order and detail by sales order carrying item, warehouse, stock quantity, receipt and detail names and bundle.
3. With groups skip future posting datetimes.
4. Otherwise request notified reservations per order from this receipt.

**Settings**

- Stock Settings `enable_stock_reservation` and `auto_reserve_stock_for_sales_order_on_purchase` must both be enabled. The schema defaults `enable_stock_reservation` to disabled. The schema defaults `auto_reserve_stock_for_sales_order_on_purchase` to disabled.

**Refused when**

- A future timestamp produces a reservation warning only.

**Edge cases**

- Skip returns or disabled stock or automatic purchase reservation.
- With groups skip future posting datetimes.
- Otherwise request notified reservations per order from this receipt.

**Evidence** [purchase_receipt.py L1006–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1006-L1042) `PurchaseReceipt.reserve_stock_for_sales_order`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`; [stock_settings.json L403–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L403-L410) `<module>`

---

<a id="e-stk-rcpt-dlv-320"></a>

### E-STK-RCPT-DLV-320 · Plan allocation

`calculation` · trigger `called-by:PurchaseReceipt.reserve_stock` · applies to Purchase Receipt · confidence high

With reservation enabled outside returns require plan references and opted-in plans. Reload then for each matching receipt row round lesser of stock quantity and outstanding plan-item demand at row stock precision. Skip nonpositive shares. Reduce shared plan and item balance.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- With reservation enabled outside returns require plan references and opted-in plans.
- Reload then for each matching receipt row round lesser of stock quantity and outstanding plan-item demand at row stock precision.
- Skip nonpositive shares.

**Steps**

1. With reservation enabled outside returns require plan references and opted-in plans.
2. Reload then for each matching receipt row round lesser of stock quantity and outstanding plan-item demand at row stock precision.
3. Skip nonpositive shares.
4. Reduce shared plan and item balance.

**Settings**

- Stock Settings `enable_stock_reservation` gates plan allocation. The schema defaults `enable_stock_reservation` to disabled.

**Edge cases**

- Skip nonpositive shares.

**Formula**

`qty_to_reserve` = rounded minimum of `stock_qty` and unreserved balance

**Evidence** [purchase_receipt.py L1044–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1044-L1073) `PurchaseReceipt.reserve_stock_for_production_plan`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

---

<a id="e-stk-rcpt-dlv-321"></a>

### E-STK-RCPT-DLV-321 · Transfer plan reservations

`automation` · trigger `called-by:PurchaseReceipt.reserve_stock` · applies to Purchase Receipt · confidence high

Copy allocated rows replacing stock quantity, identifying plan and request plan detail, receipt and receipt detail and supplying a singleton bundle list. Skip empty allocations. Create reservations then request transfers from plans to work orders for collected plan names.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Skip empty allocations.
- Create reservations then request transfers from plans to work orders for collected plan names.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-320).

**Steps**

1. Copy allocated rows replacing stock quantity, identifying plan and request plan detail, receipt and receipt detail and supplying a singleton bundle list.
2. Skip empty allocations.
3. Create reservations then request transfers from plans to work orders for collected plan names.

**Edge cases**

- Skip empty allocations.

**Evidence** [purchase_receipt.py L1074–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1074-L1098) `PurchaseReceipt.reserve_stock_for_production_plan`

---

<a id="e-stk-rcpt-dlv-322"></a>

### E-STK-RCPT-DLV-322 · Unreserved production demand

`calculation` · trigger `called-by:PurchaseReceipt.reserve_stock_for_production_plan` · applies to Purchase Receipt · confidence high

Group required BOM quantities on Material Request Plan Item by selected plan and item. Subtract submitted Production Plan reservations by same keys only for details among selected plan items or sourced from Purchase Receipt. Missing keys start at zero and negatives remain.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Subtract submitted Production Plan reservations by same keys only for details among selected plan items or sourced from Purchase Receipt.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-320).

**Steps**

1. Group required BOM quantities on Material Request Plan Item by selected plan and item.
2. Subtract submitted Production Plan reservations by same keys only for details among selected plan items or sourced from Purchase Receipt.
3. Missing keys start at zero and negatives remain.

**Edge cases**

- Missing keys start at zero and negatives remain.

**Formula**

`unreserved_qty` = sum of `required_bom_qty` − qualifying sum of `reserved_qty`

**Evidence** [purchase_receipt.py L1100–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1100-L1133) `PurchaseReceipt.get_unreserved_qty_for_production_plans`

---

<a id="e-stk-rcpt-dlv-323"></a>

### E-STK-RCPT-DLV-323 · Opted-in plans

`integration` · trigger `called-by:PurchaseReceipt.reserve_stock_for_production_plan` · applies to Purchase Receipt · confidence high

Read distinct referenced Production Plan names and `reserve_stock` flags, returning only flagged names without filtering status.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Read distinct referenced Production Plan names and `reserve_stock` flags, returning only flagged names without filtering status.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-320).

**Settings**

- Production Plan `reserve_stock` opts into reservation. The schema defaults `reserve_stock` to disabled.

**Evidence** [purchase_receipt.py L1135–1152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1135-L1152) `PurchaseReceipt.get_reservable_production_plans`; [production_plan.json L447–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L447-L452) `<module>`

---

<a id="e-stk-rcpt-dlv-324"></a>

### E-STK-RCPT-DLV-324 · Plan references

`integration` · trigger `called-by:PurchaseReceipt.reserve_stock_for_production_plan` · applies to Purchase Receipt · confidence high

Select submitted Material Request Item rows named on receipt children. Keep first per name with populated plan, including request plan item. Return empty without references.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Keep first per name with populated plan, including request plan item.
- Return empty without references.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-320).

**Steps**

1. Select submitted Material Request Item rows named on receipt children.
2. Keep first per name with populated plan, including request plan item.
3. Return empty without references.

**Edge cases**

- Return empty without references.

**Evidence** [purchase_receipt.py L1154–1177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1154-L1177) `PurchaseReceipt.get_production_plan_references`

---

<a id="e-stk-rcpt-dlv-325"></a>

### E-STK-RCPT-DLV-325 · Recalculate eligible stock

`state` · trigger `called-by:adjust_incoming_rate_for_pr` · applies to Purchase Receipt · confidence high

`enable_recalculate_rate_in_sles` collects `rejected_warehouse` from all item rows of the receipt and sets `recalculate_rate` to 1 on every Stock Ledger Entry of this receipt whose warehouse is not in that list, without filtering cancelled entries. It runs when incoming rates are adjusted after invoicing, for Purchase Receipts only, before a forced repost.

**Edge cases**

- A warehouse used as rejected warehouse on any row is excluded for all rows, even where another row accepts into it.

**Porting notes**

- The exclusion list is taken as read from the rows, including empty values.

**Open questions**

- If rows without a rejected warehouse store a database null, a NOT IN list containing null would match no rows in standard SQL; whether empty values are stored as null or empty text, and how the query builder renders them, was not established.

**Evidence** [purchase_receipt.py L1179–1191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1179-L1191) `PurchaseReceipt.enable_recalculate_rate_in_sles`; [purchase_receipt.py L1815–1824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1824) `adjust_incoming_rate_for_pr`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_rate_on_repost_ignores_the_rejected_warehouse`, `TestPurchaseReceipt.test_unvalued_rejected_material_stays_unvalued_on_repost`

---

<a id="e-stk-rcpt-dlv-326"></a>

### E-STK-RCPT-DLV-326 · Invoice price eligibility

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

For ordinary receipts select rows whose net rate equals mapped invoice detail rate exactly. For returns join referenced original rows by linked invoice detail and select returns whose original and invoice net rates match.

**Conditions**

- For ordinary receipts select rows whose net rate equals mapped invoice detail rate exactly.
- For returns join referenced original rows by linked invoice detail and select returns whose original and invoice net rates match.

**Steps**

1. For ordinary receipts select rows whose net rate equals mapped invoice detail rate exactly.
2. For returns join referenced original rows by linked invoice detail and select returns whose original and invoice net rates match.

**Evidence** [purchase_receipt.py L1194–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1194-L1210) `get_rows_at_invoice_rate`

**Tests cited** `TestPurchaseReceipt.test_receipt_from_invoice_at_another_rate_books_matching_account_currency_amounts`, `TestPurchaseReceipt.test_return_of_receipt_from_invoice_at_another_rate_reverses_exchange_difference`, `TestPurchaseReceipt.test_return_in_another_uom_reverses_exchange_difference`

---

<a id="e-stk-rcpt-dlv-327"></a>

### E-STK-RCPT-DLV-327 · Warehouse valuation delta

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

The general ledger builder reads, for this receipt, the sum of `stock_value_difference` over non-cancelled stock ledger entries grouped by row and warehouse; a missing key later counts as 0. A second function, `get_stock_value_difference`, returns the same sum for one row and warehouse, or 0 when there is none; no caller of it was found in the repository search.

**Edge cases**

- A row can have two entries in the in-transit warehouse when its rejected material stays there; the sum nets them.

**Formula**

value = sum of `stock_value_difference` per (row, warehouse)

**Evidence** [purchase_receipt.py L1213–1226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1213-L1226) `get_stock_value_differences`; [purchase_receipt.py L1229–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1229-L1244) `get_stock_value_difference`; [purchase_receipt.py L768–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L768-L768) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_gl_entries_read_stock_value_differences_in_one_query`, `TestPurchaseReceipt.test_internal_transfer_that_rejects_material_into_transit`

---

<a id="e-stk-rcpt-dlv-328"></a>

### E-STK-RCPT-DLV-328 · Proportional order amount

`calculation` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

Receipt rows of the affected order rows are processed oldest first, each starting from the amount invoiced directly against it. Redistribution applies only when the order row's remaining directly-billed amount is non-zero and the direct amount is below the row's net amount. When the direct amount is zero and the remaining billed order quantity is non-zero and strictly greater than the row's net quantity, the row takes the remaining order amount times net quantity divided by remaining order quantity, and both pools are reduced by that amount and quantity. This share is not rounded or capped at the row's net amount. Other cases use [E-STK-RCPT-DLV-329](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-329).

**Edge cases**

- An order row billed at a higher price than the receipt can give a billed amount above the receipt row's net amount.
- A row whose net amount is not above its direct amount, for example a fully returned row with nothing billed, takes nothing from the order pool.

**Formula**

`billed_amt_against_pr` = `billed_amt_against_po` x `net_qty` / `billed_qty_against_po`

**Evidence** [purchase_receipt.py L1247–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1247-L1285) `update_billed_amount_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status_for_po_invoice_across_multiple_receipts`, `TestPurchaseReceipt.test_po_invoice_split_over_receipts_nets_their_returns`

---

<a id="e-stk-rcpt-dlv-329"></a>

### E-STK-RCPT-DLV-329 · Consume amount shortfall

`calculation` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity. Add the lesser of the remaining order amount and the shortfall to direct billing. Reduce the order amount by that share and multiply the order quantity by the fraction of the original balance left.

**Conditions**

- If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity.

**Steps**

1. If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity.
2. Add the lesser of the remaining order amount and the shortfall to direct billing.
3. Reduce the order amount by that share and multiply the order quantity by the fraction of the original balance left.

**Edge cases**

- If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity.

**Formula**

remaining quantity = `billed_qty_against_po` × (one − `consumed_amt_against_po` / `billed_amt_against_po`)

**Evidence** [purchase_receipt.py L1267–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1267-L1273) `update_billed_amount_based_on_po`; [purchase_receipt.py L1286–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1286-L1296) `update_billed_amount_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status_with_mixed_direct_and_po_invoice`

---

<a id="e-stk-rcpt-dlv-330"></a>

### E-STK-RCPT-DLV-330 · Persist allocated billing

`state` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

Only changed amounts are written. Use matching child on supplied current document when parent matches, otherwise update by name directly. Respect `update_modified` and return changed parent names, potentially repeated.

**Conditions**

- Only changed amounts are written.
- Use matching child on supplied current document when parent matches, otherwise update by name directly.

**Steps**

1. Only changed amounts are written.
2. Use matching child on supplied current document when parent matches, otherwise update by name directly.
3. Respect `update_modified` and return changed parent names, potentially repeated.

**Edge cases**

- Use matching child on supplied current document when parent matches, otherwise update by name directly.

**Evidence** [purchase_receipt.py L1298–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1298-L1315) `update_billed_amount_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status_for_po_invoice_across_multiple_receipts`

---

<a id="e-stk-rcpt-dlv-331"></a>

### E-STK-RCPT-DLV-331 · Net receipt basis

`calculation` · trigger `called-by:update_billed_amount_based_on_po` · applies to Purchase Receipt · confidence high

Unless billing rejected quantities load accepted return quantities by row. Reduce quantity by returned units and amount by returned units times rate. When enabled use zero returns without adding rejected quantity here.

**Conditions**

- Unless billing rejected quantities load accepted return quantities by row.
- When enabled use zero returns without adding rejected quantity here.

**Steps**

1. Unless billing rejected quantities load accepted return quantities by row.
2. Reduce quantity by returned units and amount by returned units times rate.
3. When enabled use zero returns without adding rejected quantity here.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` suppresses this netting. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled.

**Edge cases**

- When enabled use zero returns without adding rejected quantity here.

**Formula**

`net_amount` = amount − `returned_qty` × rate

**Evidence** [purchase_receipt.py L1318–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1318-L1326) `set_qty_and_amount_net_of_returns`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`

**Tests cited** `TestPurchaseReceipt.test_po_invoice_split_over_receipts_nets_their_returns`

---

<a id="e-stk-rcpt-dlv-332"></a>

### E-STK-RCPT-DLV-332 · Receipt sequence

`integration` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

Join submitted nonreturn receipts to rows of requested order details. Return identity, parent, accepted and rejected quantities, amount, rate, billed value and order detail. Order by combined posting datetime, name and row index.

**Steps**

1. Join submitted nonreturn receipts to rows of requested order details.
2. Return identity, parent, accepted and rejected quantities, amount, rate, billed value and order detail.
3. Order by combined posting datetime, name and row index.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `update_billed_amount_based_on_po`.

**Evidence** [purchase_receipt.py L1329–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1329-L1359) `get_purchase_receipts_against_po_details`

**Tests cited** `TestPurchaseReceipt.test_po_invoice_qty_spread_fifo_when_landed_cost_follows_invoice_rate`

---

<a id="e-stk-rcpt-dlv-333"></a>

### E-STK-RCPT-DLV-333 · Receipt amount pool

`calculation` · trigger `called-by:update_billed_amount_based_on_po, PurchaseInvoice.update_billing_status_in_pr` · applies to Purchase Receipt · confidence high

For requested receipt details sum invoice row amounts grouped by detail on submitted invoices, counting returns only when receipt billing updates are enabled. Empty input yields empty mapping.

**Conditions**

- For requested receipt details sum invoice row amounts grouped by detail on submitted invoices, counting returns only when receipt billing updates are enabled.

**Steps**

1. For requested receipt details sum invoice row amounts grouped by detail on submitted invoices, counting returns only when receipt billing updates are enabled.
2. Empty input yields empty mapping.

**Edge cases**

- Empty input yields empty mapping.
- The sum uses the invoice rows' `amount`, which is in the invoice's own currency; no conversion is applied here.
- The same total is also used to write `billed_amt` on receipt rows directly referenced by an invoice being submitted or cancelled.

**Formula**

`billed_amt` = sum of amount

**Evidence** [purchase_receipt.py L1362–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1362-L1383) `get_billed_amount_against_pr`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`; [purchase_invoice.py L2197–2210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2197-L2210) `PurchaseInvoice.update_billing_status_in_pr`

**Tests cited** `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_amount_billing`

---

<a id="e-stk-rcpt-dlv-334"></a>

### E-STK-RCPT-DLV-334 · Order billing pool

`calculation` · trigger `called-by:update_billed_amount_based_on_po` · applies to Purchase Receipt · confidence high

For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail. Exclude returns unless updating receipt billing. Empty input yields empty mapping.

**Conditions**

- For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail.
- Exclude returns unless updating receipt billing.

**Steps**

1. For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail.
2. Exclude returns unless updating receipt billing.
3. Empty input yields empty mapping.

**Edge cases**

- For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail.
- Empty input yields empty mapping.
- Only a database null in `pr_detail` counts as unlinked here; the quantity query of [E-STK-RCPT-DLV-343](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-343) also accepts an empty string.
- Amounts are summed in the invoice's own currency.

**Formula**

`billed_amt` = sum of amount and `billed_qty` = sum of qty

**Evidence** [purchase_receipt.py L1386–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1386-L1413) `get_billed_amount_against_po`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`

**Tests cited** `TestPurchaseReceipt.test_non_updating_order_debit_note_kept_out_of_invoice_split`

---

<a id="e-stk-rcpt-dlv-335"></a>

### E-STK-RCPT-DLV-335 · Billing refresh switches

`state` · trigger `called-by:PurchaseReceipt.update_billing_status, PurchaseInvoice.update_billing_status_in_pr, update_landed_cost_of_returned_receipts` · applies to Purchase Receipt · confidence high

Always persist calculated `per_billed` with overbilling validation default on. Only when `update_modified` is true recompute persistent status and notify. Independently when `adjust_incoming_rate` is enabled compute invoice differences then refresh valuation. The percentage write itself does not receive the caller’s timestamp option. Status refresh defaults on and rate adjustment defaults off.

**Conditions**

- Always persist calculated `per_billed` with overbilling validation default on.
- Only when `update_modified` is true recompute persistent status and notify.
- Independently when `adjust_incoming_rate` is enabled compute invoice differences then refresh valuation.

**Steps**

1. Always persist calculated `per_billed` with overbilling validation default on.
2. Only when `update_modified` is true recompute persistent status and notify.
3. Independently when `adjust_incoming_rate` is enabled compute invoice differences then refresh valuation.
4. The percentage write itself does not receive the caller’s timestamp option.
5. Status refresh defaults on and rate adjustment defaults off.

**Edge cases**

- With timestamp updates off the stored status is not recalculated, so it can lag behind the new `per_billed`.
- An over-billing refusal is raised while computing the percentage, before `per_billed` is written.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.update_billing_status`, `update_landed_cost_of_returned_receipts`.

**Evidence** [purchase_receipt.py L1416–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1416-L1430) `update_billing_percentage`; [purchase_invoice.py L2226–2230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2226-L2230) `PurchaseInvoice.update_billing_status_in_pr`; [purchase_invoice.py L2245–2248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2245-L2248) `PurchaseInvoice.update_billing_status_in_receipts_on_po_lines`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_billing_repair_patch_recalculates_order_billed_receipts`

---

<a id="e-stk-rcpt-dlv-336"></a>

### E-STK-RCPT-DLV-336 · Percentage method

`calculation` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check. Pass rejected billing setting to either.

**Conditions**

- Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check.

**Steps**

1. Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check.
2. Pass rejected billing setting to either.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` selects quantity mode. The schema defaults `set_landed_cost_based_on_purchase_invoice_rate` to disabled.
- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` includes rejects. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled.

**Edge cases**

- Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check.
- The quantity method performs no over-billing check, so with that setting on this calculation never refuses an over-billed receipt.

**Evidence** [purchase_receipt.py L1433–1439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1433-L1439) `get_percent_billed`; [buying_settings.json L175–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L175-L182) `<module>`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`

---

<a id="e-stk-rcpt-dlv-337"></a>

### E-STK-RCPT-DLV-337 · Amount percentage

`calculation` · trigger `called-by:get_percent_billed` · applies to Purchase Receipt · confidence high

Deduct returned units times rate from amount for pending. When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount. Weight by the absolute value of the sum of original and rejected amounts unless pending positive, then take larger of pending and billed. Sum absolute billed values. On returns replace a zero running denominator with nonzero running billed. Use denominator one if still zero and nearest-even rounding at six places.

**Conditions**

- Deduct returned units times rate from amount for pending.
- When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount.
- Weight by the absolute value of the sum of original and rejected amounts unless pending positive, then take larger of pending and billed.
- On returns replace a zero running denominator with nonzero running billed.
- Use denominator one if still zero and nearest-even rounding at six places.

**Steps**

1. Deduct returned units times rate from amount for pending.
2. When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount.
3. Weight by the absolute value of the sum of original and rejected amounts unless pending positive, then take larger of pending and billed.
4. Sum absolute billed values.
5. On returns replace a zero running denominator with nonzero running billed.
6. Use denominator one if still zero and nearest-even rounding at six places.

**Edge cases**

- When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount.
- On returns replace a zero running denominator with nonzero running billed.
- Use denominator one if still zero and nearest-even rounding at six places.
- The result is not capped at 100.
- When rejected quantity is billed, accepted returns do not reduce the pending amount.

**Formula**

percentage = 100 × `total_billed_amount` / effective `total_amount`

**Evidence** [purchase_receipt.py L1442–1471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1442-L1471) `get_percent_billed_by_amount`; [purchase_receipt.py L1489–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1489-L1489) `get_percent_billed_by_amount`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status`, `TestPurchaseReceipt.test_purchase_return_status_with_debit_note`, `TestPurchaseReceipt.test_rejected_returns_do_not_lower_billed_percentage`

---

<a id="e-stk-rcpt-dlv-338"></a>

### E-STK-RCPT-DLV-338 · Excess billing

`validation` · trigger `called-by:get_percent_billed` · applies to Purchase Receipt · confidence high

With validation enabled and nonzero original plus rejection amount, test only billed greater than that base. Round billed divided by base times 100 less 100 to two places. Equality to allowance passes.

**Conditions**

- With validation enabled and nonzero original plus rejection amount, test only billed greater than that base.
- Applies only to the amount method of [E-STK-RCPT-DLV-337](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-337) and only when the caller leaves over-billing validation on; repair patches turn it off.

**Settings**

- Accounts Settings `over_billing_allowance` sets threshold and `role_allowed_to_over_bill` permits exceptions. The schema declares no explicit default for `over_billing_allowance`. The schema declares no explicit default for `role_allowed_to_over_bill`.

**Refused when**

- Above allowance without override role report item and row with excess above allowance rounded to two places.

**Evidence** [purchase_receipt.py L1473–1487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1473-L1487) `get_percent_billed_by_amount`; [accounts_settings.json L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L224-L230) `<module>`; [accounts_settings.json L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L275-L282) `<module>`; [purchase_receipt.py L1416–1421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1416-L1421) `update_billing_percentage`

---

<a id="e-stk-rcpt-dlv-339"></a>

### E-STK-RCPT-DLV-339 · Weighted quantity percentage

`calculation` · trigger `called-by:get_percent_billed` · applies to Purchase Receipt · confidence high

Skip zero billable rows. When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity. Multiply weights by invoiced divided by billable capped at one without lower bound. Divide summed contributions by total weight or one and round percentage nearest-even at six places.

**Conditions**

- Skip zero billable rows.
- When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity.
- Multiply weights by invoiced divided by billable capped at one without lower bound.

**Steps**

1. Skip zero billable rows.
2. When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity.
3. Multiply weights by invoiced divided by billable capped at one without lower bound.
4. Divide summed contributions by total weight or one and round percentage nearest-even at six places.

**Edge cases**

- Skip zero billable rows.
- When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity.

**Formula**

percentage = 100 × `billed_weight` / effective `total_weight`

**Evidence** [purchase_receipt.py L1492–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1492-L1508) `get_percent_billed_by_qty`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_zero_rate_receipt_billed_by_qty`, `TestPurchaseReceipt.test_zero_rate_row_billed_by_qty_when_paid_row_returned`

---

<a id="e-stk-rcpt-dlv-340"></a>

### E-STK-RCPT-DLV-340 · Billable units

`calculation` · trigger `called-by:get_percent_billed_by_qty` · applies to Purchase Receipt · confidence high

When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted. If no computed row is positive repeat for all rows with zero returns.

**Conditions**

- When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted.
- If no computed row is positive repeat for all rows with zero returns.

**Steps**

1. When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted.
2. If no computed row is positive repeat for all rows with zero returns.

**Edge cases**

- When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted.
- If no computed row is positive repeat for all rows with zero returns.

**Formula**

ordinary billable = qty − `returned_qty`

**Evidence** [purchase_receipt.py L1511–1520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1511-L1520) `get_billable_qty_by_row`; [purchase_receipt.py L1523–1527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1523-L1527) `get_billable_qty`

**Tests cited** `TestPurchaseReceipt.test_fully_returned_receipt_skipped_in_po_invoice_split`, `TestPurchaseReceipt.test_fully_returned_row_left_out_of_qty_billing`, `TestPurchaseReceipt.test_fully_rejected_return_billed_by_qty`

---

<a id="e-stk-rcpt-dlv-341"></a>

### E-STK-RCPT-DLV-341 · Receipt invoicing precedence

`calculation` · trigger `called-by:get_percent_billed_by_qty` · applies to Purchase Receipt · confidence high

Start with billing-only direct quantities. Overlay allocations for any linked order details. Finally force every row with invoice detail to numeric accepted quantity.

**Conditions**

- Start with billing-only direct quantities.
- Overlay allocations for any linked order details.
- Finally force every row with invoice detail to numeric accepted quantity.

**Steps**

1. Start with billing-only direct quantities.
2. Overlay allocations for any linked order details.
3. Finally force every row with invoice detail to numeric accepted quantity.

**Edge cases**

- A receipt row created from an invoice counts only its accepted `qty` as invoiced, even when rejected quantity is billable and therefore part of the billable quantity.

**Evidence** [purchase_receipt.py L1530–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1530-L1545) `get_receipt_invoiced_qty`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_qty_billing`

---

<a id="e-stk-rcpt-dlv-342"></a>

### E-STK-RCPT-DLV-342 · Order quantity allocation

`calculation` · trigger `called-by:get_receipt_invoiced_qty` · applies to Purchase Receipt · confidence high

In receipt order compute direct billing-only quantity and billable quantity net of accepted returns unless billing rejects. Take lesser of unused row capacity and available order quantity floored at zero. Reduce remaining order quantity and return direct plus share.

**Conditions**

- In receipt order compute direct billing-only quantity and billable quantity net of accepted returns unless billing rejects.

**Steps**

1. In receipt order compute direct billing-only quantity and billable quantity net of accepted returns unless billing rejects.
2. Take lesser of unused row capacity and available order quantity floored at zero.
3. Reduce remaining order quantity and return direct plus share.

**Edge cases**

- Take lesser of unused row capacity and available order quantity floored at zero.
- Quantities of invoice and receipt rows are compared as entered; no unit conversion is applied in this spreading.
- A receipt returned in full has no billable quantity here and takes no share of the order quantity, although the percentage calculation of [E-STK-RCPT-DLV-340](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-340) measures it against what it received.

**Formula**

`qty_from_po` = maximum of zero and minimum of `billable_qty` − `direct_qty` and `available_qty`

**Evidence** [purchase_receipt.py L1548–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1548-L1567) `get_invoiced_qty_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_po_invoice_qty_spread_fifo_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_fully_returned_receipt_skipped_in_po_invoice_split`

---

<a id="e-stk-rcpt-dlv-343"></a>

### E-STK-RCPT-DLV-343 · Order quantity population

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty. Count returns only if updating receipt billing.

**Conditions**

- Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty.
- Count returns only if updating receipt billing.

**Steps**

1. Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty.
2. Count returns only if updating receipt billing.

**Edge cases**

- Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty.

**Formula**

quantity = sum of qty

**Evidence** [purchase_receipt.py L1570–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1570-L1590) `get_qty_invoiced_against_po_for_receipts`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`

**Tests cited** `TestPurchaseReceipt.test_non_updating_order_debit_note_kept_out_of_invoice_split`

---

<a id="e-stk-rcpt-dlv-344"></a>

### E-STK-RCPT-DLV-344 · Invoice adjustment quantity

`calculation` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Load direct and order-based totals. For each supplied row start adjustment at zero. Require nonnull billed and original amount plus either total. Prefer direct quantity. If falsy and order data exists consume lesser of row quantity and order remainder, reducing that pool.

**Conditions**

- For each supplied row start adjustment at zero.
- Require nonnull billed and original amount plus either total.
- If falsy and order data exists consume lesser of row quantity and order remainder, reducing that pool.

**Steps**

1. Load direct and order-based totals.
2. For each supplied row start adjustment at zero.
3. Require nonnull billed and original amount plus either total.
4. Prefer direct quantity.
5. If falsy and order data exists consume lesser of row quantity and order remainder, reducing that pool.

**Edge cases**

- For each supplied row start adjustment at zero.
- The order-level quantity and amount are read for this receipt alone; other receipts of the same order row are not deducted, so each can draw on the whole order-invoiced pool.
- Rows of this receipt consume the pool in table order.
- A negative row quantity, as on a return, is taken as the consumed quantity and so enlarges the remaining pool.

**Evidence** [purchase_receipt.py L1593–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1593-L1616) `set_amount_difference_with_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_set_lcv_from_pi_created_against_po`

---

<a id="e-stk-rcpt-dlv-345"></a>

### E-STK-RCPT-DLV-345 · Invoice adjustment amount

`calculation` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Use direct summed amount whenever a direct record exists. Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool. For truthy quantity extend billed unit amount over full receipt quantity less base net. Round adjustment including default zero at row amount precision and persist without changing modification time.

**Conditions**

- Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool.
- For truthy quantity extend billed unit amount over full receipt quantity less base net.
- Round adjustment including default zero at row amount precision and persist without changing modification time.
- Runs only when the billing refresh is asked to adjust incoming rates ([E-STK-RCPT-DLV-335](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-335)).

**Steps**

1. Use direct summed amount whenever a direct record exists.
2. Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool.
3. For truthy quantity extend billed unit amount over full receipt quantity less base net.
4. Round adjustment including default zero at row amount precision and persist without changing modification time.

**Edge cases**

- Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool.
- Round adjustment including default zero at row amount precision and persist without changing modification time.
- Both the invoice amounts and `base_net_amount` are in company currency, so exchange rate differences enter the adjustment.
- A row that fails the qualifying test is still written with 0, clearing any earlier adjustment.

**Formula**

`adjusted_amt` = `billed_amt` / qty × receipt quantity − `base_net_amount`

**Evidence** [purchase_receipt.py L1617–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1617-L1638) `set_amount_difference_with_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_rate_debit_note_lowers_landed_cost`, `TestPurchaseReceipt.test_rate_debit_note_on_part_of_invoiced_qty`, `TestPurchaseReceipt.test_srbnb_with_inclusive_tax_and_rate_change_in_pi`

---

<a id="e-stk-rcpt-dlv-346"></a>

### E-STK-RCPT-DLV-346 · Debit note classification

`calculation` · trigger `called-by:get_receipt_invoiced_qty, get_invoiced_qty_based_on_po, set_amount_difference_with_purchase_invoice, PurchaseInvoice.get_already_billed_amount` · applies to Purchase Receipt · confidence high

For requested receipt details group submitted invoice rows with their parents. Sum all base net amounts. For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity. Only `billing_only` excludes returns not updating receipt billing. Empty references return empty.

**Conditions**

- For requested receipt details group submitted invoice rows with their parents.
- For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity.
- Only `billing_only` excludes returns not updating receipt billing.

**Steps**

1. For requested receipt details group submitted invoice rows with their parents.
2. Sum all base net amounts.
3. For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity.
4. Only `billing_only` excludes returns not updating receipt billing.
5. Empty references return empty.

**Edge cases**

- For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity.
- Empty references return empty.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `get_receipt_invoiced_qty`, `set_amount_difference_with_purchase_invoice`.

**Formula**

amount = sum of `base_net_amount`

**Evidence** [purchase_receipt.py L1641–1668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1641-L1668) `get_billed_qty_amount_against_purchase_receipt`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`; [purchase_receipt.py L1687–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1687-L1693) `is_invoice_debit_note`; [purchase_invoice.py L2272–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2272-L2278) `PurchaseInvoice.get_already_billed_amount`

**Tests cited** `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_qty_billing`, `TestPurchaseReceipt.test_non_updating_debit_note_kept_in_landed_cost`, `TestPurchaseReceipt.test_rate_debit_note_lowers_landed_cost`

---

<a id="e-stk-rcpt-dlv-347"></a>

### E-STK-RCPT-DLV-347 · Physical debit reduction

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

For nonzero debit totals reduce ordinary billed quantity by lesser of debit quantity and unconsumed accepted returns. Replace with zero only when rounded to nine places it vanishes. Otherwise retain full precision.

**Conditions**

- For nonzero debit totals reduce ordinary billed quantity by lesser of debit quantity and unconsumed accepted returns.
- Replace with zero only when rounded to nine places it vanishes.
- Otherwise retain full precision.

**Steps**

1. For nonzero debit totals reduce ordinary billed quantity by lesser of debit quantity and unconsumed accepted returns.
2. Replace with zero only when rounded to nine places it vanishes.
3. Otherwise retain full precision.

**Edge cases**

- Replace with zero only when rounded to nine places it vanishes.
- Otherwise retain full precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `get_receipt_invoiced_qty`, `set_amount_difference_with_purchase_invoice`.

**Formula**

remaining billed quantity = billed quantity − minimum of debit quantity and unused returns

**Evidence** [purchase_receipt.py L1669–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1669-L1679) `get_billed_qty_amount_against_purchase_receipt`

**Tests cited** `TestPurchaseReceipt.test_debit_notes_leave_no_float_residue_in_billed_qty`, `TestPurchaseReceipt.test_debit_notes_keep_a_billed_qty_below_qty_precision`, `TestPurchaseReceipt.test_debit_note_for_returned_goods_keeps_landed_cost`

---

<a id="e-stk-rcpt-dlv-348"></a>

### E-STK-RCPT-DLV-348 · Unused accepted returns

`calculation` · trigger `called-by:get_billed_qty_amount_against_purchase_receipt` · applies to Purchase Receipt · confidence high

Join submitted invoice rows through submitted receipt returns to requested originals excluding rejected warehouse returns. Group by original row and factor and divide summed absolute invoice quantities times invoice factors by original factor. Subtract this from returned quantities flooring at zero.

**Steps**

1. Join submitted invoice rows through submitted receipt returns to requested originals excluding rejected warehouse returns.
2. Group by original row and factor and divide summed absolute invoice quantities times invoice factors by original factor.
3. Subtract this from returned quantities flooring at zero.

**Edge cases**

- Subtract this from returned quantities flooring at zero.

**Formula**

unused = maximum of zero and returned less billed returns

**Evidence** [purchase_receipt.py L1696–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1696-L1728) `get_returned_qty_left_for_invoice_debit_notes`

**Tests cited** `TestPurchaseReceipt.test_debit_notes_on_a_return_in_another_uom_count_in_the_receipt_row_uom`, `TestPurchaseReceipt.test_debit_note_of_receipt_return_leaves_rate_debit_note_a_rate_change`

---

<a id="e-stk-rcpt-dlv-349"></a>

### E-STK-RCPT-DLV-349 · Refresh returned cost

`state` · trigger `called-by:PurchaseReceipt.update_billing_status, PurchaseInvoice.update_billing_status_in_pr` · applies to Purchase Receipt · confidence high

Only with invoice-rate landed cost enabled, refresh each qualifying original receipt’s billing with caller timestamp option and incoming rate adjustment enabled.

**Conditions**

- Only with invoice-rate landed cost enabled, refresh each qualifying original receipt’s billing with caller timestamp option and incoming rate adjustment enabled.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` activates repricing. The schema defaults `set_landed_cost_based_on_purchase_invoice_rate` to disabled.

**Evidence** [purchase_receipt.py L1731–1740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1731-L1740) `update_landed_cost_of_returned_receipts`; [buying_settings.json L175–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L175-L182) `<module>`; [purchase_invoice.py L2235–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2235-L2235) `PurchaseInvoice.update_billing_status_in_pr`

**Tests cited** `TestPurchaseReceipt.test_rate_debit_note_leaves_receipt_cost_without_invoice_rate_landed_cost`, `TestPurchaseReceipt.test_receipt_return_after_debit_note_keeps_landed_cost`

---

<a id="e-stk-rcpt-dlv-350"></a>

### E-STK-RCPT-DLV-350 · Repricing population

`integration` · trigger `called-by:update_landed_cost_of_returned_receipts` · applies to Purchase Receipt · confidence high

Return distinct originals for named returns with a nonblank original row linked to submitted invoice children of return invoices that do not update stock referencing an original invoice row. Do not require the receipt return itself submitted. Empty input returns empty.

**Conditions**

- Return distinct originals for named returns with a nonblank original row linked to submitted invoice children of return invoices that do not update stock referencing an original invoice row.
- Do not require the receipt return itself submitted.

**Steps**

1. Return distinct originals for named returns with a nonblank original row linked to submitted invoice children of return invoices that do not update stock referencing an original invoice row.
2. Do not require the receipt return itself submitted.
3. Empty input returns empty.

**Edge cases**

- Empty input returns empty.

**Evidence** [purchase_receipt.py L1743–1769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1743-L1769) `get_returned_receipts_with_invoice_debit_notes`; [purchase_receipt.py L1687–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1687-L1693) `is_invoice_debit_note`

**Tests cited** `TestPurchaseReceipt.test_receipt_return_row_without_reference_skips_other_debit_notes`

---

<a id="e-stk-rcpt-dlv-351"></a>

### E-STK-RCPT-DLV-351 · Valuation order pool

`calculation` · trigger `called-by:set_amount_difference_with_purchase_invoice` · applies to Purchase Receipt · confidence high

Collect distinct order details of receipt rows without invoice detail. For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions. No matches produce an empty map.

**Conditions**

- Collect distinct order details of receipt rows without invoice detail.
- For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions.

**Steps**

1. Collect distinct order details of receipt rows without invoice detail.
2. For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions.
3. No matches produce an empty map.

**Edge cases**

- For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions.
- No matches produce an empty map.

**Formula**

order amount = sum of `base_net_amount`

**Evidence** [purchase_receipt.py L1772–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1772-L1812) `get_billed_qty_amount_against_purchase_order`

**Tests cited** `TestPurchaseReceipt.test_set_lcv_from_pi_created_against_po`

---

<a id="e-stk-rcpt-dlv-352"></a>

### E-STK-RCPT-DLV-352 · Force incoming repricing

`state` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

After invoice differences are set, the receipt recalculates its valuation rates while preserving outgoing rates, writes every item row back to the database, and, for a Purchase Receipt, marks its Stock Ledger Entry rows for rate recalculation ([E-STK-RCPT-DLV-325](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-325)). It then forces reposting of later stock and accounting entries, whether or not any value changed.

**Conditions**

- For Purchase Receipt mark stock entries for rate recalculation.

**Steps**

1. Refresh valuation preserving outgoing rates and persist all item children directly.
2. For Purchase Receipt mark stock entries for rate recalculation.
3. Force future stock and accounting repost.

**Evidence** [purchase_receipt.py L1815–1824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1824) `adjust_incoming_rate_for_pr`

**Tests cited** `TestPurchaseReceipt.test_rate_debit_note_lowers_landed_cost`, `TestPurchaseReceipt.test_purchase_return_rate_on_repost_ignores_the_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-353"></a>

### E-STK-RCPT-DLV-353 · Accepted returns

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

For requested originals join submitted return items to original detail excluding rejected-warehouse returns. Group by original detail and factor. Divide summed absolute accepted quantities times return factors by original factor. Empty input yields empty mapping.

**Conditions**

- For requested originals join submitted return items to original detail excluding rejected-warehouse returns.

**Steps**

1. For requested originals join submitted return items to original detail excluding rejected-warehouse returns.
2. Group by original detail and factor.
3. Divide summed absolute accepted quantities times return factors by original factor.
4. Empty input yields empty mapping.

**Edge cases**

- Empty input yields empty mapping.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `get_item_wise_returned_qty`, `get_returned_qty_left_for_invoice_debit_notes`, `set_qty_and_amount_net_of_returns`.

**Formula**

returned = sum of absolute return qty × `conversion_factor` divided by original factor

**Evidence** [purchase_receipt.py L1831–1858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1831-L1858) `get_returned_qty_of_rows`

**Tests cited** `TestPurchaseReceipt.test_returned_qty_is_counted_in_the_receipt_row_uom`, `TestPurchaseReceipt.test_invoice_after_return_subtracts_only_accepted_returns`

---

<a id="e-stk-rcpt-dlv-354"></a>

### E-STK-RCPT-DLV-354 · Purchase invoice source

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

Default omitted arguments to empty and parse strings. Load receipt, accepted returns and submitted invoice map. Add numeric quantities already on optional draft by populated `pr_detail`, parsing string targets.

**Conditions**

- On the form this is offered as Debit Note for a submitted return whose `per_billed` is not 100, as Create for a submitted non-return receipt that is not Closed and is billed below 100, and from a Purchase Invoice by fetching submitted non-return receipts whose status is not Closed, Completed or Return Issued.
- The mapping requires read access to the receipt and permission to create the invoice.

**Steps**

1. Default omitted arguments to empty and parse strings.
2. Load receipt, accepted returns and submitted invoice map.
3. Add numeric quantities already on optional draft by populated `pr_detail`, parsing string targets.

**Refused when**

- Closed receipts cannot be invoiced.

**Edge cases**

- Default omitted arguments to empty and parse strings.

**Evidence** [purchase_receipt.py L1862–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1862-L1879) `make_purchase_invoice`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`; [purchase_receipt.js L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L43-L48) `<module>`; [purchase_receipt.js L262–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L262-L266) `<module>`; [purchase_invoice.js L190–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L190-L200) `<module>`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`

**Tests cited** `TestPurchaseReceipt.test_closed_receipt_cannot_be_invoiced`

---

<a id="e-stk-rcpt-dlv-355"></a>

### E-STK-RCPT-DLV-355 · Purchase invoice defaults

`defaulting` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

After checking for items set internal invoice links. Choose payment terms from supplier then supplier group then company. Run invoice load and defaults, optionally merge taxes then calculate taxes and totals and set payment schedule.

**Conditions**

- After checking for items set internal invoice links.

**Steps**

1. After checking for items set internal invoice links.
2. Choose payment terms from supplier then supplier group then company.
3. Run invoice load and defaults, optionally merge taxes then calculate taxes and totals and set payment schedule.

**Refused when**

- Empty target reports all items billed or returned.

**Edge cases**

- The payment terms template found this way replaces any already on the target, and falls back to the company's template last.

**Evidence** [purchase_receipt.py L1881–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1881-L1895) `make_purchase_invoice.set_missing_values`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`; [party.py L941–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L941-L950) `get_payment_terms_template`

**Tests cited** `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-356"></a>

### E-STK-RCPT-DLV-356 · Pending receipt quantity

`calculation` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

Start with accepted or, when billing rejects, received quantity less invoiced. In rejected mode ignore returns. Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns. For smaller returns reduce pending and clear returns. Save remaining return balance and old source name. Set target quantity, clear rejection and multiply by factor rounded at conversion precision to set stock quantity.

**Conditions**

- Start with accepted or, when billing rejects, received quantity less invoiced.
- In rejected mode ignore returns.
- Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns.
- For smaller returns reduce pending and clear returns.

**Steps**

1. Start with accepted or, when billing rejects, received quantity less invoiced.
2. In rejected mode ignore returns.
3. Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns.
4. For smaller returns reduce pending and clear returns.
5. Save remaining return balance and old source name.
6. Set target quantity, clear rejection and multiply by factor rounded at conversion precision to set stock quantity.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` switches basis. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled.

**Edge cases**

- Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns.

**Formula**

`stock_qty` = `pending_qty` × rounded `conversion_factor`

**Evidence** [purchase_receipt.py L1897–1904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1897-L1904) `make_purchase_invoice.update_item`; [purchase_receipt.py L1906–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1906-L1925) `make_purchase_invoice.get_pending_qty`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`

**Tests cited** `TestPurchaseReceipt.test_make_purchase_invoice_from_pr_for_returned_qty`, `TestPurchaseReceipt.test_make_purchase_invoice_from_pr_with_returned_qty_duplicate_items`, `TestPurchaseReceipt.test_purchase_receipt_bill_for_rejected_quantity_in_purchase_invoice`, `TestPurchaseReceipt.test_invoice_after_return_subtracts_only_accepted_returns`

---

<a id="e-stk-rcpt-dlv-357"></a>

### E-STK-RCPT-DLV-357 · Invoice mapping fields

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

Only map submitted receipts, all rows unless `filtered_children` supplied and nonempty. Keep positive pending for ordinary rows and negative for returns. Map supplier warehouse, return flag, bill date, receipt and order references, accepted quantity to received quantity, asset flag, location, category and composite asset. Reset purchase taxes unless merging, when direct tax mapping is suppressed.

**Conditions**

- Only map submitted receipts, all rows unless `filtered_children` supplied and nonempty.
- Keep positive pending for ordinary rows and negative for returns.
- Reset purchase taxes unless merging, when direct tax mapping is suppressed.

**Steps**

1. Only map submitted receipts, all rows unless `filtered_children` supplied and nonempty.
2. Keep positive pending for ordinary rows and negative for returns.
3. Map supplier warehouse, return flag, bill date, receipt and order references, accepted quantity to received quantity, asset flag, location, category and composite asset.
4. Reset purchase taxes unless merging, when direct tax mapping is suppressed.

**Refused when**

- Nonsubmitted sources fail invoice mapping.

**Edge cases**

- Keep positive pending for ordinary rows and negative for returns.
- The invoice row's `received_qty` is copied from the receipt row's accepted `qty` and is not reduced to the pending quantity by this mapping.

**Evidence** [purchase_receipt.py L1927–1930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1927-L1930) `make_purchase_invoice.select_item`; [purchase_receipt.py L1932–1976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1932-L1976) `make_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_make_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-358"></a>

### E-STK-RCPT-DLV-358 · Internal invoice link

`state` · trigger `called-by:make_purchase_invoice.set_missing_values` · applies to Purchase Receipt · confidence high

Skip returns and external receipts. Match purchase invoice rows via receipt detail to delivery detail and its unambiguous sales invoice row. Write matching detail names. Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear. Unmatched invoice lines retain their previous row link.

**Conditions**

- Skip returns and external receipts.
- Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear.

**Steps**

1. Skip returns and external receipts.
2. Match purchase invoice rows via receipt detail to delivery detail and its unambiguous sales invoice row.
3. Write matching detail names.
4. Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear.
5. Unmatched invoice lines retain their previous row link.

**Edge cases**

- Skip returns and external receipts.
- Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear.

**Evidence** [purchase_receipt.py L1979–1997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1979-L1997) `set_internal_sales_invoice_references`

**Tests cited** `TestPurchaseReceipt.test_purchase_invoice_from_internal_receipt_links_its_sales_invoice`

---

<a id="e-stk-rcpt-dlv-359"></a>

### E-STK-RCPT-DLV-359 · Unique sales invoice row

`integration` · trigger `called-by:set_internal_sales_invoice_references` · applies to Purchase Receipt · confidence high

Read explicit invoice links on requested delivery rows. Fetch submitted positive invoice children referencing those deliveries or named by those links. Prefer each invoice child’s direct delivery detail else expand its reverse links. Return only unique candidates per detail or empty without input.

**Conditions**

- Return only unique candidates per detail or empty without input.

**Steps**

1. Read explicit invoice links on requested delivery rows.
2. Fetch submitted positive invoice children referencing those deliveries or named by those links.
3. Prefer each invoice child’s direct delivery detail else expand its reverse links.
4. Return only unique candidates per detail or empty without input.

**Edge cases**

- Return only unique candidates per detail or empty without input.

**Evidence** [purchase_receipt.py L2000–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2000-L2024) `get_sales_invoice_items`

**Tests cited** `TestPurchaseReceipt.test_purchase_invoice_from_internal_receipt_links_its_sales_invoice`

---

<a id="e-stk-rcpt-dlv-360"></a>

### E-STK-RCPT-DLV-360 · Invoice quantity lookup

`calculation` · trigger `called-by:make_purchase_invoice` · applies to Purchase Receipt · confidence high

For submitted invoice items referencing this receipt sum transaction quantity by receipt detail. Exclude parent returns unless receipt billing updates are enabled. No unit conversion applies.

**Conditions**

- For submitted invoice items referencing this receipt sum transaction quantity by receipt detail.
- Exclude parent returns unless receipt billing updates are enabled.

**Steps**

1. For submitted invoice items referencing this receipt sum transaction quantity by receipt detail.
2. Exclude parent returns unless receipt billing updates are enabled.
3. No unit conversion applies.

**Edge cases**

- No unit conversion applies.

**Formula**

invoiced = sum of qty by `pr_detail`

**Evidence** [purchase_receipt.py L2027–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2027-L2042) `get_invoiced_qty_map`

**Tests cited** `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_qty_billing`, `TestPurchaseReceipt.test_receipt_neutral_debit_note_stays_out_of_later_billing`

---

<a id="e-stk-rcpt-dlv-361"></a>

### E-STK-RCPT-DLV-361 · Return rejected warehouse

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return_against_rejected_warehouse` · applies to Purchase Receipt · confidence high

Require submitted receipt and select only rows with rejected quantity. Map remaining rejected stock as negative ordinary quantity, clear rejection and rejected warehouse, use original rejected location as warehouse and copy quantity to received. Mark `return_qty_from_rejected_warehouse`. Drop rows rounding to zero at quantity precision.

**Conditions**

- Require submitted receipt and select only rows with rejected quantity.
- The form offers this when any row has `rejected_qty` above 0, through a check box that is on by default; unchecking it makes the ordinary return instead.

**Steps**

1. Require submitted receipt and select only rows with rejected quantity.
2. Map remaining rejected stock as negative ordinary quantity, clear rejection and rejected warehouse, use original rejected location as warehouse and copy quantity to received.
3. Mark `return_qty_from_rejected_warehouse`.
4. Drop rows rounding to zero at quantity precision.

**Refused when**

- Nonsubmitted sources fail mapping.
- An empty remainder reports rejected stock already returned.

**Edge cases**

- Map remaining rejected stock as negative ordinary quantity, clear rejection and rejected warehouse, use original rejected location as warehouse and copy quantity to received.
- Drop rows rounding to zero at quantity precision.
- Header handling is that of any return ([E-STK-RCPT-DLV-250](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-250)), and a row unit that cannot hold the remainder exactly is changed to the stock unit ([E-STK-RCPT-DLV-252](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-252)).

**Evidence** [purchase_receipt.py L2046–2049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2046-L2049) `make_purchase_return_against_rejected_warehouse`; [sales_and_purchase_return.py L990–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L990-L996) `make_return_doc`; [sales_and_purchase_return.py L1155–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1169) `make_return_doc`; [sales_and_purchase_return.py L1195–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1195-L1205) `make_return_doc`; [purchase_receipt.js L296–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L296-L315) `<module>`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_for_rejected_qty`, `TestPurchaseReceipt.test_return_from_rejected_warehouse_bought_in_another_uom`, `TestPurchaseReceipt.test_purchase_return_from_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-362"></a>

### E-STK-RCPT-DLV-362 · Ordinary purchase return

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return` · applies to Purchase Receipt · confidence high

Map submitted receipt rows with accepted or rejected quantities to a return referencing source. Disable and clear pricing rules and header warehouse. Negate Actual taxes and populated discount then recompute totals. Return remaining accepted and rejected stock in representable units and separately negate original stock less returned stock. Carry order, original row, rejected warehouse and delivery references.

**Conditions**

- Map submitted receipt rows with accepted or rejected quantities to a return referencing source.

**Steps**

1. Map submitted receipt rows with accepted or rejected quantities to a return referencing source.
2. Disable and clear pricing rules and header warehouse.
3. Negate Actual taxes and populated discount then recompute totals.
4. Return remaining accepted and rejected stock in representable units and separately negate original stock less returned stock.
5. Carry order, original row, rejected warehouse and delivery references.

**Refused when**

- Nonsubmitted receipts fail return mapping.

**Edge cases**

- A row already returned in full is still mapped, with zero quantities, because the row filter looks at the original quantities.
- Serial and batch inputs on the mapped rows follow [E-STK-RCPT-DLV-253](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-253).

**Evidence** [purchase_receipt.py L2053–2056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2053-L2056) `make_purchase_return`; [sales_and_purchase_return.py L846–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L846-L852) `make_return_doc`; [sales_and_purchase_return.py L878–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L878-L880) `make_return_doc`; [sales_and_purchase_return.py L919–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L919-L929) `make_return_doc`; [sales_and_purchase_return.py L942–968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L968) `make_return_doc`; [sales_and_purchase_return.py L982–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L982-L988) `make_return_doc`; [sales_and_purchase_return.py L1155–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1181) `make_return_doc`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_partial`, `TestPurchaseReceipt.test_purchase_return_full`, `TestPurchaseReceipt.test_purchase_return_from_accepted_and_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-363"></a>

### E-STK-RCPT-DLV-363 · Warehouse return balance

`calculation` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return` · applies to Purchase Receipt · confidence high

Read submitted returns for original, supplier and row. Per warehouse accumulate absolute quantities, absolute stored stock for accepted and absolute converted stock for rejected, plus absolute transaction quantities times conversion for both. Subtract converted totals from corresponding original converted quantities. If either remainder fails whole-unit or rounded stock roundtrip at row precisions switch both to stock units and divide prices, discount and amount margin by factor at field precisions. Negate each remainder divided by effective factor or one rounded at field precision.

**Conditions**

- Read submitted returns for original, supplier and row.
- Per warehouse accumulate absolute quantities, absolute stored stock for accepted and absolute converted stock for rejected, plus absolute transaction quantities times conversion for both.
- If either remainder fails whole-unit or rounded stock roundtrip at row precisions switch both to stock units and divide prices, discount and amount margin by factor at field precisions.

**Steps**

1. Read submitted returns for original, supplier and row.
2. Per warehouse accumulate absolute quantities, absolute stored stock for accepted and absolute converted stock for rejected, plus absolute transaction quantities times conversion for both.
3. Subtract converted totals from corresponding original converted quantities.
4. If either remainder fails whole-unit or rounded stock roundtrip at row precisions switch both to stock units and divide prices, discount and amount margin by factor at field precisions.
5. Negate each remainder divided by effective factor or one rounded at field precision.

**Formula**

remaining stock = original quantity × factor − returned converted quantity

**Evidence** [purchase_receipt.py L2053–2056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2053-L2056) `make_purchase_return`; [sales_and_purchase_return.py L669–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L669-L729) `get_returned_qty_map_for_purchase_flow`; [sales_and_purchase_return.py L784–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L825) `get_stock_qty_left_to_return`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_for_multi_uom`, `TestPurchaseReceipt.test_purchase_return_with_and_without_return_against_rejected_qty`, `TestPurchaseReceipt.test_rejected_warehouse_return_after_accepted_return`, `TestPurchaseReceipt.test_accepted_return_after_rejected_warehouse_return`

---

<a id="e-stk-rcpt-dlv-364"></a>

### E-STK-RCPT-DLV-364 · Receipt status access

`permission` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.update_purchase_receipt_status` · applies to Purchase Receipt · confidence high

Load named receipt requiring submit permission. Apply requested status only to submitted receipts.

**Conditions**

- Apply requested status only to submitted receipts.
- The form offers Close on a submitted non-return receipt and Reopen on a Closed one, both to users with submit permission.

**Refused when**

- Submit permission denial prevents the change.
- Draft and cancelled receipts cannot close or reopen.

**Edge cases**

- The requested status value is not checked here; the status evaluation of [E-STK-RCPT-DLV-317](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-317) decides the outcome.

**Evidence** [purchase_receipt.py L2060–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2060-L2065) `update_purchase_receipt_status`; [purchase_receipt.js L249–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L249-L252) `<module>`; [purchase_receipt.js L279–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L279-L281) `<module>`

**Tests cited** `TestPurchaseReceipt.test_closed_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-365"></a>

### E-STK-RCPT-DLV-365 · Material transfer

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_stock_entry` · applies to Purchase Receipt · confidence high

Map receipt to Stock Entry with warehouse as source, receipt parent as reference and batch carried through. Set both entry type and purpose to Material Transfer then run defaults. This mapping specifies no status restriction.

**Conditions**

- Map receipt to Stock Entry with warehouse as source, receipt parent as reference and batch carried through.

**Steps**

1. Map receipt to Stock Entry with warehouse as source, receipt parent as reference and batch carried through.
2. Set both entry type and purpose to Material Transfer then run defaults.
3. This mapping specifies no status restriction.

**Edge cases**

- This mapping specifies no status restriction.
- Each row is mapped with its full quantity; earlier transfers from the receipt are not deducted and rejected stock is not mapped.
- The form offers this on a submitted non-return receipt that is not Closed; the server mapping itself does not check the document status.

**Evidence** [purchase_receipt.py L2069–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2069-L2125) `make_stock_entry`; [purchase_receipt.py L2070–2073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2070-L2073) `make_stock_entry.set_missing_values`; [purchase_receipt.js L256–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L256-L260) `<module>`

**Tests cited** `TestPurchaseReceipt.test_stock_transfer_from_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-366"></a>

### E-STK-RCPT-DLV-366 · Transfer tracking

`defaulting` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_stock_entry` · applies to Purchase Receipt · confidence high

For a source bundle read nonblank serial and batch entries by index. One distinct batch enables legacy mode and fills batch. Multiple batches without serials duplicate an outward package for source item and warehouse. Serial results enable legacy mode and populate newline-separated numbers.

**Conditions**

- For a source bundle read nonblank serial and batch entries by index.
- Multiple batches without serials duplicate an outward package for source item and warehouse.

**Steps**

1. For a source bundle read nonblank serial and batch entries by index.
2. One distinct batch enables legacy mode and fills batch.
3. Multiple batches without serials duplicate an outward package for source item and warehouse.
4. Serial results enable legacy mode and populate newline-separated numbers.

**Edge cases**

- The duplicated bundle is saved while the Stock Entry is still an unsaved draft, so abandoning the draft leaves the bundle behind.
- Only the accepted bundle of the row is used.

**Evidence** [purchase_receipt.py L2075–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2075-L2102) `make_stock_entry.update_item`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_batch_bundle.py L721–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L721-L738) `get_batches_from_bundle`; [serial_batch_bundle.py L1294–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1294-L1317) `SerialBatchCreation.duplicate_package`

**Tests cited** `TestPurchaseReceipt.test_stock_transfer_from_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-367"></a>

### E-STK-RCPT-DLV-367 · Internal delivery request

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_inter_company_delivery_note` · applies to Purchase Receipt · confidence high

Use the shared cross-company mapping from receipt to delivery with optional target. Map source warehouse to target warehouse and require positive quantity after accepted returns.

**Conditions**

- Use the shared cross-company mapping from receipt to delivery with optional target.
- Map source warehouse to target warehouse and require positive quantity after accepted returns.
- The form offers this on a submitted receipt of an internal supplier that has no `inter_company_reference`.

**Steps**

1. Use the shared cross-company mapping from receipt to delivery with optional target.
2. Map source warehouse to target warehouse and require positive quantity after accepted returns.

**Edge cases**

- Party choice, addresses and pricing follow [E-STK-RCPT-DLV-968](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-968), [E-STK-RCPT-DLV-258](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-258) and [E-STK-RCPT-DLV-969](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-969); earlier delivery notes made from the receipt are not deducted, only accepted returns.

**Evidence** [purchase_receipt.py L2129–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2129-L2130) `make_inter_company_delivery_note`; [delivery_note.py L1925–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1925-L1933) `make_inter_company_transaction`; [delivery_note.py L2099–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2099-L2103) `has_pending_inter_company_qty`; [purchase_receipt.js L57–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L57-L62) `<module>`

**Tests cited** `TestPurchaseReceipt.test_inter_company_delivery_note_maps_the_kept_qty_of_a_submitted_receipt`

---

<a id="e-stk-rcpt-dlv-368"></a>

### E-STK-RCPT-DLV-368 · Regional accounting extension

`integration` · trigger `called-by:get_gl_entries` · applies to Purchase Receipt · confidence high

The regional receipt accounting hook leaves the ledger list unchanged by default. The India Compliance application overrides it with its handling of ineligible input tax credit (described by rule [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144)).

**Edge cases**

- The default regional receipt accounting hook leaves the supplied ledger list unchanged.

**Evidence** [purchase_receipt.py L2134–2135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2134-L2135) `update_regional_gl_entries`; [hooks.py L398–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L398-L400) `<module>`

---

<a id="e-stk-rcpt-dlv-369"></a>

### E-STK-RCPT-DLV-369 · Start landed voucher

`permission` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_lcv` · applies to Purchase Receipt · confidence high

Accept only Purchase Receipt or Purchase Invoice and require access to the source without checking a voucher creation grant here. Create an unsaved voucher with source company and one receipt reference carrying type, name, supplier and base grand total. Fetch items then return dictionary.

**Conditions**

- Accept only Purchase Receipt or Purchase Invoice and require access to the source without checking a voucher creation grant here.
- Create an unsaved voucher with source company and one receipt reference carrying type, name, supplier and base grand total.

**Refused when**

- Other types are denied as invalid.
- Source access denial prevents creation.

**Edge cases**

- The fetched cost rows cover only stock or fixed asset items, in table order, with the row's `base_net_rate` and `base_net_amount`; a missing cost center takes the company default.
- Fetching also requires select access to the receipt document. The source's submission status is not checked here; the form button on a receipt appears only when it is submitted.

**Evidence** [purchase_receipt.py L2139–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2139-L2166) `make_lcv`; [landed_cost_voucher.py L63–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L63-L83) `LandedCostVoucher.get_items_from_purchase_receipts`; [landed_cost_voucher.py L636–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L636-L665) `get_pr_items`; [landed_cost_voucher.py L608–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L608-L612) `check_receipt_document_access`; [purchase_receipt.js L86–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L86-L94) `<module>`

**Tests cited** `TestLandedCostVoucher.test_stock_manager_gets_items_from_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-370"></a>

### E-STK-RCPT-DLV-370 · Provision pair

`posting` · trigger `called-by:PurchaseReceipt.add_provisional_gl_entry, PurchaseInvoice.make_provisional_gl_entry` · applies to Purchase Receipt · confidence high

Normally credit provisional and debit item expense at base amount. In reverse negate supplied amount and resolve expense from explicit receipt detail or invoice row reference, retaining currencies looked up before replacement. Direct invoice reversal uses the lesser invoice and receipt quantity times receipt rate and exchange rate only with existing provision. Order reversals use allocated quantity times receipt rate and exchange. Carry supplied posting date, item name, center, project and remarks or service fallback.

**Conditions**

- In reverse negate supplied amount and resolve expense from explicit receipt detail or invoice row reference, retaining currencies looked up before replacement.
- Direct invoice reversal uses the lesser invoice and receipt quantity times receipt rate and exchange rate only with existing provision.

**Steps**

1. Normally credit provisional and debit item expense at base amount.
2. In reverse negate supplied amount and resolve expense from explicit receipt detail or invoice row reference, retaining currencies looked up before replacement.
3. Direct invoice reversal uses the lesser invoice and receipt quantity times receipt rate and exchange rate only with existing provision.
4. Order reversals use allocated quantity times receipt rate and exchange.
5. Carry supplied posting date, item name, center, project and remarks or service fallback.

**Edge cases**

- Carry supplied posting date, item name, center, project and remarks or service fallback.
- An invoice row linked to a receipt whose receipt row has no posted provision gets no reversal at all, including no order-based one.
- The direct reversal multiplies the invoice quantity by the receipt rate without converting between units.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense | Provisional | Company base amount or negative supplied reversal | Reverse both sides with originating voucher |

**Evidence** [purchase_receipt.py L2169–2215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2169-L2215) `post_provisional_gl_entry`; [purchase_invoice.py L1573–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1573-L1604) `PurchaseInvoice.make_provisional_gl_entry`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_provisional_accounting`, `TestPurchaseReceipt.test_invoice_repost_replaces_legacy_receipt_owned_provisional_reversal`, `TestPurchaseReceipt.test_receipt_repost_keeps_invoice_provisional_reversal`

---

<a id="e-stk-rcpt-dlv-371"></a>

### E-STK-RCPT-DLV-371 · Order-only reversals

`calculation` · trigger `called-by:PurchaseInvoice.get_provisional_accounts` · applies to Purchase Receipt · confidence high

Consider invoice items with order detail and no receipt detail. Exit empty without such items or eligible receipts. Compute replay balances, posted totals and factors once. Skip missing order groups. For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor. Return row and scaled quantity pairs per invoice item excluding products rounding to zero at nine places.

**Conditions**

- Consider invoice items with order detail and no receipt detail.
- Exit empty without such items or eligible receipts.
- Skip missing order groups.
- For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor.
- The invoice calls this only when the company setting `enable_provisional_accounting_for_non_stock_items` is on.

**Steps**

1. Consider invoice items with order detail and no receipt detail.
2. Exit empty without such items or eligible receipts.
3. Compute replay balances, posted totals and factors once.
4. Skip missing order groups.
5. For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor.
6. Return row and scaled quantity pairs per invoice item excluding products rounding to zero at nine places.

**Edge cases**

- Consider invoice items with order detail and no receipt detail.
- Exit empty without such items or eligible receipts.
- Skip missing order groups.
- For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor.
- Return row and scaled quantity pairs per invoice item excluding products rounding to zero at nine places.
- Invoice rows are handled in table order and share one set of open quantities, so an earlier row reduces what later rows can reverse or restore.

**Formula**

scaled quantity = allocated quantity × factor

**Evidence** [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`; [purchase_invoice.py L1224–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1224-L1228) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1532–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1532-L1533) `PurchaseInvoice.get_provisional_accounts`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-stk-rcpt-dlv-372"></a>

### E-STK-RCPT-DLV-372 · Reconcile provision history

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

For each order detail value positive open quantities at receipt rate times exchange rate. Value kept less open separately as replayed reversal. Divide posted booked less reversed by replayed open for open factor, and posted reversed by replayed reversal for reversed factor using protected ratios.

**Conditions**

- For each order detail value positive open quantities at receipt rate times exchange rate.
- Divide posted booked less reversed by replayed open for open factor, and posted reversed by replayed reversal for reversed factor using protected ratios.

**Steps**

1. For each order detail value positive open quantities at receipt rate times exchange rate.
2. Value kept less open separately as replayed reversal.
3. Divide posted booked less reversed by replayed open for open factor, and posted reversed by replayed reversal for reversed factor using protected ratios.

**Formula**

unit amount = rate × `conversion_rate`

**Evidence** [purchase_receipt.py L2248–2261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2248-L2261) `get_posted_to_replayed_factors`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_clears_the_whole_open_provision`, `TestPurchaseReceipt.test_order_invoices_submitted_out_of_order_clear_the_provision`

---

<a id="e-stk-rcpt-dlv-373"></a>

### E-STK-RCPT-DLV-373 · Credit restore factor

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

When original invoice row is absent or quantity zero use aggregate reversed factor. Otherwise take negative current quantity divided by original quantity capped above at one. Divide original reversed value times this share by negative summed allocation value at receipt rate and exchange using protected ratio.

**Conditions**

- When original invoice row is absent or quantity zero use aggregate reversed factor.
- Otherwise take negative current quantity divided by original quantity capped above at one.

**Steps**

1. When original invoice row is absent or quantity zero use aggregate reversed factor.
2. Otherwise take negative current quantity divided by original quantity capped above at one.
3. Divide original reversed value times this share by negative summed allocation value at receipt rate and exchange using protected ratio.

**Edge cases**

- When original invoice row is absent or quantity zero use aggregate reversed factor.
- Otherwise take negative current quantity divided by original quantity capped above at one.
- Divide original reversed value times this share by negative summed allocation value at receipt rate and exchange using protected ratio.

**Formula**

restore factor = proportional original reversal / negative replayed release value

**Evidence** [purchase_receipt.py L2264–2270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2264-L2270) `get_restore_factor`; [purchase_receipt.py L2284–2285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2284-L2285) `get_reversal_amount`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-stk-rcpt-dlv-374"></a>

### E-STK-RCPT-DLV-374 · Protected provision ratio

`calculation` · trigger `called-by:get_posted_to_replayed_factors` · applies to Purchase Receipt · confidence high

Return zero if either posted or replayed value rounds to nonpositive at nine places. Otherwise divide unrounded inputs and round ratio to nine places.

**Conditions**

- Return zero if either posted or replayed value rounds to nonpositive at nine places.
- Otherwise divide unrounded inputs and round ratio to nine places.

**Steps**

1. Return zero if either posted or replayed value rounds to nonpositive at nine places.
2. Otherwise divide unrounded inputs and round ratio to nine places.

**Edge cases**

- Return zero if either posted or replayed value rounds to nonpositive at nine places.
- Otherwise divide unrounded inputs and round ratio to nine places.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_posted_to_replayed_factors`, `get_restore_factor`.

**Formula**

ratio = rounded `posted_amount` / `replayed_amount`

**Evidence** [purchase_receipt.py L2273–2277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2273-L2277) `get_ratio`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_clears_the_whole_open_provision`

---

<a id="e-stk-rcpt-dlv-375"></a>

### E-STK-RCPT-DLV-375 · Provision accounting population

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Map eligible receipts to order details, extending through submitted receipt children referencing them and other invoice rows with receipt detail. Sum provisional balances of this set by order less own direct reversals. For other invoice rows without receipt link negate balances and sum separately by order, retaining individual reversal amounts.

**Conditions**

- Map eligible receipts to order details, extending through submitted receipt children referencing them and other invoice rows with receipt detail.
- For other invoice rows without receipt link negate balances and sum separately by order, retaining individual reversal amounts.

**Steps**

1. Map eligible receipts to order details, extending through submitted receipt children referencing them and other invoice rows with receipt detail.
2. Sum provisional balances of this set by order less own direct reversals.
3. For other invoice rows without receipt link negate balances and sum separately by order, retaining individual reversal amounts.

**Formula**

posted open = booked less reversed

**Evidence** [purchase_receipt.py L2288–2308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2288-L2308) `get_posted_provision`; [purchase_receipt.py L2328–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2328-L2334) `get_receipt_return_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_with_a_receipt_row_reverses_the_provision_once`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`

---

<a id="e-stk-rcpt-dlv-376"></a>

### E-STK-RCPT-DLV-376 · Current direct reversal

`calculation` · trigger `called-by:get_posted_provision` · applies to Purchase Receipt · confidence high

For submitted invoice only sum per order the lesser invoice quantity and matched provision receipt quantity times receipt rate and exchange. Ignore unrelated details.

**Conditions**

- For submitted invoice only sum per order the lesser invoice quantity and matched provision receipt quantity times receipt rate and exchange.
- Ignore unrelated details.

**Steps**

1. For submitted invoice only sum per order the lesser invoice quantity and matched provision receipt quantity times receipt rate and exchange.
2. Ignore unrelated details.

**Formula**

amount = minimum quantity × rate × `conversion_rate`

**Evidence** [purchase_receipt.py L2311–2325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2311-L2325) `get_own_receipt_row_reversals`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_with_a_receipt_row_reverses_the_provision_once`

---

<a id="e-stk-rcpt-dlv-377"></a>

### E-STK-RCPT-DLV-377 · Other invoice history

`integration` · trigger `called-by:get_posted_provision` · applies to Purchase Receipt · confidence high

Read rows on submitted invoices excluding current where receipt detail belongs to booking set or order detail belongs to its values. Key by row name and prefer order detail resolved through receipt link.

**Conditions**

- Read rows on submitted invoices excluding current where receipt detail belongs to booking set or order detail belongs to its values.

**Steps**

1. Read rows on submitted invoices excluding current where receipt detail belongs to booking set or order detail belongs to its values.
2. Key by row name and prefer order detail resolved through receipt link.

**Evidence** [purchase_receipt.py L2337–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2337-L2358) `get_other_invoice_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_submitted_out_of_order_clear_the_provision`

---

<a id="e-stk-rcpt-dlv-378"></a>

### E-STK-RCPT-DLV-378 · Provisional ledger balances

`calculation` · trigger `called-by:get_posted_provision` · applies to Purchase Receipt · confidence high

Sum credit less debit by voucher detail for supplied names and provisional accounts excluding cancelled entries and current invoice voucher number.

**Conditions**

- Sum credit less debit by voucher detail for supplied names and provisional accounts excluding cancelled entries and current invoice voucher number.

**Formula**

balance = sum of credit − debit

**Evidence** [purchase_receipt.py L2361–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2361-L2374) `get_provisional_balances`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`

---

<a id="e-stk-rcpt-dlv-379"></a>

### E-STK-RCPT-DLV-379 · Provision receipt order

`integration` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Join submitted nonreturn receipts by requested order details and order by posting date, time then creation. Read name, quantity, rate, provisional account and exchange. Fill absent account from cached company default before grouping. The company supplies a fallback account but does not filter this query.

**Conditions**

- Fill absent account from cached company default before grouping.

**Steps**

1. Join submitted nonreturn receipts by requested order details and order by posting date, time then creation.
2. Read name, quantity, rate, provisional account and exchange.
3. Fill absent account from cached company default before grouping.
4. The company supplies a fallback account but does not filter this query.

**Edge cases**

- Fill absent account from cached company default before grouping.
- The company supplies a fallback account but does not filter this query.

**Evidence** [purchase_receipt.py L2377–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2377-L2402) `get_provisional_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`

---

<a id="e-stk-rcpt-dlv-380"></a>

### E-STK-RCPT-DLV-380 · Provision evidence

`integration` · trigger `called-by:get_provisional_receipt_rows` · applies to Purchase Receipt · confidence high

Keep only rows whose detail name occurs on uncancelled receipt ledger entries using any candidate provisional account. Group by order detail retaining incoming order. Empty input yields empty result.

**Conditions**

- Keep only rows whose detail name occurs on uncancelled receipt ledger entries using any candidate provisional account.

**Steps**

1. Keep only rows whose detail name occurs on uncancelled receipt ledger entries using any candidate provisional account.
2. Group by order detail retaining incoming order.
3. Empty input yields empty result.

**Edge cases**

- Empty input yields empty result.

**Evidence** [purchase_receipt.py L2405–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2405-L2429) `group_rows_with_provisional_entries`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`

---

<a id="e-stk-rcpt-dlv-381"></a>

### E-STK-RCPT-DLV-381 · Replay open units

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Set kept quantity to receipt quantity plus signed returns less direct billed units. Initialize open balances from kept then consume other order-only invoicing in receipt order. The direct receipt query includes the current submitted invoice. Only the order-only pass excludes it.

**Conditions**

- Initialize open balances from kept then consume other order-only invoicing in receipt order.
- Only the order-only pass excludes it.

**Steps**

1. Set kept quantity to receipt quantity plus signed returns less direct billed units.
2. Initialize open balances from kept then consume other order-only invoicing in receipt order.
3. The direct receipt query includes the current submitted invoice.
4. Only the order-only pass excludes it.

**Formula**

`kept_qty` = qty + returned quantity − direct billed quantity

**Evidence** [purchase_receipt.py L2432–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2432-L2445) `get_unreversed_receipt_qty`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_skips_receipt_qty_billed_directly`, `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

---

<a id="e-stk-rcpt-dlv-382"></a>

### E-STK-RCPT-DLV-382 · Signed provision returns

`calculation` · trigger `called-by:get_unreversed_receipt_qty` · applies to Purchase Receipt · confidence high

Sum signed item quantities on submitted receipt returns by requested original row. No rejected-warehouse exclusion applies here.

**Steps**

1. Sum signed item quantities on submitted receipt returns by requested original row.
2. No rejected-warehouse exclusion applies here.

**Edge cases**

- No rejected-warehouse exclusion applies here.

**Formula**

returns = sum of qty

**Evidence** [purchase_receipt.py L2448–2459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2448-L2459) `get_returned_receipt_qty`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

---

<a id="e-stk-rcpt-dlv-383"></a>

### E-STK-RCPT-DLV-383 · Replay invoice totals

`calculation` · trigger `called-by:get_unreversed_receipt_qty` · applies to Purchase Receipt · confidence high

Sum submitted invoice quantities grouped by chosen reference among supplied names. With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Conditions**

- With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Steps**

1. Sum submitted invoice quantities grouped by chosen reference among supplied names.
2. With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Edge cases**

- With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Formula**

invoiced = sum of qty

**Evidence** [purchase_receipt.py L2462–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2462-L2477) `get_invoiced_qty`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_skips_receipt_qty_billed_directly`

---

<a id="e-stk-rcpt-dlv-384"></a>

### E-STK-RCPT-DLV-384 · Consume open provisions

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

In input order while demand positive take lesser of demand and open quantity. Record positive allocations only and reduce both balances. Unfilled demand produces no extra allocation.

**Conditions**

- Record positive allocations only and reduce both balances.

**Steps**

1. In input order while demand positive take lesser of demand and open quantity.
2. Record positive allocations only and reduce both balances.
3. Unfilled demand produces no extra allocation.

**Edge cases**

- Unfilled demand produces no extra allocation.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_order_billing_provisional_reversals`, `get_unreversed_receipt_qty`.

**Formula**

`allocated_qty` = minimum of qty and row open quantity

**Evidence** [purchase_receipt.py L2480–2492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2480-L2492) `allocate_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`

---

<a id="e-stk-rcpt-dlv-385"></a>

### E-STK-RCPT-DLV-385 · Release provisions

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

In reverse order while request positive take lesser of requested quantity and kept less open. Record only positive releases as negative allocations, raising open quantity and reducing request.

**Conditions**

- Record only positive releases as negative allocations, raising open quantity and reducing request.

**Steps**

1. In reverse order while request positive take lesser of requested quantity and kept less open.
2. Record only positive releases as negative allocations, raising open quantity and reducing request.

**Edge cases**

- Record only positive releases as negative allocations, raising open quantity and reducing request.

**Formula**

`released_qty` = minimum of qty and `kept_qty` less open quantity

**Evidence** [purchase_receipt.py L2495–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2495-L2507) `release_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-stk-rcpt-dlv-386"></a>

### E-STK-RCPT-DLV-386 · Purchase Receipt · link field filters in the form

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt form narrows its link choices. `wip_composite_asset` on item rows offers only assets whose `asset_type` is Composite Asset and whose `docstatus` is 0. `taxes_and_charges` offers templates of the receipt's company. `expense_account` on item rows uses the `get_expense_account` query limited to the company and to accounts that are not disabled. Row `project` excludes projects whose status is Completed or Cancelled, `select_print_heading` excludes cancelled headings, and row `bom` offers only active, submitted bills of materials of that row's `item_code`.

**Conditions**

- These are browser-side choice filters; they do not by themselves refuse a saved value.

**Evidence** [purchase_receipt.js L20–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L20-L30) `<module>`; [purchase_receipt.js L169–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L169-L177) `<module>`; [purchase_receipt.js L400–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L400-L421) `<module>`

---

<a id="e-stk-rcpt-dlv-387"></a>

### E-STK-RCPT-DLV-387 · Purchase Receipt · rate lock for rows linked to a purchase order

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

On refresh of a draft receipt that is not a return, the form reads `maintain_same_rate` from Buying Settings. When it is on, the form walks the item rows and sets the grid column `rate` read-only when the row has both `purchase_order` and `purchase_order_item`. Because the property is set on the whole grid column and not per row, the last row processed decides it for all rows. When the setting is off nothing is changed.

**Conditions**

- `docstatus` is 0 and `is_return` is not set.

**Settings**

- Buying Settings `maintain_same_rate`: when on, locks the rate column according to the purchase order links.

**Open questions**

- Whether the framework applies this grid property per row or per column beyond what this call shows is not established from these sources.

**Evidence** [purchase_receipt.js L70–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L70-L84) `<module>`

---

<a id="e-stk-rcpt-dlv-388"></a>

### E-STK-RCPT-DLV-388 · Purchase Receipt · get items from a purchase invoice

`integration` · trigger `client` · applies to Purchase Receipt · confidence high

A draft receipt offers Get Items From Purchase Invoice. A supplier must be chosen first. The picker lists submitted invoices (`docstatus` 1) of that supplier and company whose `per_received` is below 100 and whose `update_stock` is 0, allows individual item rows to be selected, and maps them with `make_purchase_receipt` of Purchase Invoice.

**Refused when**

- The import is refused when no supplier is selected; the user is asked to select one.

**Evidence** [purchase_receipt.js L116–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L116-L148) `<module>`

---

<a id="e-stk-rcpt-dlv-389"></a>

### E-STK-RCPT-DLV-389 · Purchase Receipt · actions on a submitted open receipt

`automation` · trigger `client` · applies to Purchase Receipt · confidence high

A submitted receipt that is not a return and not Closed offers Purchase Return, Make Stock Entry (mapped with `make_stock_entry`), and Sample Retention Stock Entry. It also offers Purchase Invoice while `per_billed` is below 100, and a Close status button when the user has submit permission. A submitted receipt whose status is Closed offers Reopen to a user with submit permission, whether or not it is a return.

**Conditions**

- `docstatus` is 1.

**Evidence** [purchase_receipt.js L249–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L249-L291) `<module>`; [purchase_receipt.js L459–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L459-L464) `<module>`

---

<a id="e-stk-rcpt-dlv-390"></a>

### E-STK-RCPT-DLV-390 · Purchase Receipt · return from the rejected warehouse or ordinary return

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When Purchase Return is chosen and any item row has `rejected_qty` above 0, the form asks whether to return the quantity from the rejected warehouse, with the box ticked by default. If it stays ticked, the server method `make_purchase_return_against_rejected_warehouse` builds the return, and the form loads and opens it. If it is unticked, or no row has rejected quantity, the ordinary return is mapped with `make_purchase_return`.

**Evidence** [purchase_receipt.js L293–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L293-L337) `<module>`; [purchase_receipt.js L452–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L452-L457) `<module>`

---

<a id="e-stk-rcpt-dlv-391"></a>

### E-STK-RCPT-DLV-391 · Purchase Receipt · defaults for a new item row

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

A newly added item row copies `expense_account` and `cost_center` from the first row. If the receipt header has a `project`, the new row takes that project. Otherwise `project` is also copied from the first row.

**Evidence** [purchase_receipt.js L371–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L371-L380) `<module>`

---

<a id="e-stk-rcpt-dlv-392"></a>

### E-STK-RCPT-DLV-392 · Purchase Receipt · cap the retained sample quantity

`validation` · trigger `client` · applies to Purchase Receipt, Purchase Receipt Item · confidence high

Selecting an item copies the item's `sample_quantity` into the row and then checks it; changing `qty`, `sample_quantity` or `batch_no` checks it again. The check runs only when both `sample_quantity` and `qty` are non-zero, and the server result replaces `sample_quantity`. The server compares both as whole numbers and refuses a sample above the received quantity. It reads the quantity of the batch already held in the company's sample retention warehouse (0 without a batch) and subtracts it from the item's maximum sample quantity. When that maximum is already reached it warns and uses 0; then, if the sample exceeds the remaining difference, it warns and uses the difference, which is negative when more than the maximum is already held.

**Settings**

- Company `sample_retention_warehouse`: where retained samples are counted.

**Refused when**

- The check is refused when the received quantity is below the sample quantity.
- The check is refused when the user cannot read the company.
- The check is refused when the company has no sample retention warehouse.

**Evidence** [purchase_receipt.js L433–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L433-L450) `<module>`; [purchase_receipt.js L466–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L466-L484) `<module>`; [stock_entry.py L6847–6880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6847-L6880) `validate_sample_quantity`; [stock_entry.py L6883–6895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6883-L6895) `get_sample_retention_warehouse`

---

<a id="e-stk-rcpt-dlv-393"></a>

### E-STK-RCPT-DLV-393 · Purchase Receipt · list status indicator and bulk invoicing

`state` · trigger `client` · applies to Purchase Receipt · confidence high

The list shows one indicator, taking the first match: a return with status Return is gray; status Closed is green; `per_returned` rounded to 2 places equal to 100 shows Return Issued in grey; a non-zero `grand_total` (or `base_grand_total` when the former is empty or 0) with `per_billed` of 0 shows To Bill in orange; `per_billed` above 0 and below 100 shows Partly Billed in yellow; a zero `grand_total` or `per_billed` of at least 100 shows Completed in green. Billing percentages are rounded to 2 places first. The list also offers bulk creation of purchase invoices from the selected receipts.

**Edge cases**

- A receipt with a non-zero total and a negative billed percentage gets no indicator from this function.

**Evidence** [purchase_receipt_list.js L1–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt_list.js#L1-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-394"></a>

### E-STK-RCPT-DLV-394 · Field decimal places

`calculation` · trigger `called-by:get_field_precision` · applies to all transactions · confidence high

For the charge comparison use the company default currency. A truthy field precision takes precedence and is coerced to an integer. Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency. Use the system format unless `use_number_format_from_currency` is enabled and a cached currency format exists. Other fields take the integer `float_precision` or three if falsy.

**Conditions**

- For the charge comparison use the company default currency.
- Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency.
- Use the system format unless `use_number_format_from_currency` is enabled and a cached currency format exists.
- Other fields take the integer `float_precision` or three if falsy.

**Steps**

1. For the charge comparison use the company default currency.
2. A truthy field precision takes precedence and is coerced to an integer.
3. Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency.
4. Use the system format unless `use_number_format_from_currency` is enabled and a cached currency format exists.
5. Other fields take the integer `float_precision` or three if falsy.

**Settings**

- System Settings `currency_precision` and `use_number_format_from_currency` control monetary decimal places. The `float_precision` default governs other numeric fields. The schema declares no explicit default for `currency_precision`. The schema defaults `use_number_format_from_currency` to disabled. The schema declares no explicit default for `float_precision`.

**Edge cases**

- Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency.

**Evidence** [landed_cost_voucher.py L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L386-L394) `LandedCostVoucher.validate_applicable_charges_for_item`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [system_settings.json L217–223](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L217-L223) `<module>`; [system_settings.json L730–735](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L730-L735) `<module>`; [system_settings.json L211–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L211-L216) `<module>`

---

<a id="e-stk-rcpt-dlv-395"></a>

### E-STK-RCPT-DLV-395 · Numeric coercion and rounding selection

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion. Only round when precision is supplied. Coerce the precision to an integer by truncating directly or via a floating conversion, defaulting to zero on missing or invalid input. Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy). Accept Banker's Rounding and Commercial Rounding too. Failures other than an invalid rounding method give zero.

**Conditions**

- When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion.
- Only round when precision is supplied.
- Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy).

**Steps**

1. When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion.
2. Only round when precision is supplied.
3. Coerce the precision to an integer by truncating directly or via a floating conversion, defaulting to zero on missing or invalid input.
4. Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy).
5. Accept Banker's Rounding and Commercial Rounding too.
6. Failures other than an invalid rounding method give zero.

**Settings**

- System Settings `rounding_method` selects the algorithm when no override is passed. The schema defaults `rounding_method` to Banker's Rounding (legacy).

**Refused when**

- An unknown rounding choice stops conversion and identifies the unsupported method.

**Edge cases**

- When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion.
- Coerce the precision to an integer by truncating directly or via a floating conversion, defaulting to zero on missing or invalid input.
- Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy).
- Failures other than an invalid rounding method give zero.

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`

---

<a id="e-stk-rcpt-dlv-396"></a>

### E-STK-RCPT-DLV-396 · Legacy ties

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

For legacy rounding, scale the signed number by ten raised to the requested precision and round to eight decimal places. At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values. Otherwise round to nearest integer. Undo scaling before returning.

**Conditions**

- For legacy rounding, scale the signed number by ten raised to the requested precision and round to eight decimal places.
- At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values.
- Otherwise round to nearest integer.
- Undo scaling before returning.

**Steps**

1. For legacy rounding, scale the signed number by ten raised to the requested precision and round to eight decimal places.
2. At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values.
3. Otherwise round to nearest integer.
4. Undo scaling before returning.

**Edge cases**

- At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values.
- Otherwise round to nearest integer.

**Formula**

The result is the chosen integer divided by 10 raised to the precision.

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`

---

<a id="e-stk-rcpt-dlv-397"></a>

### E-STK-RCPT-DLV-397 · Even ties

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

For modern banker's rounding, multiply the absolute magnitude by ten raised to the precision and round to twelve places. Return zero for zero input or a zero scaled result. If the tolerance is below half and the distance of the fractional part from half is strictly below that tolerance, choose the even adjacent integer. Otherwise use nearest integer rounding with ties to even. Restore the sign and divide by the scale.

**Conditions**

- For modern banker's rounding, multiply the absolute magnitude by ten raised to the precision and round to twelve places.
- Return zero for zero input or a zero scaled result.
- If the tolerance is below half and the distance of the fractional part from half is strictly below that tolerance, choose the even adjacent integer.
- Otherwise use nearest integer rounding with ties to even.

**Steps**

1. For modern banker's rounding, multiply the absolute magnitude by ten raised to the precision and round to twelve places.
2. Return zero for zero input or a zero scaled result.
3. If the tolerance is below half and the distance of the fractional part from half is strictly below that tolerance, choose the even adjacent integer.
4. Otherwise use nearest integer rounding with ties to even.
5. Restore the sign and divide by the scale.

**Edge cases**

- Return zero for zero input or a zero scaled result.
- Otherwise use nearest integer rounding with ties to even.

**Formula**

Tolerance is 2 raised to (base two logarithm of scaled magnitude minus 52).

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-rcpt-dlv-398"></a>

### E-STK-RCPT-DLV-398 · Commercial ties

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

Commercial rounding preserves zero. For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point. Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Conditions**

- For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point.
- Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Steps**

1. Commercial rounding preserves zero.
2. For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point.
3. Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Edge cases**

- Commercial rounding preserves zero.
- For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point.
- Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Formula**

The step is 10.0 raised to the negative precision.

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

---

<a id="e-stk-rcpt-dlv-399"></a>

### E-STK-RCPT-DLV-399 · Delivery billing reference

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Delivery Note · confidence high

Sum the delivery amounts. For each row divide `returned_qty` by `conversion_factor` or one, round at quantity precision and multiply by the row rate. Only if the sum of these products is strictly below the amount total does the database reference subtract returns per row. This subtraction uses the stored factor directly without the earlier fallback or intermediate rounding. A linked return instead requests its own settlement percentage for `per_billed`.

**Conditions**

- For each row divide `returned_qty` by `conversion_factor` or one, round at quantity precision and multiply by the row rate.
- Only if the sum of these products is strictly below the amount total does the database reference subtract returns per row.

**Formula**

Adjusted reference is amount minus `returned_qty` divided by `conversion_factor` times rate.

**Evidence** [delivery_note.py L678–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L678-L685) `DeliveryNote.update_billing_status`; [stock_controller.py L2030–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2030-L2068) `StockController.update_billing_percentage`

**Tests cited** `TestDeliveryNote.test_return_settled_when_sales_order_is_also_billed_with_update_stock`, `TestDeliveryNote.test_return_settled_again_when_sibling_delivery_is_submitted`

---

<a id="e-stk-rcpt-dlv-400"></a>

### E-STK-RCPT-DLV-400 · Capped parent progress

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Delivery Note · confidence high

If no explicit billing percentage is provided, fetch all child references and billed amounts filtered by parent name and type. Use zero for zero absolute reference total. Otherwise cap each absolute billed amount at its own absolute reference and compute the weighted percentage with native nearest-even rounding to six places. Raise any result at least 99.999999 to 100. Apply values in memory before deriving status and merge the status fields if a status exists. Reuse only the requested fresh target, otherwise fetch lazily. Skip an unchanged write only when `update_modified` is false, otherwise persist with notification and the caller's modification flag.

**Conditions**

- If no explicit billing percentage is provided, fetch all child references and billed amounts filtered by parent name and type.
- Skip an unchanged write only when `update_modified` is false, otherwise persist with notification and the caller's modification flag.

**Formula**

Percentage equals 100 times the sum of capped amounts divided by the sum of absolute references.

**Evidence** [delivery_note.py L678–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L678-L685) `DeliveryNote.update_billing_status`; [stock_controller.py L2056–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2056-L2068) `StockController.update_billing_percentage`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `StatusUpdater._update_percent_field`

**Tests cited** `TestDeliveryNote.test_return_settled_when_sales_order_is_also_billed_with_update_stock`, `TestDeliveryNote.test_return_settled_again_when_sibling_delivery_is_submitted`

---

<a id="e-stk-rcpt-dlv-401"></a>

### E-STK-RCPT-DLV-401 · Expand delivery stock rows

`data-model` · trigger `on_submit` · applies to Delivery Note · confidence high

Cache membership in enabled Product Bundles by `new_item_code` for all uncached lines plus the requested code. Replace each matching parent by packed lines matching both `parent_detail_docname` and `parent_item`. Use component quantity directly, its warehouse or the parent warehouse, component unit, bundle, target and incoming rate, and parent identity, references, project and zero valuation allowance. Ordinary rows use their `stock_qty` and own fields. Only cancellation carries direct serial and batch values.

**Conditions**

- Only cancellation carries direct serial and batch values.

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L525–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L582) `SellingController.get_item_list`; [selling_controller.py L584–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L584-L610) `SellingController.has_product_bundle`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_stock_ledger_preview_uses_serial_nos_of_packed_rows`

---

<a id="e-stk-rcpt-dlv-402"></a>

### E-STK-RCPT-DLV-402 · Delivery movement sequence

`posting` · trigger `on_submit` · applies to Delivery Note · confidence high

Refresh reservations and prepare packed bundles before processing the expanded rows. Skip rows unless the cached stock flag equals one and the numeric stock quantity is nonzero. Replace zero conversion with the item and unit conversion or one. With a source, process it before any target for ordinary submission or return cancellation, and after any target for ordinary cancellation or return submission. Pass the entire batch and the negative stock permission, false by default, to posting.

**Conditions**

- Skip rows unless the cached stock flag equals one and the numeric stock quantity is nonzero.
- With a source, process it before any target for ordinary submission or return cancellation, and after any target for ordinary cancellation or return submission.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target warehouse | Source warehouse | Signed stock quantity | Reverse the warehouse order and movements. |

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L862–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L897) `SellingController.update_stock_ledger`

**Tests cited** `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_internal_transfer_carries_the_batch_into_transit`, `TestDeliveryNote.test_internal_transfer_return_carries_the_batch_back`

---

<a id="e-stk-rcpt-dlv-403"></a>

### E-STK-RCPT-DLV-403 · Delivery source leg

`posting` · trigger `on_submit` · applies to Delivery Note · confidence high

Negate the stock quantity rounded at Stock Ledger Entry `actual_qty` precision except for returns without a tracking bundle, target or Packed Item origin, which use the capped return quantity. Carry `incoming_rate` and request rate recalculation for returns. Set the dependency to this detail for ordinary rows with a target. Use the input bundle except on internal cancellation. For internal movements make an inward source package for a submitted return with a bundle, or look up a missing bundle by ledger detail and source warehouse.

**Conditions**

- For internal movements make an inward source package for a submitted return with a bundle, or look up a missing bundle by ledger detail and source warehouse.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Return source warehouse | Dispatch source warehouse | Negated signed ledger quantity | Use the original source movement for an unbundled simple return. |

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L899–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L899-L945) `SellingController.get_sle_for_source_warehouse`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_to_another_warehouse_put_back_only_its_stock_qty`, `TestDeliveryNote.test_row_of_a_return_whose_stock_qty_rounds_to_nothing_puts_back_nothing`, `TestDeliveryNote.test_internal_transfer_return_carries_the_batch_back`, `TestDeliveryNote.test_cancel_reverses_a_qty_posted_below_ledger_precision`

---

<a id="e-stk-rcpt-dlv-404"></a>

### E-STK-RCPT-DLV-404 · Delivery target leg

`posting` · trigger `on_submit` · applies to Delivery Note · confidence high

For a target warehouse use the signed quantity rounded at ledger `actual_qty` precision. Only on submission, ordinary movements set `incoming_rate` with recalculation and create an inward transfer package if a bundle exists. A submitted return uses that rate as `outgoing_rate` and depends on the detail when a source exists. Cancellation omits these overrides.

**Conditions**

- For a target warehouse use the signed quantity rounded at ledger `actual_qty` precision.
- Only on submission, ordinary movements set `incoming_rate` with recalculation and create an inward transfer package if a bundle exists.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Transit warehouse | Return from transit | Signed ledger quantity | Process target in reverse relative order. |

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L947–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L947-L971) `SellingController.get_sle_for_target_warehouse`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`

**Tests cited** `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_internal_transfer_carries_the_batch_into_transit`, `TestDeliveryNote.test_internal_transfer_return_carries_the_batch_back`

---

<a id="e-stk-rcpt-dlv-405"></a>

### E-STK-RCPT-DLV-405 · Shared accounting gate

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Delivery Note, Purchase Receipt · confidence high

Reverse by voucher type and name for cancelled documents. The cancellation wrapper cancels exchange journals unless invoked from reposting and only invokes accounting when a matching ledger entry exists. Build an inventory account map only with stock or packed rows and perpetual inventory enabled. Only a submitted document with that map requirement, enabled provisional accounting or a fixed asset row posts new entries. Use supplied entries if nonempty, otherwise derive them, passing the landed cost flag specifically for Purchase Receipt. Forward the repost flag to posting.

**Conditions**

- Only a submitted document with that map requirement, enabled provisional accounting or a fixed asset row posts new entries.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` allows accounting even without a stock map. The schema defaults `enable_provisional_accounting_for_non_stock_items` to disabled.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Derived debit accounts | Derived credit accounts | Voucher ledger values | Reverse entries matched by voucher type and name. |

**Evidence** [delivery_note.py L537–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L537-L537) `DeliveryNote.on_submit`; [purchase_receipt.py L417–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L417-L417) `PurchaseReceipt.on_submit`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [company.json L795–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L795-L800) `<module>`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestPurchaseReceipt.test_non_stock_receipt_in_closed_period_can_be_cancelled`

---

<a id="e-stk-rcpt-dlv-406"></a>

### E-STK-RCPT-DLV-406 · Delivery value pair

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Delivery Note · confidence high

For each voucher detail and corresponding stock movement with an inventory account, require an expense account classified as Profit and Loss even if the target warehouse inventory account replaces it as offset. Debit inventory by the signed stock value change rounded to the cached GL Entry `debit_in_account_currency` precision and debit the offset by its negative. Pass inventory account currency for the first entry. Use row cost center, project from movement then row then document, document remarks or a stock accounting description and opening flag from row then header then No. Accumulate the unrounded change and collect unmapped warehouses once. An expense account that is Profit and Loss also requires a cost center on the row.

**Conditions**

- For each voucher detail and corresponding stock movement with an inventory account, require an expense account classified as Profit and Loss even if the target warehouse inventory account replaces it as offset.

**Refused when**

- Stop for a missing expense account and identify the item row.
- Stop for an expense account outside Profit and Loss and identify the invalid account.
- Stop when the expense account is a Profit and Loss account and the item row has no cost center.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for increases | Expense or target inventory for increases | Signed rounded stock value difference in company currency | Reverse the voucher pair. |

**Evidence** [delivery_note.py L537–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L537-L537) `DeliveryNote.on_submit`; [stock_controller.py L1011–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1083) `StockController.get_gl_entries`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L1324–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1324-L1354) `StockController.check_expense_account`; [stock_controller.py L1355–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1355-L1360) `StockController.check_expense_account`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestDeliveryNote.test_delivery_note_with_cost_center`, `TestDeliveryNote.test_delivery_note_cost_center_with_balance_sheet_account`

---

<a id="e-stk-rcpt-dlv-407"></a>

### E-STK-RCPT-DLV-407 · Internal delivery difference

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Delivery Note · confidence high

Only for internal movements whose absolute per-detail sum of accounted stock value changes exceeds one unit at the accounting precision, debit the company default expense and credit inventory by the signed sum. Use target inventory for an internal customer or row inventory for an internal supplier, row cost center and row project falling back to the header. After all rows reject unmapped warehouses that have a company. Append additional stock expense entries only when `book_expenses_added_to_stock` is enabled and process the map with its precision and repost context.

**Conditions**

- Only for internal movements whose absolute per-detail sum of accounted stock value changes exceeds one unit at the accounting precision, debit the company default expense and credit inventory by the signed sum.
- After all rows reject unmapped warehouses that have a company.

**Settings**

- Company `default_expense_account` absorbs internal transfer rounding differences. The schema declares no explicit default for `default_expense_account`.

**Refused when**

- If the transfer needs a difference entry and the company lacks its default expense, require configuration of the cost of goods sold account.
- For an unmapped company warehouse require an inventory account on the warehouse or company.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Company expense | Transfer inventory | Signed sum in company currency when absolute value exceeds ten to the negative precision | Reverse with voucher. |

**Evidence** [delivery_note.py L537–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L537-L537) `DeliveryNote.on_submit`; [stock_controller.py L1030–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1030-L1033) `StockController.get_gl_entries`; [stock_controller.py L1085–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1085-L1151) `StockController.get_gl_entries`; [company.json L428–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L428-L436) `<module>`

**Tests cited** `TestDeliveryNote.test_internal_transfer_precision_gle`

---

<a id="e-stk-rcpt-dlv-408"></a>

### E-STK-RCPT-DLV-408 · Repost selection

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost. Else proceed only if forced, a locking future movement check succeeds or the queue requires reposting. Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting. When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead. A forced submitted voucher yielding no item requests creates an accounting request.

**Conditions**

- For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost.
- Else proceed only if forced, a locking future movement check succeeds or the queue requires reposting.
- Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting.
- When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead.

**Steps**

1. For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost.
2. Else proceed only if forced, a locking future movement check succeeds or the queue requires reposting.
3. Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting.
4. When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead.
5. A forced submitted voucher yielding no item requests creates an accounting request.

**Settings**

- Stock Reposting Settings `item_based_reposting` switches from voucher to item scheduling. The schema defaults `item_based_reposting` to enabled.

**Edge cases**

- For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost.
- Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting.
- When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead.
- A forced submitted voucher yielding no item requests creates an accounting request.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [delivery_note.py L538–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L538-L538) `DeliveryNote.on_submit`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`; [stock_reposting_settings.json L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L63-L68) `<module>`

**Tests cited** `TestPurchaseReceipt.test_non_stock_receipt_in_closed_period_can_be_cancelled`, `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-409"></a>

### E-STK-RCPT-DLV-409 · Delivery project set

`automation` · trigger `on_submit` · applies to Delivery Note · confidence high

The consumption refresh receives the distinct union of header and row projects after excluding null and empty strings. A project appearing on several rows enters only once.

**Evidence** [delivery_note.py L539–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L539-L539) `DeliveryNote.on_submit`; [stock_controller.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2471) `StockController.update_project_consumed_material_cost`

---

<a id="e-stk-rcpt-dlv-410"></a>

### E-STK-RCPT-DLV-410 · Accepted stock and return reversal

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Delivery Note, Purchase Receipt · confidence high

Ordinary receipts and receipts with an accepted bundle use converted accepted quantity rounded to `stock_qty` precision. Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion. On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery. Multiply it by one for a receipt or negative one for a delivery. A missing movement gives zero.

**Conditions**

- Ordinary receipts and receipts with an accepted bundle use converted accepted quantity rounded to `stock_qty` precision.
- Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion.
- On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery.
- Multiply it by one for a receipt or negative one for a delivery.

**Steps**

1. Ordinary receipts and receipts with an accepted bundle use converted accepted quantity rounded to `stock_qty` precision.
2. Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion.
3. On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery.
4. Multiply it by one for a receipt or negative one for a delivery.
5. A missing movement gives zero.

**Edge cases**

- Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion.
- On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery.
- Multiply it by one for a receipt or negative one for a delivery.
- A missing movement gives zero.

**Formula**

Converted quantity equals qty times `conversion_factor` rounded at `stock_qty` precision.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L932-L945) `SellingController.get_source_warehouse_ledger_qty`; [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [stock_controller.py L1544–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1544-L1565) `StockController.get_posted_return_qty`

**Tests cited** `TestDeliveryNote.test_cancel_reverses_a_qty_posted_below_ledger_precision`, `TestPurchaseReceipt.test_last_return_of_parts_of_a_receipt_takes_back_what_is_left`, `TestPurchaseReceipt.test_rows_of_one_return_of_parts_of_a_receipt_take_back_only_its_stock_qty`

---

<a id="e-stk-rcpt-dlv-411"></a>

### E-STK-RCPT-DLV-411 · Remaining stock for partial returns

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Delivery Note, Purchase Receipt · confidence high

For a linked original row, fetch the submitted original and submitted children referring to it outside this parent. Include the parent stock switch where supported. For receipts consider only this warehouse, for sales all warehouses on these rows and earlier same-reference rows of this return. Group active ledger quantities by detail across those warehouses. Absent original reference or original movement disables the cap. Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero. Separately sum unrounded converted signed accepted and rejected quantities where their respective warehouses qualify, skipping parents that do not move stock.

**Conditions**

- For a linked original row, fetch the submitted original and submitted children referring to it outside this parent.
- Include the parent stock switch where supported.
- For receipts consider only this warehouse, for sales all warehouses on these rows and earlier same-reference rows of this return.
- Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero.
- Separately sum unrounded converted signed accepted and rejected quantities where their respective warehouses qualify, skipping parents that do not move stock.

**Steps**

1. For a linked original row, fetch the submitted original and submitted children referring to it outside this parent.
2. Include the parent stock switch where supported.
3. For receipts consider only this warehouse, for sales all warehouses on these rows and earlier same-reference rows of this return.
4. Group active ledger quantities by detail across those warehouses.
5. Absent original reference or original movement disables the cap.
6. Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero.
7. Separately sum unrounded converted signed accepted and rejected quantities where their respective warehouses qualify, skipping parents that do not move stock.

**Edge cases**

- Absent original reference or original movement disables the cap.
- Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero.

**Formula**

Unrounded balance sums applicable signed quantities times each row's `conversion_factor`.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [stock_controller.py L1479–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1479-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1559–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1559-L1565) `StockController.posts_stock_ledger_entry`; [buying_controller.py L2262–2273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2262-L2273) `get_posted_stock_qty_by_row`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_to_another_warehouse_put_back_only_its_stock_qty`, `TestPurchaseReceipt.test_last_return_of_parts_of_a_receipt_takes_back_what_is_left`, `TestPurchaseReceipt.test_return_takes_back_nothing_once_returns_took_all_its_receipt_row_put_in`

---

<a id="e-stk-rcpt-dlv-412"></a>

### E-STK-RCPT-DLV-412 · Consume the last stock fraction

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Delivery Note, Purchase Receipt · confidence high

Replay earlier rows with smaller index against the same original and an included warehouse before the current row. Earlier nonposting rows only add signed converted demand to the unrounded balance. For each posting row add its signed unrounded conversion, then test that balance at `stock_qty` precision. If nonpositive take the negative of the entire remaining posted balance. Otherwise take the larger of the signed rounded conversion and the negative posted balance. Add that result to the posted balance and round it at the row precision before the next row.

**Conditions**

- Replay earlier rows with smaller index against the same original and an included warehouse before the current row.
- Earlier nonposting rows only add signed converted demand to the unrounded balance.
- For each posting row add its signed unrounded conversion, then test that balance at `stock_qty` precision.
- If nonpositive take the negative of the entire remaining posted balance.
- Otherwise take the larger of the signed rounded conversion and the negative posted balance.
- Add that result to the posted balance and round it at the row precision before the next row.

**Steps**

1. Replay earlier rows with smaller index against the same original and an included warehouse before the current row.
2. Earlier nonposting rows only add signed converted demand to the unrounded balance.
3. For each posting row add its signed unrounded conversion, then test that balance at `stock_qty` precision.
4. If nonpositive take the negative of the entire remaining posted balance.
5. Otherwise take the larger of the signed rounded conversion and the negative posted balance.
6. Add that result to the posted balance and round it at the row precision before the next row.

**Edge cases**

- If nonpositive take the negative of the entire remaining posted balance.
- Otherwise take the larger of the signed rounded conversion and the negative posted balance.

**Formula**

Taken quantity is negative remaining stock at exhaustion, otherwise the maximum of rounded demand and negative remaining stock.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [stock_controller.py L1464–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1464-L1477) `StockController.take_from_row_left_to_return`; [stock_controller.py L1511–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1511-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1559–1561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1559-L1561) `StockController.posts_stock_ledger_entry`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestDeliveryNote.test_row_of_a_return_whose_stock_qty_rounds_to_nothing_puts_back_nothing`, `TestPurchaseReceipt.test_rows_of_one_return_of_parts_of_a_receipt_take_back_only_its_stock_qty`, `TestPurchaseReceipt.test_rows_of_one_return_of_parts_of_a_receipt_take_what_is_left_in_turn`, `TestPurchaseReceipt.test_return_takes_back_nothing_once_returns_took_all_its_receipt_row_put_in`

---

<a id="e-stk-rcpt-dlv-413"></a>

### E-STK-RCPT-DLV-413 · Source warehouse quantity

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

The stock quantity leaving the source warehouse starts from the accepted stock quantity, or from accepted plus rejected for an internal receipt with non-zero rejected stock unless the row has an accepted bundle and no rejected bundle. Only internal receipts whose row has neither bundle and links a delivery row (`delivery_note_item`, or `purchase_receipt_item` for a return) are capped. On cancellation (`docstatus` 2) the negated quantity of the earliest active entry for the row in `from_warehouse` is used, falling back to the starting quantity. Otherwise, if any cancelled entry of the row exists there (as after a repost or landed cost voucher), the negated quantity of the earliest one is kept. Failing both, the in-transit ceilings of [E-STK-RCPT-DLV-414](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-414) and [E-STK-RCPT-DLV-415](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-415) apply only when positive.

**Conditions**

- The entries looked at are outward ones for a normal receipt and inward ones for a return.

**Formula**

For positive capacity take the smaller of demand and capacity for receipts and the larger of signed demand and negative capacity for returns.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1414–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1423) `BuyingController.is_internal_receipt`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L1434–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1434-L1467) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L1458–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1458-L1467) `BuyingController.is_capped_in_transit`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_landed_cost_keeps_what_internal_pr_took_out_of_transit`

---

<a id="e-stk-rcpt-dlv-414"></a>

### E-STK-RCPT-DLV-414 · Transit return ceiling

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For a capped internal receipt return, select other rows referring to its original receipt item outside the current parent. In the source warehouse sum active negative movements of the original and active positive movements for those other rows. Negate the sum rounded to `stock_qty` precision. A nonpositive result leaves the requested quantity unchanged.

**Conditions**

- For a capped internal receipt return, select other rows referring to its original receipt item outside the current parent.
- In the source warehouse sum active negative movements of the original and active positive movements for those other rows.

**Steps**

1. For a capped internal receipt return, select other rows referring to its original receipt item outside the current parent.
2. In the source warehouse sum active negative movements of the original and active positive movements for those other rows.
3. Negate the sum rounded to `stock_qty` precision.
4. A nonpositive result leaves the requested quantity unchanged.

**Edge cases**

- In the source warehouse sum active negative movements of the original and active positive movements for those other rows.
- A nonpositive result leaves the requested quantity unchanged.

**Formula**

Return quantity is at least the negative of the positive ceiling.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1451–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1451-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1469–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1469-L1496) `BuyingController.get_qty_left_to_return`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_returns_put_back_only_what_the_receipts_took`

---

<a id="e-stk-rcpt-dlv-415"></a>

### E-STK-RCPT-DLV-415 · Transit receipt ceiling

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

Use the earliest positive active ledger quantity by creation for the delivery detail at the source. Without it leave demand unchanged. Select other receipt rows by delivery detail outside this parent and take submitted rows among them and their submitted returns. Add their unrounded combined accepted and rejected conversions to this row's corresponding conversion. If that sum rounded to `stock_qty` precision exceeds the delivery, allow the full demand. Otherwise add the other rows' active signed source movements to the delivery and round at that precision. Only a positive result caps demand.

**Conditions**

- Use the earliest positive active ledger quantity by creation for the delivery detail at the source.
- Without it leave demand unchanged.
- If that sum rounded to `stock_qty` precision exceeds the delivery, allow the full demand.
- Otherwise add the other rows' active signed source movements to the delivery and round at that precision.
- Only a positive result caps demand.

**Steps**

1. Use the earliest positive active ledger quantity by creation for the delivery detail at the source.
2. Without it leave demand unchanged.
3. Select other receipt rows by delivery detail outside this parent and take submitted rows among them and their submitted returns.
4. Add their unrounded combined accepted and rejected conversions to this row's corresponding conversion.
5. If that sum rounded to `stock_qty` precision exceeds the delivery, allow the full demand.
6. Otherwise add the other rows' active signed source movements to the delivery and round at that precision.
7. Only a positive result caps demand.

**Edge cases**

- Without it leave demand unchanged.
- Otherwise add the other rows' active signed source movements to the delivery and round at that precision.

**Formula**

Capacity equals `delivered_qty` plus `taken_qty` rounded at stock precision.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1455–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1455-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1498–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1498-L1554) `BuyingController.get_qty_left_in_transit`; [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_partial_receipts_take_only_the_delivered_stock_qty_out_of_transit`, `TestPurchaseReceipt.test_internal_transfer_receipt_after_a_return_takes_what_the_return_put_back`, `TestPurchaseReceipt.test_internal_transfer_over_receipt_takes_its_own_stock_qty_out_of_transit`

---

<a id="e-stk-rcpt-dlv-416"></a>

### E-STK-RCPT-DLV-416 · Transit stock sequence

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

Update ordered and reserved quantities first and process only stock items. Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements. With `from_warehouse`, post its negated source quantity first on ordinary submission or return cancellation, using row rate as outgoing rate, recalculation and a dependency on this detail. Internal return cancellation looks up the source bundle by detail and warehouse. For ordinary cancellation or return submission defer the source leg until after rejections, request recalculation and use the return rate as incoming rate for internal returns. For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Conditions**

- Update ordered and reserved quantities first and process only stock items.
- Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements.
- With `from_warehouse`, post its negated source quantity first on ordinary submission or return cancellation, using row rate as outgoing rate, recalculation and a dependency on this detail.
- For ordinary cancellation or return submission defer the source leg until after rejections, request recalculation and use the return rate as incoming rate for internal returns.
- For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Steps**

1. Update ordered and reserved quantities first and process only stock items.
2. Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements.
3. With `from_warehouse`, post its negated source quantity first on ordinary submission or return cancellation, using row rate as outgoing rate, recalculation and a dependency on this detail.
4. Internal return cancellation looks up the source bundle by detail and warehouse.
5. For ordinary cancellation or return submission defer the source leg until after rejections, request recalculation and use the return rate as incoming rate for internal returns.
6. For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Edge cases**

- Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements.
- For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receiving warehouse | Transit warehouse | Signed source quantity, with rate recalculation | Reverse order and retrieve submitted tracking data. |

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1679–1736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1679-L1736) `BuyingController.update_stock_ledger`; [buying_controller.py L1764–1792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1764-L1792) `BuyingController.update_stock_ledger`; [buying_controller.py L1810–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1820) `BuyingController.update_stock_ledger`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_internal_transfer_returns_put_back_only_what_the_receipts_took`

---

<a id="e-stk-rcpt-dlv-417"></a>

### E-STK-RCPT-DLV-417 · Accepted movement rate

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement. Request an inward package except on cancellation, which requests outward. Ordinary receipts use `valuation_rate` as incoming rate and recalculate for a source warehouse or subcontracting with a bill of materials or `fg_item`. Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original. Set the return dependency when there is a source warehouse.

**Conditions**

- For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement.
- Request an inward package except on cancellation, which requests outward.
- Ordinary receipts use `valuation_rate` as incoming rate and recalculate for a source warehouse or subcontracting with a bill of materials or `fg_item`.
- Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original.
- Set the return dependency when there is a source warehouse.

**Steps**

1. For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement.
2. Request an inward package except on cancellation, which requests outward.
3. Ordinary receipts use `valuation_rate` as incoming rate and recalculate for a source warehouse or subcontracting with a bill of materials or `fg_item`.
4. Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original.
5. Set the return dependency when there is a source warehouse.

**Edge cases**

- For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement.
- Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Accepted stock | Accepted returns | Accepted stock units at the applicable rate | Use outward package context on cancellation. |

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1683–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1694) `BuyingController.update_stock_ledger`; [buying_controller.py L1723–1762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1723-L1762) `BuyingController.update_stock_ledger`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_last_return_of_parts_of_a_receipt_takes_back_what_is_left`

---

<a id="e-stk-rcpt-dlv-418"></a>

### E-STK-RCPT-DLV-418 · Rejected stock price

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For Purchase Receipt value rejected material when the cached detail has a source warehouse or `set_valuation_rate_for_rejected_materials` is enabled. Otherwise use zero. If valued, use `valuation_rate` for internal transfers or zero accepted quantity. Use the base net rate per stock unit for other valued rejections. The additional rejected billing switch applies only to Purchase Invoice outside the transit exception.

**Conditions**

- For Purchase Receipt value rejected material when the cached detail has a source warehouse or `set_valuation_rate_for_rejected_materials` is enabled.
- Otherwise use zero.
- If valued, use `valuation_rate` for internal transfers or zero accepted quantity.
- Use the base net rate per stock unit for other valued rejections.
- The additional rejected billing switch applies only to Purchase Invoice outside the transit exception.

**Steps**

1. For Purchase Receipt value rejected material when the cached detail has a source warehouse or `set_valuation_rate_for_rejected_materials` is enabled.
2. Otherwise use zero.
3. If valued, use `valuation_rate` for internal transfers or zero accepted quantity.
4. Use the base net rate per stock unit for other valued rejections.
5. The additional rejected billing switch applies only to Purchase Invoice outside the transit exception.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables value outside transit. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Otherwise use zero.
- If valued, use `valuation_rate` for internal transfers or zero accepted quantity.

**Formula**

Ordinary mixed receipt rate equals `base_net_rate` divided by `conversion_factor` or by one when the factor is zero.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1017–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1017-L1024) `BuyingController.get_rejected_valuation_rate`; [buying_settings.py L77–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L100) `is_rejected_material_valued`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`

---

<a id="e-stk-rcpt-dlv-419"></a>

### E-STK-RCPT-DLV-419 · Separate rejection movement

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For every stock row with nonzero numeric `rejected_qty` append a movement against `rejected_warehouse` with its rejected bundle even when accepted posting was skipped. Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero. Append any deferred source movement next. After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Conditions**

- For every stock row with nonzero numeric `rejected_qty` append a movement against `rejected_warehouse` with its rejected bundle even when accepted posting was skipped.
- Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero.
- After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Steps**

1. For every stock row with nonzero numeric `rejected_qty` append a movement against `rejected_warehouse` with its rejected bundle even when accepted posting was skipped.
2. Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero.
3. Append any deferred source movement next.
4. After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Edge cases**

- Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero.
- After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Formula**

Rejected movement equals `rejected_qty` times `conversion_factor` rounded at `stock_qty` precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Rejected warehouse | Return from rejected warehouse | Converted rejected quantity at rejected price | Reverse along with the receipt. |

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1683–1688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1688) `BuyingController.update_stock_ledger`; [buying_controller.py L1794–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1794-L1820) `BuyingController.update_stock_ledger`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`

---

<a id="e-stk-rcpt-dlv-420"></a>

### E-STK-RCPT-DLV-420 · Aggregate landed costs by detail

`calculation` · trigger `called-by:LandedCostVoucher.update_landed_cost` · applies to Landed Cost Voucher · confidence high

Sum `applicable_charges` and take the maximum cost center for submitted Landed Cost Item rows matching the receipt name. Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise. Assign each receipt line its group sum or zero. Only when its cost center is empty and the aggregate supplies one, write that center directly. The query does not separately restrict receipt type.

**Conditions**

- Sum `applicable_charges` and take the maximum cost center for submitted Landed Cost Item rows matching the receipt name.
- Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.
- Only when its cost center is empty and the aggregate supplies one, write that center directly.

**Steps**

1. Sum `applicable_charges` and take the maximum cost center for submitted Landed Cost Item rows matching the receipt name.
2. Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.
3. Assign each receipt line its group sum or zero.
4. Only when its cost center is empty and the aggregate supplies one, write that center directly.
5. The query does not separately restrict receipt type.

**Edge cases**

- Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.
- Assign each receipt line its group sum or zero.
- Only when its cost center is empty and the aggregate supplies one, write that center directly.

**Formula**

Each `landed_cost_voucher_amount` is the sum for that detail across submitted cost rows.

**Evidence** [landed_cost_voucher.py L515–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L515-L525) `LandedCostVoucher.update_landed_cost`; [stock_controller.py L1604–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1604-L1625) `StockController.set_landed_cost_voucher_amount`

**Tests cited** `TestPurchaseReceipt.test_landed_cost_keeps_what_internal_pr_took_out_of_transit`

---

<a id="e-stk-rcpt-dlv-421"></a>

### E-STK-RCPT-DLV-421 · Net valuation taxes

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Only Valuation and Valuation and Total taxes participate. Deduct reverses the sign of the discounted base charge. Pool On Net Total charges and retain each account and sign. For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`. Subtract the row result from the pool even for services. At the last position take the remainder instead.

**Conditions**

- Only Valuation and Valuation and Total taxes participate.
- For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`.
- Subtract the row result from the pool even for services.

**Steps**

1. Only Valuation and Valuation and Total taxes participate.
2. Deduct reverses the sign of the discounted base charge.
3. Pool On Net Total charges and retain each account and sign.
4. For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`.
5. Subtract the row result from the pool even for services.
6. At the last position take the remainder instead.

**Edge cases**

- For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`.
- At the last position take the remainder instead.
- The last table position takes whatever is left of the pool even where its own tax template gives another rate or marks the tax not applicable; if that row is a service or is skipped, the remainder is not added to any valuation.

**Formula**

Sum each signed rate times `base_net_amount` divided by 100, substituting qty times `sales_incoming_rate` for the base amount when that rate is present.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [buying_controller.py L1043–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1043-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [buying_controller.py L924–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L924-L938) `BuyingController.update_valuation_rate`

**Tests cited** `TestPurchaseReceipt.test_deduct_valuation_tax_on_net_total_for_multiple_items`

---

<a id="e-stk-rcpt-dlv-422"></a>

### E-STK-RCPT-DLV-422 · Tax allocation populations

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Among valuation charges outside the net pool, spread each Actual charge marked `allocate_full_amount_to_stock_items` only over coded stock and asset rows. On Item Quantity uses the signed row tax amounts, as do previous-row charges with `allocate_by_item_wise_tax` enabled and nonzero discounted base tax. Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices. Add these amounts by index to the spreads. Spread remaining charges individually across all coded items.

**Conditions**

- Among valuation charges outside the net pool, spread each Actual charge marked `allocate_full_amount_to_stock_items` only over coded stock and asset rows.
- On Item Quantity uses the signed row tax amounts, as do previous-row charges with `allocate_by_item_wise_tax` enabled and nonzero discounted base tax.
- Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices.

**Steps**

1. Among valuation charges outside the net pool, spread each Actual charge marked `allocate_full_amount_to_stock_items` only over coded stock and asset rows.
2. On Item Quantity uses the signed row tax amounts, as do previous-row charges with `allocate_by_item_wise_tax` enabled and nonzero discounted base tax.
3. Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices.
4. Add these amounts by index to the spreads.
5. Spread remaining charges individually across all coded items.

**Edge cases**

- Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices.

**Formula**

The allocated charge for each index is the sum of separate spreads and matching item tax amounts.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [buying_controller.py L1043–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1043-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`

**Tests cited** `TestPurchaseReceipt.test_valuation_tax_distribution_with_non_stock_item`, `TestPurchaseReceipt.test_full_actual_charge_capitalized_on_stock_items_only`, `TestPurchaseReceipt.test_actual_charge_distribution_with_both_allocation_modes`, `TestPurchaseReceipt.test_multiple_actual_charges_per_item_matches_gl_per_account`

---

<a id="e-stk-rcpt-dlv-423"></a>

### E-STK-RCPT-DLV-423 · Valuation charge residual

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Skip empty populations and zero charges. Weight by `base_net_amount` unless its sum is zero, then by quantity. Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax. Resolve those exceptions by original detail name. Skip a zero total basis and ignore zero weights. Round each share at its `item_tax_amount` precision, subtract it from the remainder and give the last weighted row the remainder rounded at its precision.

**Conditions**

- Skip empty populations and zero charges.
- Weight by `base_net_amount` unless its sum is zero, then by quantity.
- Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax.
- Skip a zero total basis and ignore zero weights.

**Steps**

1. Skip empty populations and zero charges.
2. Weight by `base_net_amount` unless its sum is zero, then by quantity.
3. Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax.
4. Resolve those exceptions by original detail name.
5. Skip a zero total basis and ignore zero weights.
6. Round each share at its `item_tax_amount` precision, subtract it from the remainder and give the last weighted row the remainder rounded at its precision.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` can enable rejected quantity as the fallback weight. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Skip empty populations and zero charges.
- Weight by `base_net_amount` unless its sum is zero, then by quantity.
- Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax.
- Skip a zero total basis and ignore zero weights.

**Formula**

Before the last row, share equals row basis divided by total basis times signed charge.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [buying_controller.py L1121–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1147) `BuyingController._spread_charge_over_items`; [buying_controller.py L1149–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1149-L1165) `BuyingController.get_chargeable_qty`; [buying_controller.py L1167–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1167-L1174) `BuyingController.get_uncharged_receipt_rows`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_return_reverses_only_the_actual_valuation_charge_it_carried`, `TestPurchaseReceipt.test_valuation_charge_on_receipt_with_only_rejected_qty`, `TestPurchaseReceipt.test_return_of_rejected_qty_leaves_out_the_accepted_valuation_charge`, `TestPurchaseReceipt.test_return_of_rejected_only_row_leaves_out_the_charge_of_other_rows`, `TestPurchaseReceipt.test_valuation_charge_remainder_skips_rows_without_a_share`

---

<a id="e-stk-rcpt-dlv-424"></a>

### E-STK-RCPT-DLV-424 · Receipt valuation rate

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service. For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one. Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units. If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`. Divide the adjusted value by rounded converted accepted quantity, falling back to rounded converted rejects then unrounded converted accepted quantity. Run the regional adjustment after all rows and persist each item in these repricing paths.

**Conditions**

- Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service.
- For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one.
- Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units.
- If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`.
- Run the regional adjustment after all rows and persist each item in these repricing paths.

**Steps**

1. Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service.
2. For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one.
3. Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units.
4. If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`.
5. Divide the adjusted value by rounded converted accepted quantity, falling back to rounded converted rejects then unrounded converted accepted quantity.
6. Run the regional adjustment after all rows and persist each item in these repricing paths.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` controls the rejected base fallback. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service.
- For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one.
- Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units.
- If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`.

**Porting notes**

- A zero final denominator has no additional protection in this division.

**Formula**

The numerator is the starting value plus `item_tax_amount` plus `landed_cost_voucher_amount` plus `amount_difference_with_purchase_invoice`, replacing the difference with refreshed `rm_supp_cost` under the old subcontracting flow.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [landed_cost_voucher.py L515–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L515-L525) `LandedCostVoucher.update_landed_cost`; [buying_controller.py L902–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L950) `BuyingController.update_valuation_rate`; [buying_controller.py L952–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L952-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1408–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1415) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_landed_cost_keeps_what_internal_pr_took_out_of_transit`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`

---

<a id="e-stk-rcpt-dlv-425"></a>

### E-STK-RCPT-DLV-425 · Inspection timing at stock validation

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

For nonreturns check each inspection reference before considering exemptions. Purchase Receipt, stock-updating Purchase Invoice and Subcontracting Receipt use the item's incoming requirement. Delivery Note and stock-updating Sales Invoice use its delivery requirement. Secondary item markers cannot exempt delivery or purchase receipt rows. When `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled these transactions skip presence and status checks, while the reference check still applies. Otherwise required rows must have an inspection and submission also checks its submission and acceptance. Subcontracting Receipt rows that carry a secondary item type or valuation mode are exempt from the presence and status checks. A Sales Invoice or Purchase Invoice that does not update stock is not checked at all. A Stock Entry, checked by the same routine only when its `inspection_required` flag is set, is not covered by the late-inspection setting.

**Conditions**

- For nonreturns check each inspection reference before considering exemptions.
- When `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled these transactions skip presence and status checks, while the reference check still applies.
- Otherwise required rows must have an inspection and submission also checks its submission and acceptance.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` permits later inspection. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled.

**Edge cases**

- When `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled these transactions skip presence and status checks, while the reference check still applies.
- Otherwise required rows must have an inspection and submission also checks its submission and acceptance.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L150) `StockController.validate`; [stock_controller.py L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L91-L99) `is_inspection_exempt_secondary_row`; [stock_controller.py L2070–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2070-L2119) `StockController.validate_inspection`; [stock_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L490) `<module>`; [stock_controller.py L2070–2087](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2070-L2087) `StockController.validate_inspection`

**Tests cited** `TestQualityInspection.test_qa_for_delivery`, `TestQualityInspection.test_secondary_keys_do_not_skip_purchase_receipt_qi`, `TestQualityInspection.test_qi_link_of_every_row_is_checked_when_qi_after_delivery_is_allowed`

---

<a id="e-stk-rcpt-dlv-426"></a>

### E-STK-RCPT-DLV-426 · Missing inspection

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

For an inspection-required row without a timing exemption, a missing inspection produces a blue warning naming the item and row before submission. At submission it blocks the transaction. A linked inspection passes this presence check.

**Conditions**

- For an inspection-required row without a timing exemption, a missing inspection produces a blue warning naming the item and row before submission.

**Refused when**

- Submission stops when the required inspection is missing and identifies the affected row and item.

**Edge cases**

- For an inspection-required row without a timing exemption, a missing inspection produces a blue warning naming the item and row before submission.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2104-L2119) `StockController.validate_inspection`; [stock_controller.py L2121–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2121-L2130) `StockController.validate_qi_presence`

**Tests cited** `TestQualityInspection.test_qa_for_delivery`, `TestQualityInspection.test_secondary_keys_do_not_skip_purchase_receipt_qi`

---
