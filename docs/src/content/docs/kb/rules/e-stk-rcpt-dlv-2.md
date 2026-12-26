---
title: "E-STK-RCPT-DLV: rules 113 to 232"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 2 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-113"></a>

### E-STK-RCPT-DLV-113 · Charge account type

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Skip empty accounts. Reject group accounts and Stock, Receivable or Payable account types regardless of inventory mode.

**Conditions**

- Skip empty accounts.

**Refused when**

- A disallowed account is identified with its row.

**Edge cases**

- Skip empty accounts.

**Evidence** [landed_cost_voucher.py L232–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L232-L246) `LandedCostVoucher.validate_charge_account_types`

**Tests cited** `TestLandedCostVoucher.test_stock_account_cannot_be_charge_account`, `TestLandedCostVoucher.test_party_account_cannot_be_charge_account`

---

<a id="e-stk-rcpt-dlv-114"></a>

### E-STK-RCPT-DLV-114 · Convert charges

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence medium

Fill absent account currency from account then company. Force company currency rate to one, otherwise retain a supplied rate or request a posting-date exchange rate for account, currency and company. Round each amount to its precision first, multiply by numeric exchange rate and round at base amount precision. Sum base amounts without another rounding.

**Conditions**

- Force company currency rate to one, otherwise retain a supplied rate or request a posting-date exchange rate for account, currency and company.
- Sum base amounts without another rounding.

**Steps**

1. Fill absent account currency from account then company.
2. Force company currency rate to one, otherwise retain a supplied rate or request a posting-date exchange rate for account, currency and company.
3. Round each amount to its precision first, multiply by numeric exchange rate and round at base amount precision.
4. Sum base amounts without another rounding.

**Refused when**

- A missing exchange rate after lookup is required for that row.

**Edge cases**

- Fill absent account currency from account then company.
- Force company currency rate to one, otherwise retain a supplied rate or request a posting-date exchange rate for account, currency and company.

**Open questions**

- Which exchange source wins when the posting date lacks an exact rate?

**Formula**

`total_taxes_and_charges` = sum of rounded `base_amount`

**Evidence** [landed_cost_voucher.py L90–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L90-L91) `LandedCostVoucher.validate`; [landed_cost_voucher.py L334–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L334-L335) `LandedCostVoucher.set_total_taxes_and_charges`; [taxes_and_totals.py L1608–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1608-L1614) `<module>`; [taxes_and_totals.py L1616–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1616-L1621) `init_landed_taxes_and_totals.set_account_currency`; [taxes_and_totals.py L1623–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1623-L1637) `init_landed_taxes_and_totals.set_exchange_rate`; [taxes_and_totals.py L1639–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1639-L1642) `init_landed_taxes_and_totals.set_amounts_in_company_currency`

**Tests cited** `TestLandedCostVoucher.test_multi_currency_lcv`

---

<a id="e-stk-rcpt-dlv-115"></a>

### E-STK-RCPT-DLV-115 · Dimension requirements

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Only for perpetual inventory, collect voucher-company mandatory dimensions and account filter rules. Skip if both sets are empty. For each populated charge account use profit and loss requirements for that report type and balance sheet requirements otherwise. Add mandatory filter dimensions for that account, retaining company labels or falling back to dimension label then readable field name.

**Conditions**

- Only for perpetual inventory, collect voucher-company mandatory dimensions and account filter rules.
- Skip if both sets are empty.
- For each populated charge account use profit and loss requirements for that report type and balance sheet requirements otherwise.
- Add mandatory filter dimensions for that account, retaining company labels or falling back to dimension label then readable field name.

**Edge cases**

- Skip if both sets are empty.
- For each populated charge account use profit and loss requirements for that report type and balance sheet requirements otherwise.

**Evidence** [landed_cost_voucher.py L248–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L248-L289) `LandedCostVoucher.validate_mandatory_dimensions`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_mandatory_pl_dimension_is_satisfied_by_charge_row`

---

<a id="e-stk-rcpt-dlv-116"></a>

### E-STK-RCPT-DLV-116 · Dimension inheritance

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

A populated charge dimension satisfies all items. Otherwise require it separately on each voucher item, matching source row or source header in that priority. Cache sources by type and name, using `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.

**Conditions**

- Otherwise require it separately on each voucher item, matching source row or source header in that priority.
- Cache sources by type and name, using `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.

**Refused when**

- A gap identifies charge row, dimension, account and deficient item row.

**Edge cases**

- Otherwise require it separately on each voucher item, matching source row or source header in that priority.
- Cache sources by type and name, using `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.

**Evidence** [landed_cost_voucher.py L291–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L291-L311) `LandedCostVoucher.validate_mandatory_dimensions`; [landed_cost_voucher.py L313–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L313-L332) `LandedCostVoucher.get_receipt_dimension`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_mandatory_pl_dimension_is_satisfied_by_charge_row`, `TestLandedCostVoucherAccountingDimensions.test_missing_mandatory_dimension_is_reported_on_the_voucher`

---

<a id="e-stk-rcpt-dlv-117"></a>

### E-STK-RCPT-DLV-117 · Allocation denominator

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Only with taxes and outside manual mode sum numeric values from the normalized basis field. Round at the first item’s basis precision if present. A zero result including cancellation residue or empty items prevents allocation.

**Conditions**

- Only with taxes and outside manual mode sum numeric values from the normalized basis field.
- Round at the first item’s basis precision if present.

**Steps**

1. Only with taxes and outside manual mode sum numeric values from the normalized basis field.
2. Round at the first item’s basis precision if present.
3. A zero result including cancellation residue or empty items prevents allocation.

**Refused when**

- Zero basis suggests quantity for amount mode or amount otherwise.

**Edge cases**

- A zero result including cancellation residue or empty items prevents allocation.

**Formula**

denominator = rounded sum of signed basis values

**Evidence** [landed_cost_voucher.py L334–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L334-L335) `LandedCostVoucher.set_total_taxes_and_charges`; [landed_cost_voucher.py L337–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L354) `LandedCostVoucher.set_applicable_charges_on_item`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_uses_discounted_purchase_values`, `TestLandedCostVoucher.test_landed_cost_rejects_offsetting_purchase_and_return_amounts`, `TestLandedCostVoucher.test_landed_cost_rejects_fully_discounted_purchase`, `TestLandedCostVoucher.test_landed_cost_rejects_amounts_that_cancel_to_float_residue`

---

<a id="e-stk-rcpt-dlv-118"></a>

### E-STK-RCPT-DLV-118 · Automatic shares

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Divide total base charges by rounded basis sum before multiplying each signed row basis. Round each share at first item charge precision. Round total minus summed shares to that precision and distribute the residual among rows following the basis total.

**Conditions**

- Divide total base charges by rounded basis sum before multiplying each signed row basis.

**Steps**

1. Divide total base charges by rounded basis sum before multiplying each signed row basis.
2. Round each share at first item charge precision.
3. Round total minus summed shares to that precision and distribute the residual among rows following the basis total.

**Formula**

`applicable_charges` = rounded product of row basis and `charges_per_unit`

**Evidence** [landed_cost_voucher.py L356–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L356-L368) `LandedCostVoucher.distribute_charges`

**Tests cited** `TestLandedCostVoucher.test_purchase_and_return_with_qty_based_charges_can_be_submitted`, `TestLandedCostVoucher.test_return_only_voucher_with_qty_based_charges_can_be_submitted`, `TestLandedCostVoucher.test_rounding_difference_stays_off_return_rows`, `TestLandedCostVoucher.test_landed_cost_voucher_for_odd_numbers`

---

<a id="e-stk-rcpt-dlv-119"></a>

### E-STK-RCPT-DLV-119 · Submission basis

`validation` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

At submission sum numeric values under lowercased basis, using `applicable_charges` in manual mode. This test does not round the aggregate.

**Refused when**

- A zero sum requests another basis.

**Evidence** [landed_cost_voucher.py L370–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L370-L384) `LandedCostVoucher.validate_applicable_charges_for_item`

---

<a id="e-stk-rcpt-dlv-120"></a>

### E-STK-RCPT-DLV-120 · Submission reconciliation

`validation` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

At applicable charge field precision for company default currency round total taxes less summed item charges. Absorb smaller discrepancies on basis-compatible rows then validate signs.

**Conditions**

- At applicable charge field precision for company default currency round total taxes less summed item charges.

**Refused when**

- An absolute rounded discrepancy at least two units of the last decimal place requires matching totals.

**Evidence** [landed_cost_voucher.py L386–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L386-L406) `LandedCostVoucher.validate_applicable_charges_for_item`

**Tests cited** `TestLandedCostVoucher.test_manual_rounding_difference_keeps_shares_non_negative`

---

<a id="e-stk-rcpt-dlv-121"></a>

### E-STK-RCPT-DLV-121 · Eligible residual rows

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Normalize the basis field, using amount for manual allocation. Treat a negative sum as negative and all other sums as positive. Include rows with zero basis or the aggregate sign.

**Conditions**

- Normalize the basis field, using amount for manual allocation.
- Include rows with zero basis or the aggregate sign.

**Steps**

1. Normalize the basis field, using amount for manual allocation.
2. Treat a negative sum as negative and all other sums as positive.
3. Include rows with zero basis or the aggregate sign.

**Edge cases**

- Treat a negative sum as negative and all other sums as positive.
- Include rows with zero basis or the aggregate sign.

**Formula**

eligible when row basis × `basis_sign` ≥ 0

**Evidence** [landed_cost_voucher.py L408–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L408-L414) `LandedCostVoucher.get_charge_sign_basis`; [landed_cost_voucher.py L416–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L416-L418) `LandedCostVoucher.get_rows_following_the_basis_total`

**Tests cited** `TestLandedCostVoucher.test_rounding_difference_stays_off_return_rows`

---

<a id="e-stk-rcpt-dlv-122"></a>

### E-STK-RCPT-DLV-122 · Charge direction

`validation` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

Use negative direction only for negative total charges. Reverse it for row bases opposing the aggregate basis sign. Accept zero shares in either direction.

**Conditions**

- Use negative direction only for negative total charges.
- Reverse it for row bases opposing the aggregate basis sign.

**Refused when**

- A conflicting charge identifies row and item and forbids the offending sign.

**Edge cases**

- Use negative direction only for negative total charges.
- Accept zero shares in either direction.

**Evidence** [landed_cost_voucher.py L420–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L420-L433) `LandedCostVoucher.validate_charges_follow_total_sign`

**Tests cited** `TestLandedCostVoucher.test_manual_distribution_refuses_negative_charges`

---

<a id="e-stk-rcpt-dlv-123"></a>

### E-STK-RCPT-DLV-123 · Receipt summary

`integration` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.LandedCostVoucher.get_receipt_document_details` · applies to Landed Cost Voucher · confidence high

After access check return supplier and posting date with base grand total for Purchase Invoice and Purchase Receipt or total for Subcontracting Receipt. Stock Entry returns only total incoming value as grand total.

**Conditions**

- After access check return supplier and posting date with base grand total for Purchase Invoice and Purchase Receipt or total for Subcontracting Receipt.
- Stock Entry returns only total incoming value as grand total.

**Steps**

1. After access check return supplier and posting date with base grand total for Purchase Invoice and Purchase Receipt or total for Subcontracting Receipt.
2. Stock Entry returns only total incoming value as grand total.

**Evidence** [landed_cost_voucher.py L436–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L436-L456) `LandedCostVoucher.get_receipt_document_details`

**Tests cited** `TestLandedCostVoucher.test_receipt_reads_need_document_access`

---

<a id="e-stk-rcpt-dlv-124"></a>

### E-STK-RCPT-DLV-124 · Apply and unwind

`state` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

Submission checks allocation first. Both submission and cancellation then rebuild landed cost, refresh invoice claims and request project costs in order.

**Steps**

1. Submission checks allocation first.
2. Both submission and cancellation then rebuild landed cost, refresh invoice claims and request project costs in order.

**Evidence** [landed_cost_voucher.py L458–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L458-L462) `LandedCostVoucher.on_submit`; [landed_cost_voucher.py L464–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L464-L467) `LandedCostVoucher.on_cancel`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher`, `TestLandedCostVoucherAccountingDimensions.test_cancelling_the_voucher_nets_each_dimension_to_zero`

---

<a id="e-stk-rcpt-dlv-125"></a>

### E-STK-RCPT-DLV-125 · Project refresh

`automation` · trigger `validate` · applies to Landed Cost Voucher · confidence medium

Only when Buying Settings `project_update_frequency` is Each Transaction, collect distinct inherited project dimensions excluding null and empty and request purchase cost recomputation.

**Conditions**

- Only when Buying Settings `project_update_frequency` is Each Transaction, collect distinct inherited project dimensions excluding null and empty and request purchase cost recomputation.

**Settings**

- Buying Settings `project_update_frequency` gates immediate refresh. The schema defaults `project_update_frequency` to Each Transaction.

**Edge cases**

- Only when Buying Settings `project_update_frequency` is Each Transaction, collect distinct inherited project dimensions excluding null and empty and request purchase cost recomputation.

**Open questions**

- Which other project cost components are recomputed externally?

**Evidence** [landed_cost_voucher.py L469–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L469-L475) `LandedCostVoucher.update_project_purchase_cost`; [buying_settings.json L215–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L215-L221) `<module>`

---

<a id="e-stk-rcpt-dlv-126"></a>

### E-STK-RCPT-DLV-126 · Persist claims

`state` · trigger `called-by:update_claimed_landed_cost` · applies to Landed Cost Voucher · confidence high

For each distinct vendor invoice write `claimed_landed_cost_amount` from summed numeric submitted claim rows for that invoice. The shared sum can exclude a specified parent and lock results, neither requested for this write.

**Conditions**

- For each distinct vendor invoice write `claimed_landed_cost_amount` from summed numeric submitted claim rows for that invoice.
- The shared sum can exclude a specified parent and lock results, neither requested for this write.

**Steps**

1. For each distinct vendor invoice write `claimed_landed_cost_amount` from summed numeric submitted claim rows for that invoice.
2. The shared sum can exclude a specified parent and lock results, neither requested for this write.

**Evidence** [landed_cost_voucher.py L477–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L477-L484) `LandedCostVoucher.update_claimed_landed_cost`; [landed_cost_voucher.py L706–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L706-L719) `get_claimed_landed_cost`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-127"></a>

### E-STK-RCPT-DLV-127 · Concurrent claim ceiling

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Combine numeric claims per invoice. Lock invoice base total and submitted claims excluding this voucher. Compare aggregate to base total less other claims, rounding each side separately to two places. Equality passes.

**Refused when**

- Excess identifies invoice, attempted claim and available amount.

**Porting notes**

- Maintain row locks until the surrounding transaction ends.

**Evidence** [landed_cost_voucher.py L486–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L486-L505) `LandedCostVoucher.validate_vendor_invoice_claims`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-128"></a>

### E-STK-RCPT-DLV-128 · Revalue source items

`state` · trigger `called-by:update_landed_cost` · applies to Landed Cost Voucher · confidence high

For each receipt check assets unless cancelling. Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise. Persist every child directly. Skip serial updates for Stock Entry and Subcontracting Receipt.

**Conditions**

- For each receipt check assets unless cancelling.
- Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise.
- Skip serial updates for Stock Entry and Subcontracting Receipt.

**Steps**

1. For each receipt check assets unless cancelling.
2. Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise.
3. Persist every child directly.
4. Skip serial updates for Stock Entry and Subcontracting Receipt.

**Edge cases**

- Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise.
- Skip serial updates for Stock Entry and Subcontracting Receipt.

**Evidence** [landed_cost_voucher.py L507–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L507-L533) `LandedCostVoucher.update_landed_cost`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_stock_impact`, `TestLandedCostVoucher.test_multiple_landed_cost_voucher_against_pr`, `TestLandedCostVoucher.test_lcv_for_work_order_scr`

---

<a id="e-stk-rcpt-dlv-129"></a>

### E-STK-RCPT-DLV-129 · Replay source ledgers

`posting` · trigger `called-by:update_landed_cost` · applies to Landed Cost Voucher · confidence high

Reload each source in a second pass. Simulate cancellation for stock and general ledger reversal in repost mode. Restore submitted status, rebuild legacy bundles and repost stock then general ledger. Allow negative stock and mark voucher origin on both stock passes, bundle creation, Purchase Receipt general posting and future repost request.

**Conditions**

- Simulate cancellation for stock and general ledger reversal in repost mode.

**Steps**

1. Reload each source in a second pass.
2. Simulate cancellation for stock and general ledger reversal in repost mode.
3. Restore submitted status, rebuild legacy bundles and repost stock then general ledger.
4. Allow negative stock and mark voucher origin on both stock passes, bundle creation, Purchase Receipt general posting and future repost request.

**Edge cases**

- Allow negative stock and mark voucher origin on both stock passes, bundle creation, Purchase Receipt general posting and future repost request.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Source inventory | Source issues | Recomputed receipt valuation | Replay both passes excluding cancelled charges |
| general | Source asset or inventory | Source offsets | Revised company values | Reverse and recreate underlying entries |

**Evidence** [landed_cost_voucher.py L535–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L535-L550) `LandedCostVoucher.update_landed_cost`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_stock_impact`, `TestLandedCostVoucher.test_landed_cost_voucher_with_serial_batch_for_legacy_pr`, `TestLandedCostVoucher.test_landed_cost_voucher_does_not_change_qty_across_stock_reco`, `TestLandedCostVoucherAccountingDimensions.test_cancelling_the_voucher_nets_each_dimension_to_zero`

---

<a id="e-stk-rcpt-dlv-130"></a>

### E-STK-RCPT-DLV-130 · Asset readiness

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

For each receipt while the voucher is not cancelled, check every fixed asset line in the entire voucher, including those belonging to other receipts. Find noncancelled Assets by item and purchase invoice for invoice origins or purchase receipt otherwise. Sum integer asset quantities before checking individual statuses.

**Conditions**

- For each receipt while the voucher is not cancelled, check every fixed asset line in the entire voucher, including those belonging to other receipts.
- Find noncancelled Assets by item and purchase invoice for invoice origins or purchase receipt otherwise.
- Sum integer asset quantities before checking individual statuses.

**Refused when**

- No assets or a shortfall requires additional linked quantity.
- Any submitted asset requires removing that item.

**Edge cases**

- Find noncancelled Assets by item and purchase invoice for invoice origins or purchase receipt otherwise.

**Evidence** [landed_cost_voucher.py L552–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L552-L588) `LandedCostVoucher.validate_asset_qty_and_status`

**Tests cited** `TestLandedCostVoucher.test_asset_lcv`

---

<a id="e-stk-rcpt-dlv-131"></a>

### E-STK-RCPT-DLV-131 · Serial purchase rates

`state` · trigger `called-by:update_landed_cost` · applies to Landed Cost Voucher · confidence high

For nonasset rows with serials retain list inputs or split comma and newline text into trimmed nonempty names. For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Conditions**

- For nonasset rows with serials retain list inputs or split comma and newline text into trimmed nonempty names.
- For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Steps**

1. For nonasset rows with serials retain list inputs or split comma and newline text into trimmed nonempty names.
2. For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Edge cases**

- For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Evidence** [landed_cost_voucher.py L590–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L590-L600) `LandedCostVoucher.update_rate_in_serial_no_for_non_asset_items`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_for_serialized_item`, `TestLandedCostVoucher.test_serialized_lcv_delivered`

---

<a id="e-stk-rcpt-dlv-132"></a>

### E-STK-RCPT-DLV-132 · Vendor balance lookup

`permission` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.LandedCostVoucher.get_vendor_invoice_amount` · applies to Landed Cost Voucher · confidence high

Require invoice read access. Query eligible invoices by name and company and return first unclaimed amount or zero.

**Conditions**

- Require invoice read access.

**Refused when**

- Inaccessible invoice prevents lookup.

**Edge cases**

- Query eligible invoices by name and company and return first unclaimed amount or zero.

**Evidence** [landed_cost_voucher.py L603–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L603-L605) `LandedCostVoucher.get_vendor_invoice_amount`; [landed_cost_voucher.py L722–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L722-L724) `get_unclaimed_amount`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_row_without_amount_claims_unclaimed_amount`

---

<a id="e-stk-rcpt-dlv-133"></a>

### E-STK-RCPT-DLV-133 · Receipt access

`permission` · trigger `called-by:LandedCostVoucher.get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

Whitelist Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry before requiring select rights on the named record.

**Conditions**

- Whitelist Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry before requiring select rights on the named record.

**Refused when**

- Unsupported receipt type is refused.
- Denied selection prevents receipt access.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `LandedCostVoucher.get_items_from_purchase_receipts`, `LandedCostVoucher.get_receipt_document_details`.

**Evidence** [landed_cost_voucher.py L608–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L608-L612) `check_receipt_document_access`; [landed_cost_voucher.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L24-L24) `<module>`

**Tests cited** `TestLandedCostVoucher.test_receipt_reads_need_document_access`, `TestLandedCostVoucher.test_get_items_needs_receipt_access`

---

<a id="e-stk-rcpt-dlv-134"></a>

### E-STK-RCPT-DLV-134 · Eligible cost rows

`integration` · trigger `called-by:get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

Join Stock Entry Detail or corresponding receipt Item children to Item by code. Filter named parent and stock or fixed asset items. Order by child index and return identity, quantity, description, cost center and origin.

**Steps**

1. Join Stock Entry Detail or corresponding receipt Item children to Item by code.
2. Filter named parent and stock or fixed asset items.
3. Order by child index and return identity, quantity, description, cost center and origin.

**Evidence** [landed_cost_voucher.py L615–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L615-L641) `get_pr_items`

**Tests cited** `TestLandedCostVoucher.test_stock_manager_gets_items_from_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-135"></a>

### E-STK-RCPT-DLV-135 · Cost row valuation

`calculation` · trigger `called-by:get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

For Subcontracting Receipt exclude populated secondary or valuation types and use rate and amount. For Stock Entry use finished rows only with basic rate and amount. For other sources use base net rate and amount plus fixed asset flag.

**Conditions**

- For Subcontracting Receipt exclude populated secondary or valuation types and use rate and amount.
- For Stock Entry use finished rows only with basic rate and amount.
- For other sources use base net rate and amount plus fixed asset flag.

**Steps**

1. For Subcontracting Receipt exclude populated secondary or valuation types and use rate and amount.
2. For Stock Entry use finished rows only with basic rate and amount.
3. For other sources use base net rate and amount plus fixed asset flag.

**Evidence** [landed_cost_voucher.py L643–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L643-L667) `get_pr_items`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_uses_discounted_purchase_values`, `TestLandedCostVoucher.test_lcv_for_work_order_scr`

---

<a id="e-stk-rcpt-dlv-136"></a>

### E-STK-RCPT-DLV-136 · Vendor search

`permission` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.get_vendor_invoices` · applies to Landed Cost Voucher · confidence high

Without invoice read return empty. Intersect eligible invoices with permission-visible names and optionally filter name containing text. Only a truthy start argument applies page length and offset. Return lists without explicit order.

**Conditions**

- Without invoice read return empty.
- Intersect eligible invoices with permission-visible names and optionally filter name containing text.
- Only a truthy start argument applies page length and offset.
- Return lists without explicit order.

**Refused when**

- Case-insensitive initial select, delete or update text causes invalid-search refusal.

**Edge cases**

- Without invoice read return empty.

**Evidence** [landed_cost_voucher.py L672–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L672-L691) `get_vendor_invoices`

**Tests cited** `TestLandedCostVoucher.test_get_vendor_invoices_runs`, `TestLandedCostVoucher.test_vendor_invoice_search_applies_company_user_permission`

---

<a id="e-stk-rcpt-dlv-137"></a>

### E-STK-RCPT-DLV-137 · Residual absorption

`calculation` · trigger `called-by:LandedCostVoucher.distribute_charges` · applies to Landed Cost Voucher · confidence high

Visit eligible items in reverse until difference vanishes. Use sign negative for negative charges and positive otherwise. Apply the entire same-direction difference, otherwise clamp subtraction to signed available share. Round both updated charge and remaining difference each iteration at supplied precision.

**Conditions**

- Visit eligible items in reverse until difference vanishes.
- Use sign negative for negative charges and positive otherwise.
- Apply the entire same-direction difference, otherwise clamp subtraction to signed available share.

**Steps**

1. Visit eligible items in reverse until difference vanishes.
2. Use sign negative for negative charges and positive otherwise.
3. Apply the entire same-direction difference, otherwise clamp subtraction to signed available share.
4. Round both updated charge and remaining difference each iteration at supplied precision.

**Edge cases**

- Use sign negative for negative charges and positive otherwise.
- Apply the entire same-direction difference, otherwise clamp subtraction to signed available share.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `LandedCostVoucher.distribute_charges`, `LandedCostVoucher.validate_applicable_charges_for_item`.

**Formula**

adjustment = diff when diff × sign &gt; 0, otherwise sign × maximum of signed diff and negative signed share

**Evidence** [landed_cost_voucher.py L694–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L694-L703) `absorb_rounding_difference`

**Tests cited** `TestLandedCostVoucher.test_small_charge_distribution_has_no_negative_share`, `TestLandedCostVoucher.test_manual_rounding_difference_keeps_shares_non_negative`, `TestLandedCostVoucher.test_landed_cost_remainder_never_turns_an_item_negative`

---

<a id="e-stk-rcpt-dlv-138"></a>

### E-STK-RCPT-DLV-138 · Unclaimed invoice population

`calculation` · trigger `called-by:get_unclaimed_amount` · applies to Landed Cost Voucher · confidence high

Join submitted same-company invoices to children and nonstock items. Exclude subcontracted invoices, returns and stock updating invoices. Restrict name when given and retain positive unclaimed amounts only. Multiple eligible children can repeat a name. The unclaimed amount equals the invoice base total less the stored claimed landed cost.

**Conditions**

- Exclude subcontracted invoices, returns and stock updating invoices.
- Restrict name when given and retain positive unclaimed amounts only.

**Steps**

1. Join submitted same-company invoices to children and nonstock items.
2. Exclude subcontracted invoices, returns and stock updating invoices.
3. Restrict name when given and retain positive unclaimed amounts only.
4. Multiple eligible children can repeat a name.
5. The unclaimed amount equals the invoice base total less the stored claimed landed cost.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_unclaimed_amount`, `get_vendor_invoices`.

**Formula**

`unclaimed_amount` = `base_total` − `claimed_landed_cost_amount`

**Evidence** [landed_cost_voucher.py L727–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L727-L756) `get_vendor_invoice_query`

**Tests cited** `TestLandedCostVoucher.test_get_vendor_invoices_runs`, `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-139"></a>

### E-STK-RCPT-DLV-139 · Charge dimensions

`defaulting` · trigger `called-by:get_row_dimensions` · applies to Landed Cost Voucher · confidence high

For cost center, project and accounting dimensions choose charge value then voucher item value then null. Custom overrides keep only truthy dimensions excluding cost center and project.

**Conditions**

- For cost center, project and accounting dimensions choose charge value then voucher item value then null.
- Custom overrides keep only truthy dimensions excluding cost center and project.

**Steps**

1. For cost center, project and accounting dimensions choose charge value then voucher item value then null.
2. Custom overrides keep only truthy dimensions excluding cost center and project.

**Edge cases**

- For cost center, project and accounting dimensions choose charge value then voucher item value then null.

**Evidence** [landed_cost_voucher.py L759–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L759-L764) `get_lcv_dimension_fields`; [landed_cost_voucher.py L767–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L767-L770) `get_row_dimensions`; [landed_cost_voucher.py L773–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L773-L778) `get_custom_dimension_overrides`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_charge_row_dimension_reaches_gl_entry`, `TestLandedCostVoucherAccountingDimensions.test_charge_row_cost_center_and_project_override_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_blank_charge_row_falls_back_to_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_charge_rows_on_same_account_with_different_dimensions_stay_separate`

---

<a id="e-stk-rcpt-dlv-140"></a>

### E-STK-RCPT-DLV-140 · Charge events

`calculation` · trigger `client` · applies to Landed Cost Voucher · confidence high

Use company currency labels when set. Request items only with references and redistribute on response, basis change or removal. Account and amount edits request account currency and base amount. The amount handler sums numeric base amounts then redistributes.

**Conditions**

- Use company currency labels when set.
- Request items only with references and redistribute on response, basis change or removal.

**Steps**

1. Use company currency labels when set.
2. Request items only with references and redistribute on response, basis change or removal.
3. Account and amount edits request account currency and base amount.
4. The amount handler sums numeric base amounts then redistributes.

**Refused when**

- Without references prompt for receipts.

**Formula**

`total_taxes_and_charges` = sum of `base_amount`

**Evidence** [landed_cost_voucher.js L6–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L6-L8) `<module>`; [landed_cost_voucher.js L38–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L38-L74) `<module>`; [landed_cost_voucher.js L135–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L135-L154) `<module>`

---

<a id="e-stk-rcpt-dlv-141"></a>

### E-STK-RCPT-DLV-141 · Browser allocation

`calculation` · trigger `client` · applies to Landed Cost Voucher · confidence high

With taxes outside manual mode sum lowercase basis values and round at first row precision. On zero clear shares and alert only with rows. Otherwise multiply each basis by total before division, rounding at individual charge precision. Absorb rounded residual in reverse across all rows with signed reductions capped at signed shares, rounding changes and remainder at first charge precision.

**Conditions**

- With taxes outside manual mode sum lowercase basis values and round at first row precision.
- On zero clear shares and alert only with rows.
- Otherwise multiply each basis by total before division, rounding at individual charge precision.
- Absorb rounded residual in reverse across all rows with signed reductions capped at signed shares, rounding changes and remainder at first charge precision.

**Steps**

1. With taxes outside manual mode sum lowercase basis values and round at first row precision.
2. On zero clear shares and alert only with rows.
3. Otherwise multiply each basis by total before division, rounding at individual charge precision.
4. Absorb rounded residual in reverse across all rows with signed reductions capped at signed shares, rounding changes and remainder at first charge precision.

**Refused when**

- A zero basis with rows produces a warning.

**Edge cases**

- On zero clear shares and alert only with rows.
- Otherwise multiply each basis by total before division, rounding at individual charge precision.

**Formula**

share = rounded row basis × total charges divided by rounded basis sum

**Evidence** [landed_cost_voucher.js L75–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L75-L134) `<module>`

---

<a id="e-stk-rcpt-dlv-142"></a>

### E-STK-RCPT-DLV-142 · Cost source controls

`defaulting` · trigger `client` · applies to Landed Cost Voucher · confidence high

Offer submitted company receipts, limiting invoices to stock updating and Stock Entry to Manufacture or Repack. Search vendor invoices by company. For populated receipt or invoice selections merge returned receipt details or available amount into the child and refresh.

**Conditions**

- For populated receipt or invoice selections merge returned receipt details or available amount into the child and refresh.

**Steps**

1. Offer submitted company receipts, limiting invoices to stock updating and Stock Entry to Manufacture or Repack.
2. Search vendor invoices by company.
3. For populated receipt or invoice selections merge returned receipt details or available amount into the child and refresh.

**Evidence** [landed_cost_voucher.js L156–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L156-L233) `<module>`

---

<a id="e-stk-rcpt-dlv-143"></a>

### E-STK-RCPT-DLV-143 · Bin snapshot

`defaulting` · trigger `called-by:PackedItem.set_actual_and_projected_qty` · applies to Packed Item · confidence high

Use item and warehouse to read actual and projected Bin quantities. Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Conditions**

- Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Steps**

1. Use item and warehouse to read actual and projected Bin quantities.
2. Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Edge cases**

- Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Evidence** [packed_item.py L69–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L69-L78) `PackedItem.set_actual_and_projected_qty`; [packed_item.py L764–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L764-L772) `get_packed_item_bin_qty`

**Tests cited** `TestDeliveryNote.test_bin_details_of_packed_item`

---

<a id="e-stk-rcpt-dlv-144"></a>

### E-STK-RCPT-DLV-144 · Packing eligibility

`automation` · trigger `validate` · applies to Packed Item · confidence high

Skip subcontracted documents and `update_after_submit` actions. Enable child pricing only without `return_against` and with `editable_bundle_item_rates`. Index stale rows, fetch order rows unless supplied, retrieve past returns only on returns and decide reset. Process only enabled bundles matching `new_item_code`.

**Conditions**

- Skip subcontracted documents and `update_after_submit` actions.
- Enable child pricing only without `return_against` and with `editable_bundle_item_rates`.
- Index stale rows, fetch order rows unless supplied, retrieve past returns only on returns and decide reset.
- Process only enabled bundles matching `new_item_code`.

**Steps**

1. Skip subcontracted documents and `update_after_submit` actions.
2. Enable child pricing only without `return_against` and with `editable_bundle_item_rates`.
3. Index stale rows, fetch order rows unless supplied, retrieve past returns only on returns and decide reset.
4. Process only enabled bundles matching `new_item_code`.

**Settings**

- Selling Settings `editable_bundle_item_rates` permits pricing from children. The schema defaults `editable_bundle_item_rates` to disabled.

**Edge cases**

- Skip subcontracted documents and `update_after_submit` actions.

**Evidence** [packed_item.py L81–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L108) `make_packing_list`; [packed_item.py L184–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L184-L185) `is_product_bundle`; [selling_settings.json L205–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L205-L213) `<module>`

**Tests cited** `TestPackedItem.test_adding_bundle_item`, `TestPackedItem.test_return_keeps_bundle_rate_of_original`

---

<a id="e-stk-rcpt-dlv-145"></a>

### E-STK-RCPT-DLV-145 · Packing sequence

`automation` · trigger `validate` · applies to Packed Item · confidence high

For every component occurrence use one row per pick location or one without location. Reuse or create, apply basic fields then split return override, stock and price, then location overrides. Accumulate eligible prices only for nonzero parent quantities. Remove unused picks only without reset and apply accumulated rates when present.

**Conditions**

- For every component occurrence use one row per pick location or one without location.
- Accumulate eligible prices only for nonzero parent quantities.
- Remove unused picks only without reset and apply accumulated rates when present.

**Steps**

1. For every component occurrence use one row per pick location or one without location.
2. Reuse or create, apply basic fields then split return override, stock and price, then location overrides.
3. Accumulate eligible prices only for nonzero parent quantities.
4. Remove unused picks only without reset and apply accumulated rates when present.

**Evidence** [packed_item.py L105–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L105-L144) `make_packing_list`

**Tests cited** `TestPackedItem.test_updating_bundle_item`, `TestPackedItem.test_zero_qty_bundle_row_keeps_its_rate`, `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-146"></a>

### E-STK-RCPT-DLV-146 · Bundle components

`integration` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

Read component code, quantity, unit and description from enabled bundles joined by parent with matching new item, ordered by component index. Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Conditions**

- Read component code, quantity, unit and description from enabled bundles joined by parent with matching new item, ordered by component index.
- Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Steps**

1. Read component code, quantity, unit and description from enabled bundles joined by parent with matching new item, ordered by component index.
2. Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Edge cases**

- Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_kept_packed_items`, `make_packing_list`.

**Evidence** [packed_item.py L147–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L147-L153) `get_bundle_components`; [packed_item.py L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L250-L267) `get_product_bundle_items`

**Tests cited** `TestPackedItem.test_updating_bundle_with_a_repeated_component`

---

<a id="e-stk-rcpt-dlv-147"></a>

### E-STK-RCPT-DLV-147 · Surviving components

`integration` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

For item codes represented as packed parents, pair components with order rows. Consume the first reusable packed row per occurrence, yielding that row, parent and stock quantity per unit in the retained unit. Skip unmatched occurrences.

**Conditions**

- For item codes represented as packed parents, pair components with order rows.
- Skip unmatched occurrences.

**Steps**

1. For item codes represented as packed parents, pair components with order rows.
2. Consume the first reusable packed row per occurrence, yielding that row, parent and stock quantity per unit in the retained unit.
3. Skip unmatched occurrences.

**Edge cases**

- Skip unmatched occurrences.

**Evidence** [packed_item.py L156–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L156-L181) `get_kept_packed_items`

**Tests cited** `TestDeliveryNote.test_auto_set_batch_counts_a_packed_item_at_its_bundle_row_qty_now`, `TestDeliveryNote.test_auto_set_batch_skips_a_packed_item_of_a_removed_bundle_row`

---

<a id="e-stk-rcpt-dlv-148"></a>

### E-STK-RCPT-DLV-148 · Reuse index

`data-model` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

Group existing children in order by parent code, component code and parent row name. For new documents use the linked packed name or null instead. Discard unlinked new groups whose size differs from required component occurrences across all items.

**Conditions**

- For new documents use the linked packed name or null instead.

**Edge cases**

- For new documents use the linked packed name or null instead.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_kept_packed_items`, `make_packing_list`.

**Evidence** [packed_item.py L188–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L188-L223) `get_indexed_packed_items_table`

**Tests cited** `TestPackedItem.test_newly_mapped_doc_packed_items`, `TestPackedItem.test_newly_mapped_doc_with_removed_bundle_row`

---

<a id="e-stk-rcpt-dlv-149"></a>

### E-STK-RCPT-DLV-149 · Reset decision

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed. Preserve the table otherwise and return whether reset occurred.

**Conditions**

- Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed.
- Preserve the table otherwise and return whether reset occurred.

**Steps**

1. Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed.
2. Preserve the table otherwise and return whether reset occurred.

**Edge cases**

- Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed.
- Preserve the table otherwise and return whether reset occurred.

**Evidence** [packed_item.py L226–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L226-L247) `reset_packing_list`

**Tests cited** `TestPackedItem.test_updating_bundle_item`, `TestPackedItem.test_recurring_bundle_item`

---

<a id="e-stk-rcpt-dlv-150"></a>

### E-STK-RCPT-DLV-150 · Row identity

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Consume one matching stale row by location preference or append a fresh row. On reset reappend reused rows with index cleared and, only on new documents, name cleared. Write source packed link. Enable reservation when parent requests it and document or row is new.

**Conditions**

- On reset reappend reused rows with index cleared and, only on new documents, name cleared.
- Enable reservation when parent requests it and document or row is new.

**Steps**

1. Consume one matching stale row by location preference or append a fresh row.
2. On reset reappend reused rows with index cleared and, only on new documents, name cleared.
3. Write source packed link.
4. Enable reservation when parent requests it and document or row is new.

**Evidence** [packed_item.py L270–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L270-L305) `add_packed_item_row`

**Tests cited** `TestPackedItem.test_updating_bundle_with_a_repeated_component`, `TestPackingSlipReferences.test_packed_item_names_survive_delivery_note_edit`

---

<a id="e-stk-rcpt-dlv-151"></a>

### E-STK-RCPT-DLV-151 · Stale key

`defaulting` · trigger `called-by:add_packed_item_row` · applies to Packed Item · confidence high

For new documents prefer a nonempty bucket matching parent, component and linked packed name when supplied. Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Conditions**

- For new documents prefer a nonempty bucket matching parent, component and linked packed name when supplied.
- Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Steps**

1. For new documents prefer a nonempty bucket matching parent, component and linked packed name when supplied.
2. Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Edge cases**

- Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `add_packed_item_row`, `get_kept_packed_items`.

**Evidence** [packed_item.py L308–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L308-L313) `get_stale_packed_rows`; [packed_item.py L316–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L316-L323) `get_packed_item_key`

**Tests cited** `TestPackedItem.test_newly_mapped_doc_with_removed_bundle_row`

---

<a id="e-stk-rcpt-dlv-152"></a>

### E-STK-RCPT-DLV-152 · Location identity

`calculation` · trigger `called-by:add_packed_item_row` · applies to Packed Item · confidence high

Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty. Split trimmed serial text on commas and newlines ignoring blanks. Default to first row without location or match.

**Conditions**

- Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty.
- Default to first row without location or match.

**Steps**

1. Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty.
2. Split trimmed serial text on commas and newlines ignoring blanks.
3. Default to first row without location or match.

**Edge cases**

- Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty.

**Evidence** [packed_item.py L326–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L326-L330) `get_stale_row_idx`; [packed_item.py L347–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L347-L354) `is_packed_from`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestDeliveryNote.test_bundle_rows_of_a_repeated_serialized_component_get_their_own_serial_nos`

---

<a id="e-stk-rcpt-dlv-153"></a>

### E-STK-RCPT-DLV-153 · Picked rate

`state` · trigger `called-by:set_incoming_rate_from_bundle` · applies to Packed Item · confidence high

Persist bundle average rounded at incoming rate precision unless cached Item has serial numbers with individual valuation disabled. In that case leave the rate unchanged.

**Conditions**

- Persist bundle average rounded at incoming rate precision unless cached Item has serial numbers with individual valuation disabled.

**Steps**

1. Persist bundle average rounded at incoming rate precision unless cached Item has serial numbers with individual valuation disabled.
2. In that case leave the rate unchanged.

**Settings**

- Item `use_serial_no_wise_valuation` controls individual rates on serialized items. The schema defaults `use_serial_no_wise_valuation` to enabled.

**Edge cases**

- In that case leave the rate unchanged.

**Evidence** [packed_item.py L333–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L333-L337) `set_incoming_rate_from_bundle`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [item.json L547–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L547-L555) `<module>`

**Tests cited** `TestDeliveryNote.test_packed_item_incoming_rate_is_of_the_batch_picked_on_submit`, `TestDeliveryNote.test_packed_item_incoming_rate_of_serial_nos_valued_as_a_pool`

---

<a id="e-stk-rcpt-dlv-154"></a>

### E-STK-RCPT-DLV-154 · Location criteria

`defaulting` · trigger `called-by:get_location_filters` · applies to Packed Item · confidence high

Identify rows by `serial_and_batch_bundle` alone when populated, otherwise by warehouse alone.

**Conditions**

- Identify rows by `serial_and_batch_bundle` alone when populated, otherwise by warehouse alone.

**Edge cases**

- Identify rows by `serial_and_batch_bundle` alone when populated, otherwise by warehouse alone.

**Evidence** [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`

---

<a id="e-stk-rcpt-dlv-155"></a>

### E-STK-RCPT-DLV-155 · Remove unused locations

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Remove leftover indexed children only if their parent detail name is among current item rows linked to a pick list.

**Conditions**

- Remove leftover indexed children only if their parent detail name is among current item rows linked to a pick list.

**Evidence** [packed_item.py L357–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L357-L363) `remove_unused_pick_list_rows`

---

<a id="e-stk-rcpt-dlv-156"></a>

### E-STK-RCPT-DLV-156 · Component master

`integration` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Read the first matching Item left joined to company Item Default for name, stock flag, description, stock unit, valuation rate and default warehouse. No missing-item fallback is provided.

**Conditions**

- Read the first matching Item left joined to company Item Default for name, stock flag, description, stock unit, valuation rate and default warehouse.

**Steps**

1. Read the first matching Item left joined to company Item Default for name, stock flag, description, stock unit, valuation rate and default warehouse.
2. No missing-item fallback is provided.

**Edge cases**

- No missing-item fallback is provided.

**Evidence** [packed_item.py L366–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L366-L383) `get_packed_item_details`

---

<a id="e-stk-rcpt-dlv-157"></a>

### E-STK-RCPT-DLV-157 · Basic component fields

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Copy parent code and name or index, component code and master name and stock unit. Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Conditions**

- Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Steps**

1. Copy parent code and name or index, component code and master name and stock unit.
2. Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Edge cases**

- Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Evidence** [packed_item.py L386–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L386-L397) `update_packed_item_basic_data`; [packed_item.py L400–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L400-L406) `get_packed_qty`

**Tests cited** `TestPackedItem.test_adding_bundle_item`

---

<a id="e-stk-rcpt-dlv-158"></a>

### E-STK-RCPT-DLV-158 · Component demand

`calculation` · trigger `called-by:get_pick_list_locations` · applies to Packed Item · confidence high

Multiply numeric component quantity by its stock conversion then apply order ratio protection. Multiply that result by parent stock quantity and round once to Packed Item quantity precision.

**Steps**

1. Multiply numeric component quantity by its stock conversion then apply order ratio protection.
2. Multiply that result by parent stock quantity and round once to Packed Item quantity precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_pick_list_locations`, `update_packed_item_basic_data`.

**Formula**

qty = rounded component stock per unit × parent `stock_qty`

**Evidence** [packed_item.py L400–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L400-L406) `get_packed_qty`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`

**Tests cited** `TestPackedItem.test_component_uom_is_converted_to_stock_qty`, `TestPackedItem.test_update_items_packs_exact_component_qty_on_qty_increase`

---

<a id="e-stk-rcpt-dlv-159"></a>

### E-STK-RCPT-DLV-159 · Preserve ordered ratio

`calculation` · trigger `called-by:get_component_stock_qty_per_unit` · applies to Packed Item · confidence high

Only with a truthy saved per-unit ratio, multiply current ratio by ordered stock quantity and round at Packed Item quantity precision. Substitute saved ratio only when this differs from numeric ordered component quantity.

**Conditions**

- Only with a truthy saved per-unit ratio, multiply current ratio by ordered stock quantity and round at Packed Item quantity precision.
- Substitute saved ratio only when this differs from numeric ordered component quantity.

**Steps**

1. Only with a truthy saved per-unit ratio, multiply current ratio by ordered stock quantity and round at Packed Item quantity precision.
2. Substitute saved ratio only when this differs from numeric ordered component quantity.

**Formula**

`ordered_qty` = rounded `qty_per_unit` × `order_stock_qty`

**Evidence** [packed_item.py L416–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L416-L426) `get_ordered_qty_per_unit`

**Tests cited** `TestPackedItem.test_update_items_keeps_ordered_component_qty_after_uom_change`, `TestPackedItem.test_update_items_packs_exact_component_qty_on_qty_increase`

---

<a id="e-stk-rcpt-dlv-160"></a>

### E-STK-RCPT-DLV-160 · Unit factor

`calculation` · trigger `called-by:get_component_stock_qty_per_unit` · applies to Packed Item · confidence high

Use one for absent or matching unit or unknown item. Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one. Fall back to general unit conversion then one for missing or zero. Strict missing-factor refusal is not requested.

**Conditions**

- Use one for absent or matching unit or unknown item.
- Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one.
- Fall back to general unit conversion then one for missing or zero.

**Steps**

1. Use one for absent or matching unit or unknown item.
2. Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one.
3. Fall back to general unit conversion then one for missing or zero.
4. Strict missing-factor refusal is not requested.

**Edge cases**

- Use one for absent or matching unit or unknown item.
- Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one.
- Fall back to general unit conversion then one for missing or zero.
- Strict missing-factor refusal is not requested.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_component_stock_qty_per_unit`, `get_items_from_product_bundle`.

**Evidence** [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

**Tests cited** `TestPackedItem.test_component_uom_is_converted_to_stock_qty`, `TestPackedItem.test_get_items_from_product_bundle_converts_component_uom`

---

<a id="e-stk-rcpt-dlv-161"></a>

### E-STK-RCPT-DLV-161 · Component warehouse

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For nonreturns inherit source warehouse if reserved or child warehouse missing. Except for reserved nonreturns follow a changed parent warehouse when still on its saved warehouse. If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Conditions**

- For nonreturns inherit source warehouse if reserved or child warehouse missing.
- Except for reserved nonreturns follow a changed parent warehouse when still on its saved warehouse.
- If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Steps**

1. For nonreturns inherit source warehouse if reserved or child warehouse missing.
2. Except for reserved nonreturns follow a changed parent warehouse when still on its saved warehouse.
3. If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Edge cases**

- For nonreturns inherit source warehouse if reserved or child warehouse missing.
- If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Evidence** [packed_item.py L436–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L436-L454) `update_packed_item_stock_data`; [packed_item.py L467–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L467-L473) `is_on_old_row_warehouse`

**Tests cited** `TestPackedItem.test_packed_items_follow_a_changed_bundle_row_warehouse`, `TestPackedItem.test_return_keeps_packed_item_warehouse`, `TestPackedItem.test_mapped_docs_keep_order_packed_item_warehouse`, `TestPackedItem.test_amended_order_keeps_packed_item_warehouse`

---

<a id="e-stk-rcpt-dlv-162"></a>

### E-STK-RCPT-DLV-162 · Component stock flags

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Fill absent target warehouse from parent and clear reservation for nonstock items. Set numeric actual and projected quantities from first matching component warehouse bin or zero. Copy Stock Settings `use_serial_batch_fields`.

**Conditions**

- Fill absent target warehouse from parent and clear reservation for nonstock items.

**Steps**

1. Fill absent target warehouse from parent and clear reservation for nonstock items.
2. Set numeric actual and projected quantities from first matching component warehouse bin or zero.
3. Copy Stock Settings `use_serial_batch_fields`.

**Settings**

- Stock Settings `use_serial_batch_fields` selects legacy entry fields. The schema defaults `use_serial_batch_fields` to enabled.

**Edge cases**

- Fill absent target warehouse from parent and clear reservation for nonstock items.
- Set numeric actual and projected quantities from first matching component warehouse bin or zero.

**Evidence** [packed_item.py L455–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L455-L464) `update_packed_item_stock_data`; [packed_item.py L764–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L764-L772) `get_packed_item_bin_qty`; [stock_settings.json L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L417) `<module>`

**Tests cited** `TestDeliveryNote.test_use_serial_batch_fields_for_packed_items`

---

<a id="e-stk-rcpt-dlv-163"></a>

### E-STK-RCPT-DLV-163 · Component source links

`defaulting` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

Collect distinct nonblank `so_detail` references for normal packing. For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order. Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Conditions**

- Collect distinct nonblank `so_detail` references for normal packing.
- For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order.
- Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Steps**

1. Collect distinct nonblank `so_detail` references for normal packing.
2. For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order.
3. Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Edge cases**

- For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order.
- Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_kept_packed_items`, `get_order_packed_item_pairs`, `make_packing_list`.

**Evidence** [packed_item.py L476–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L476-L482) `get_order_packed_items`; [packed_item.py L485–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L485-L488) `get_linked_packed_item`; [packed_item.py L491–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L491-L492) `get_packed_item_link_field`; [packed_item.py L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L495-L501) `get_order_row`

**Tests cited** `TestPackedItem.test_returning_full_bundles`, `TestPackedItem.test_mapped_docs_keep_order_packed_item_warehouse`

---

<a id="e-stk-rcpt-dlv-164"></a>

### E-STK-RCPT-DLV-164 · Ordered component ratios

`calculation` · trigger `called-by:get_order_packed_items` · applies to Packed Item · confidence high

Return empty without source rows. Join packed rows of specified parent type and source detail names to that type’s item rows. Group by detail in packed index order retaining names, parent and component codes, warehouse, reservation, packed and picked quantities and sales order component. Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Conditions**

- Return empty without source rows.
- Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Steps**

1. Return empty without source rows.
2. Join packed rows of specified parent type and source detail names to that type’s item rows.
3. Group by detail in packed index order retaining names, parent and component codes, warehouse, reservation, packed and picked quantities and sales order component.
4. Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Edge cases**

- Return empty without source rows.
- Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Formula**

`qty_per_unit` = qty / `order_stock_qty` when nonzero

**Evidence** [packed_item.py L504–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L504-L537) `get_packed_items_of_order_rows`

**Tests cited** `TestPackedItem.test_update_items_keeps_ordered_component_qty_after_uom_change`

---

<a id="e-stk-rcpt-dlv-165"></a>

### E-STK-RCPT-DLV-165 · Match duplicate components

`integration` · trigger `called-by:get_component_order_rows` · applies to Packed Item · confidence high

Consume the first matching parent and component per occurrence. On returns group deliveries by order packed link or own name, consume group leaders and expand each matched group to all locations. Retain one empty pairing for misses.

**Conditions**

- Retain one empty pairing for misses.

**Steps**

1. Consume the first matching parent and component per occurrence.
2. On returns group deliveries by order packed link or own name, consume group leaders and expand each matched group to all locations.
3. Retain one empty pairing for misses.

**Edge cases**

- Retain one empty pairing for misses.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_component_order_rows`, `get_order_packed_item_pairs`.

**Evidence** [packed_item.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L540-L544) `pop_order_packed_item`; [packed_item.py L547–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L547-L569) `get_component_order_rows`

**Tests cited** `TestPackedItem.test_updating_bundle_with_a_repeated_component`, `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-166"></a>

### E-STK-RCPT-DLV-166 · Pair existing rows

`integration` · trigger `called-by:get_order_packed_item_pairs` · applies to Packed Item · confidence high

For each item match packed parent detail to name or index. Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list. Emit only matched pairs.

**Conditions**

- For each item match packed parent detail to name or index.
- Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list.
- Emit only matched pairs.

**Steps**

1. For each item match packed parent detail to name or index.
2. Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list.
3. Emit only matched pairs.

**Edge cases**

- Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list.

**Evidence** [packed_item.py L572–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L572-L590) `get_order_packed_item_pairs`

**Tests cited** `TestPackedItem.test_mapped_docs_keep_order_packed_item_warehouse`

---

<a id="e-stk-rcpt-dlv-167"></a>

### E-STK-RCPT-DLV-167 · Pick priorities

`integration` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Without a pick list or results return empty. Select Pick List Item by component, sales order detail and list plus product bundle item when source packed row exists. Order quantity descending then stably prioritize rows matching stale locations. Allocate computed demand in that order.

**Conditions**

- Without a pick list or results return empty.
- Select Pick List Item by component, sales order detail and list plus product bundle item when source packed row exists.

**Steps**

1. Without a pick list or results return empty.
2. Select Pick List Item by component, sales order detail and list plus product bundle item when source packed row exists.
3. Order quantity descending then stably prioritize rows matching stale locations.
4. Allocate computed demand in that order.

**Edge cases**

- Without a pick list or results return empty.

**Evidence** [packed_item.py L593–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L593-L627) `get_pick_list_locations`

---

<a id="e-stk-rcpt-dlv-168"></a>

### E-STK-RCPT-DLV-168 · Allocate locations

`calculation` · trigger `called-by:get_pick_list_locations` · applies to Packed Item · confidence high

For picks use picked less delivered rounded to delivered quantity precision. For each row take lesser of availability and demand, retaining positives only and rounding remaining demand at Packed Item quantity precision after each take. If none positive start first row at zero. Add all remainder to last retained row even beyond availability.

**Conditions**

- For picks use picked less delivered rounded to delivered quantity precision.
- For each row take lesser of availability and demand, retaining positives only and rounding remaining demand at Packed Item quantity precision after each take.
- If none positive start first row at zero.

**Steps**

1. For picks use picked less delivered rounded to delivered quantity precision.
2. For each row take lesser of availability and demand, retaining positives only and rounding remaining demand at Packed Item quantity precision after each take.
3. If none positive start first row at zero.
4. Add all remainder to last retained row even beyond availability.

**Edge cases**

- If none positive start first row at zero.

**Formula**

`pack_qty` = minimum of available and remaining plus final residual on last location

**Evidence** [packed_item.py L630–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L630-L633) `allocate_picked_qty`; [packed_item.py L636–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L636-L651) `allocate_qty`

---

<a id="e-stk-rcpt-dlv-169"></a>

### E-STK-RCPT-DLV-169 · Previous component returns

`calculation` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For all source packed names group submitted Packed Item rows by `return_against_packed_item` and take absolute summed quantity. Return empty without names.

**Conditions**

- For all source packed names group submitted Packed Item rows by `return_against_packed_item` and take absolute summed quantity.
- Return empty without names.

**Steps**

1. For all source packed names group submitted Packed Item rows by `return_against_packed_item` and take absolute summed quantity.
2. Return empty without names.

**Edge cases**

- Return empty without names.

**Formula**

returned = absolute sum of qty per original row

**Evidence** [packed_item.py L654–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L654-L667) `get_returned_packed_qty`

**Tests cited** `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-170"></a>

### E-STK-RCPT-DLV-170 · Split component returns

`calculation` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For returns group linked rows by component object identity, skipping singleton groups. Round negative summed ratios times parent stock quantity at packed quantity precision. Allocate across delivered quantities less prior returns rounded at that precision. Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows. If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Conditions**

- For returns group linked rows by component object identity, skipping singleton groups.
- Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows.
- If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Steps**

1. For returns group linked rows by component object identity, skipping singleton groups.
2. Round negative summed ratios times parent stock quantity at packed quantity precision.
3. Allocate across delivered quantities less prior returns rounded at that precision.
4. Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows.
5. If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Edge cases**

- Round negative summed ratios times parent stock quantity at packed quantity precision.
- Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows.
- If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Formula**

demand = rounded negative sum of `qty_per_unit` × `stock_qty`

**Evidence** [packed_item.py L670–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L670-L698) `get_return_qty`

**Tests cited** `TestPackedItem.test_returning_partial_bundles`, `TestPackedItem.test_returning_partial_bundle_qty`

---

<a id="e-stk-rcpt-dlv-171"></a>

### E-STK-RCPT-DLV-171 · Apply pick

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Clear serials for a location mismatch. Overwrite quantity with allocation rounded to row precision, warehouse and batch from location, then rebuild serial text.

**Conditions**

- Clear serials for a location mismatch.
- Overwrite quantity with allocation rounded to row precision, warehouse and batch from location, then rebuild serial text.

**Steps**

1. Clear serials for a location mismatch.
2. Overwrite quantity with allocation rounded to row precision, warehouse and batch from location, then rebuild serial text.

**Evidence** [packed_item.py L701–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L701-L709) `update_packed_item_with_pick_list_info`

---

<a id="e-stk-rcpt-dlv-172"></a>

### E-STK-RCPT-DLV-172 · Pick serial selection

`defaulting` · trigger `called-by:update_packed_item_with_pick_list_info` · applies to Packed Item · confidence high

Retain existing serials up to integer packed quantity. When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered. Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines. A negative integer quantity slices from the end, so the output omits that many trailing serials.

**Conditions**

- When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered.
- Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines.

**Steps**

1. Retain existing serials up to integer packed quantity.
2. When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered.
3. Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines.
4. A negative integer quantity slices from the end, so the output omits that many trailing serials.

**Edge cases**

- When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered.
- Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines.
- A negative integer quantity slices from the end, so the output omits that many trailing serials.

**Evidence** [packed_item.py L712–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L712-L727) `get_packed_serial_nos`; [pick_list.py L2151–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2151-L2161) `get_pending_serial_nos`

---

<a id="e-stk-rcpt-dlv-173"></a>

### E-STK-RCPT-DLV-173 · Delivered serials

`integration` · trigger `called-by:get_packed_serial_nos` · applies to Packed Item · confidence high

Join packed rows by parent, type and detail to submitted Delivery Note and stock-updating Sales Invoice rows on this pick list and order detail. Group by order detail, component, warehouse, batch and serial text. Return lowercase serial set for matching location treating missing batch as blank.

**Conditions**

- Return lowercase serial set for matching location treating missing batch as blank.

**Steps**

1. Join packed rows by parent, type and detail to submitted Delivery Note and stock-updating Sales Invoice rows on this pick list and order detail.
2. Group by order detail, component, warehouse, batch and serial text.
3. Return lowercase serial set for matching location treating missing batch as blank.

**Edge cases**

- Return lowercase serial set for matching location treating missing batch as blank.

**Evidence** [packed_item.py L730–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L730-L736) `get_delivered_component_serial_nos`; [pick_list.py L2598–2607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2607) `get_delivered_bundle_component_qty`; [pick_list.py L2610–2651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2610-L2651) `get_delivered_packed_items`

---

<a id="e-stk-rcpt-dlv-174"></a>

### E-STK-RCPT-DLV-174 · Component pricing

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence medium

Keep truthy rate. Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent. Prefer price list result then item valuation then zero.

**Conditions**

- Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent.

**Steps**

1. Keep truthy rate.
2. Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent.
3. Prefer price list result then item valuation then zero.

**Edge cases**

- Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent.
- Prefer price list result then item valuation then zero.

**Open questions**

- Which price-list record wins competing external pricing rules?

**Evidence** [packed_item.py L739–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L739-L761) `update_packed_item_price_data`

**Tests cited** `TestPackedItem.test_bundle_item_cumulative_price`

---

<a id="e-stk-rcpt-dlv-175"></a>

### E-STK-RCPT-DLV-175 · Bundle unit rate

`calculation` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Accumulate component rate times packed quantity divided by parent transaction quantity for each parent code and detail separately. Use transaction units even when stock units differ.

**Conditions**

- Accumulate component rate times packed quantity divided by parent transaction quantity for each parent code and detail separately.
- Use transaction units even when stock units differ.

**Steps**

1. Accumulate component rate times packed quantity divided by parent transaction quantity for each parent code and detail separately.
2. Use transaction units even when stock units differ.

**Formula**

rate = sum of component rate × packed qty / parent qty

**Evidence** [packed_item.py L775–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L775-L788) `update_product_bundle_rate`

**Tests cited** `TestPackedItem.test_bundle_rate_from_components_is_per_row_uom`

---

<a id="e-stk-rcpt-dlv-176"></a>

### E-STK-RCPT-DLV-176 · Commit bundle price

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount. Recalculate taxes and totals then words once if any changed.

**Conditions**

- For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount.
- Recalculate taxes and totals then words once if any changed.

**Steps**

1. For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount.
2. Recalculate taxes and totals then words once if any changed.

**Edge cases**

- For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount.

**Formula**

amount = `bundle_rate` × qty

**Evidence** [packed_item.py L791–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L791-L805) `set_product_bundle_rate_amount`

**Tests cited** `TestPackedItem.test_bundle_item_cumulative_price`, `TestPackedItem.test_zero_qty_bundle_row_keeps_its_rate`

---

<a id="e-stk-rcpt-dlv-177"></a>

### E-STK-RCPT-DLV-177 · Expand bundle request

`integration` · trigger `api:erpnext.stock.doctype.packed_item.packed_item.get_items_from_product_bundle` · applies to Packed Item · confidence medium

Parse JSON context and fetch enabled components. For each overwrite code and quantity from requested quantity times component quantity times conversion to stock. Force exchange rate one and default currency. Return item detail results in component order.

**Conditions**

- For each overwrite code and quantity from requested quantity times component quantity times conversion to stock.

**Steps**

1. Parse JSON context and fetch enabled components.
2. For each overwrite code and quantity from requested quantity times component quantity times conversion to stock.
3. Force exchange rate one and default currency.
4. Return item detail results in component order.

**Open questions**

- Which additional fields are populated by the shared item detail service?

**Evidence** [packed_item.py L813–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L813-L829) `get_items_from_product_bundle`

**Tests cited** `TestPackedItem.test_get_items_from_product_bundle_converts_component_uom`

---

<a id="e-stk-rcpt-dlv-178"></a>

### E-STK-RCPT-DLV-178 · Delivered component quantity

`calculation` · trigger `called-by:get_delivered_qty_of_packed_items` · applies to Packed Item · confidence high

Join requested packed names to Sales Order Item by parent detail. Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero. Return by packed name.

**Conditions**

- Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero.

**Steps**

1. Join requested packed names to Sales Order Item by parent detail.
2. Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero.
3. Return by packed name.

**Edge cases**

- Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero.

**Formula**

`delivered_qty` × `conversion_factor` × qty / (`stock_qty` or one)

**Evidence** [packed_item.py L832–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L832-L855) `get_delivered_qty_of_packed_items`

---

<a id="e-stk-rcpt-dlv-179"></a>

### E-STK-RCPT-DLV-179 · Order delivery basis

`calculation` · trigger `called-by:DeliveryNote.__init__` · applies to Delivery Note · confidence high

Configure `delivered_qty` by `so_detail` against order quantity, combining delivery rows and stock-updating invoice rows in stock units then converting at order factor. Track `per_delivered` and `delivery_status` via `against_sales_order` with delivery overflow checks.

**Conditions**

- Track `per_delivered` and `delivery_status` via `against_sales_order` with delivery overflow checks.

**Steps**

1. Configure `delivered_qty` by `so_detail` against order quantity, combining delivery rows and stock-updating invoice rows in stock units then converting at order factor.
2. Track `per_delivered` and `delivery_status` via `against_sales_order` with delivery overflow checks.

**Formula**

source stock units = qty × `conversion_factor`

**Evidence** [delivery_note.py L167–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L167-L189) `DeliveryNote.__init__`

**Tests cited** `TestDeliveryNote.test_delivery_note_qty`

---

<a id="e-stk-rcpt-dlv-180"></a>

### E-STK-RCPT-DLV-180 · Invoice and pick progress

`calculation` · trigger `called-by:DeliveryNote.__init__` · applies to Delivery Note · confidence high

Use `si_detail` to apply delivery quantity against invoice quantity without overflow allowance. Use `pick_list_item` to combine stock quantities from notes and stock-updating invoices against `picked_qty` and track pick delivery percentage and status via `against_pick_list`.

**Conditions**

- Use `si_detail` to apply delivery quantity against invoice quantity without overflow allowance.

**Steps**

1. Use `si_detail` to apply delivery quantity against invoice quantity without overflow allowance.
2. Use `pick_list_item` to combine stock quantities from notes and stock-updating invoices against `picked_qty` and track pick delivery percentage and status via `against_pick_list`.

**Evidence** [delivery_note.py L190–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L190-L220) `DeliveryNote.__init__`

---

<a id="e-stk-rcpt-dlv-181"></a>

### E-STK-RCPT-DLV-181 · Order returns

`calculation` · trigger `called-by:DeliveryNote.on_cancel` · applies to Delivery Note · confidence high

On submit or cancellation only for integer return flag and once per object, mark `return_updaters_added`. Accumulate negated quantity times conversion factor from return notes and stock-updating return invoices by `so_detail` converted to order units.

**Conditions**

- On submit or cancellation only for integer return flag and once per object, mark `return_updaters_added`.

**Steps**

1. On submit or cancellation only for integer return flag and once per object, mark `return_updaters_added`.
2. Accumulate negated quantity times conversion factor from return notes and stock-updating return invoices by `so_detail` converted to order units.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.on_cancel`, `DeliveryNote.on_submit`.

**Formula**

`returned_qty` contribution = negative qty × `conversion_factor`

**Evidence** [delivery_note.py L222–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L222-L246) `DeliveryNote.update_status_updater_args`

**Tests cited** `TestDeliveryNote.test_returned_qty_in_return_dn`

---

<a id="e-stk-rcpt-dlv-182"></a>

### E-STK-RCPT-DLV-182 · Original returns

`calculation` · trigger `called-by:DeliveryNote.on_cancel` · applies to Delivery Note · confidence high

On submission or cancellation of a return, only when its return updaters have not already been added, join `dn_detail` to original delivery and track `per_returned` via `return_against`. Compare negative converted quantity with stock quantity, requesting target rounding when enabled.

**Conditions**

- On submission or cancellation of a return, only when its return updaters have not already been added, join `dn_detail` to original delivery and track `per_returned` via `return_against`.
- Compare negative converted quantity with stock quantity, requesting target rounding when enabled.

**Steps**

1. On submission or cancellation of a return, only when its return updaters have not already been added, join `dn_detail` to original delivery and track `per_returned` via `return_against`.
2. Compare negative converted quantity with stock quantity, requesting target rounding when enabled.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_sales` requests target precision. The schema defaults `allow_to_edit_stock_uom_qty_for_sales` to disabled.

**Edge cases**

- Compare negative converted quantity with stock quantity, requesting target rounding when enabled.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.on_cancel`, `DeliveryNote.on_submit`.

**Formula**

`returned_qty` contribution = negative qty × `conversion_factor`

**Evidence** [delivery_note.py L222–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L222-L229) `DeliveryNote.update_status_updater_args`; [delivery_note.py L247–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L247-L262) `DeliveryNote.update_status_updater_args`; [stock_settings.json L382–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L382-L388) `<module>`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_rounded_stock_qty`

---

<a id="e-stk-rcpt-dlv-183"></a>

### E-STK-RCPT-DLV-183 · Packing availability

`defaulting` · trigger `onload` · applies to Delivery Note · confidence high

After inherited load, expose `has_unpacked_items` only on drafts. Look up enabled bundle names by main item codes. Return true for any main or packed row outside those names with numeric packed quantity below quantity, otherwise false.

**Conditions**

- After inherited load, expose `has_unpacked_items` only on drafts.
- Return true for any main or packed row outside those names with numeric packed quantity below quantity, otherwise false.

**Steps**

1. After inherited load, expose `has_unpacked_items` only on drafts.
2. Look up enabled bundle names by main item codes.
3. Return true for any main or packed row outside those names with numeric packed quantity below quantity, otherwise false.

**Edge cases**

- Return true for any main or packed row outside those names with numeric packed quantity below quantity, otherwise false.

**Evidence** [delivery_note.py L264–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L264-L268) `DeliveryNote.onload`; [delivery_note.py L712–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L712-L719) `DeliveryNote.has_unpacked_items`; [delivery_note.py L721–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L721-L727) `DeliveryNote.get_product_bundle_list`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-184"></a>

### E-STK-RCPT-DLV-184 · Suppress print values

`defaulting` · trigger `before_print` · applies to Delivery Note · confidence high

When `print_without_amount` is enabled hide header grand and rounded totals, words, currency, total and taxes plus row rate, amount, discount amount and percentage and price list rate. Otherwise remove those print overrides before inherited processing.

**Conditions**

- When `print_without_amount` is enabled hide header grand and rounded totals, words, currency, total and taxes plus row rate, amount, discount amount and percentage and price list rate.
- Otherwise remove those print overrides before inherited processing.

**Steps**

1. When `print_without_amount` is enabled hide header grand and rounded totals, words, currency, total and taxes plus row rate, amount, discount amount and percentage and price list rate.
2. Otherwise remove those print overrides before inherited processing.

**Edge cases**

- Otherwise remove those print overrides before inherited processing.

**Evidence** [delivery_note.py L270–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L270-L288) `DeliveryNote.before_print`; [delivery_note.py L271–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L271-L276) `DeliveryNote.before_print.toggle_print_hide`

---

<a id="e-stk-rcpt-dlv-185"></a>

### E-STK-RCPT-DLV-185 · Direct stock lookup

`defaulting` · trigger `called-by:DeliveryNote.set_actual_qty` · applies to Delivery Note · confidence high

For items with code and warehouse use the first matching Bin actual quantity as a number or zero. Leave incomplete rows alone.

**Conditions**

- For items with code and warehouse use the first matching Bin actual quantity as a number or zero.

**Steps**

1. For items with code and warehouse use the first matching Bin actual quantity as a number or zero.
2. Leave incomplete rows alone.

**Edge cases**

- For items with code and warehouse use the first matching Bin actual quantity as a number or zero.

**Evidence** [delivery_note.py L290–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L290-L298) `DeliveryNote.set_actual_qty`

---

<a id="e-stk-rcpt-dlv-186"></a>

### E-STK-RCPT-DLV-186 · Amendment trip

`state` · trigger `before_insert` · applies to Delivery Note · confidence high

Before inserting an amendment clear the trip reference. Ordinary inserts retain the supplied value.

**Conditions**

- Before inserting an amendment clear the trip reference.

**Steps**

1. Before inserting an amendment clear the trip reference.
2. Ordinary inserts retain the supplied value.

**Evidence** [delivery_note.py L310–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L310-L312) `DeliveryNote.before_insert`

**Tests cited** `TestDeliveryNote.test_trip_and_transport_details_are_not_copied`

---

<a id="e-stk-rcpt-dlv-187"></a>

### E-STK-RCPT-DLV-187 · Order requirement

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Skip returns. When Selling Settings `so_required` equals Yes require `against_sales_order` on every item.

**Conditions**

- Skip returns.
- When Selling Settings `so_required` equals Yes require `against_sales_order` on every item.

**Settings**

- Selling Settings `so_required` activates the order requirement. The schema declares no explicit default for `so_required`.

**Refused when**

- The first missing order identifies the item requiring it.

**Edge cases**

- Skip returns.

**Evidence** [delivery_note.py L300–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L300-L308) `DeliveryNote.so_required`; [selling_settings.json L109–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L109-L114) `<module>`

**Tests cited** `TestDeliveryNote.test_return_allowed_when_sales_order_required`

---

<a id="e-stk-rcpt-dlv-188"></a>

### E-STK-RCPT-DLV-188 · Delivery checks

`automation` · trigger `validate` · applies to Delivery Note · confidence medium

Check posting time and restore return destinations before inherited validation. Check paired references, compute status, enforce order and project rules, check held or closed orders and warehouses. Check whole stock and transaction quantities in their respective units. Compare references, verify pick rows, copy picking bundles, rebuild packing, check putaway and refresh stock.

**Conditions**

- Check posting time and restore return destinations before inherited validation.

**Steps**

1. Check posting time and restore return destinations before inherited validation.
2. Check paired references, compute status, enforce order and project rules, check held or closed orders and warehouses.
3. Check whole stock and transaction quantities in their respective units.
4. Compare references, verify pick rows, copy picking bundles, rebuild packing, check putaway and refresh stock.

**Open questions**

- Which additional constraints do inherited selling, reservation and capacity handlers impose?

**Evidence** [delivery_note.py L314–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L314-L331) `DeliveryNote.validate`

---

<a id="e-stk-rcpt-dlv-189"></a>

### E-STK-RCPT-DLV-189 · Default warehouses

`defaulting` · trigger `validate` · applies to Delivery Note · confidence high

Default missing installation status to Not Installed and check reservations. For changed nonempty saved warehouse defaults propagate to saved rows only when none of those row values changed, then recheck write access. Include packed rows only for source and skip supplier-delivered rows for source assignment. Clear a default when main rows have multiple values, ignoring supplier deliveries for source.

**Conditions**

- For changed nonempty saved warehouse defaults propagate to saved rows only when none of those row values changed, then recheck write access.
- Include packed rows only for source and skip supplier-delivered rows for source assignment.
- Clear a default when main rows have multiple values, ignoring supplier deliveries for source.

**Steps**

1. Default missing installation status to Not Installed and check reservations.
2. For changed nonempty saved warehouse defaults propagate to saved rows only when none of those row values changed, then recheck write access.
3. Include packed rows only for source and skip supplier-delivered rows for source assignment.
4. Clear a default when main rows have multiple values, ignoring supplier deliveries for source.

**Refused when**

- Failed write access after propagation denies the change.

**Edge cases**

- Default missing installation status to Not Installed and check reservations.
- Include packed rows only for source and skip supplier-delivered rows for source assignment.

**Evidence** [delivery_note.py L333–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L333-L338) `DeliveryNote.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-stk-rcpt-dlv-190"></a>

### E-STK-RCPT-DLV-190 · Internal return destination

`defaulting` · trigger `validate` · applies to Delivery Note · confidence high

For internal customer returns with original document and at least one `dn_detail` fetch targets by those row names. Skip missing targets. Fill empty row targets from originals and preserve equal ones.

**Conditions**

- For internal customer returns with original document and at least one `dn_detail` fetch targets by those row names.
- Skip missing targets.

**Steps**

1. For internal customer returns with original document and at least one `dn_detail` fetch targets by those row names.
2. Skip missing targets.
3. Fill empty row targets from originals and preserve equal ones.

**Refused when**

- A conflicting destination identifies row, original and required warehouse.

**Edge cases**

- Skip missing targets.
- Fill empty row targets from originals and preserve equal ones.

**Evidence** [delivery_note.py L340–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L340-L366) `DeliveryNote.set_internal_return_target_warehouse`

**Tests cited** `TestDeliveryNote.test_internal_return_keeps_target_warehouse`

---

<a id="e-stk-rcpt-dlv-191"></a>

### E-STK-RCPT-DLV-191 · Prior sales documents

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Configure equality checks against referenced Sales Order and Sales Invoice for customer, company, project and currency. Allow repeated child links but compare code, unit and conversion factor on `so_detail` and `si_detail`. Only populated source values participate. Returns skip unit and conversion comparisons.

**Conditions**

- Configure equality checks against referenced Sales Order and Sales Invoice for customer, company, project and currency.
- Only populated source values participate.
- Returns skip unit and conversion comparisons.

**Refused when**

- A failed comparison requires matching the prior transaction.
- If a referenced record cannot be found, the comparison stops and identifies the invalid document type and name.

**Edge cases**

- Returns skip unit and conversion comparisons.

**Evidence** [delivery_note.py L368–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L368-L402) `DeliveryNote.validate_with_previous_doc`; [transaction_base.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L110) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L149-L155) `TransactionBase.compare_prev_doc_values`

**Tests cited** `TestDeliveryNote.test_sales_order_reference_validation`

---

<a id="e-stk-rcpt-dlv-192"></a>

### E-STK-RCPT-DLV-192 · Rate comparison

`validation` · trigger `validate` · applies to Delivery Note · confidence high

When Selling Settings `maintain_same_sales_rate` is enabled, compare rates against the linked order and invoice details unless this is a return or internal transfer. Apply the thresholds and permissions in [E-STK-RCPT-DLV-948](/kb/rules/e-stk-rcpt-dlv-8/#e-stk-rcpt-dlv-948).

**Conditions**

- When Selling Settings `maintain_same_sales_rate` is enabled, compare rates against the linked order and invoice details unless this is a return or internal transfer.

**Settings**

- Selling Settings `maintain_same_sales_rate` requests price checks. The schema defaults `maintain_same_sales_rate` to disabled.

**Evidence** [delivery_note.py L404–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L404-L413) `DeliveryNote.validate_with_previous_doc`; [transaction_base.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L174) `TransactionBase.validate_rate_with_reference_doc`; [selling_settings.json L130–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L130-L137) `<module>`

**Tests cited** `TestDeliveryNote.test_maintain_same_rate_for_inter_company_customer`

---

<a id="e-stk-rcpt-dlv-193"></a>

### E-STK-RCPT-DLV-193 · Paired links

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Check `against_sales_order` with `so_detail` on all notes then `against_sales_invoice` with `si_detail` except returns. When exactly one side exists collect the missing field label unless empty or placeholder. Aggregate by reference type.

**Conditions**

- Check `against_sales_order` with `so_detail` on all notes then `against_sales_invoice` with `si_detail` except returns.
- When exactly one side exists collect the missing field label unless empty or placeholder.

**Refused when**

- Any collected gaps reject with row and missing label for each.

**Edge cases**

- When exactly one side exists collect the missing field label unless empty or placeholder.

**Evidence** [delivery_note.py L415–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L415-L417) `DeliveryNote.validate_references`; [delivery_note.py L419–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L419-L422) `DeliveryNote.validate_sales_order_references`; [delivery_note.py L424–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L424-L430) `DeliveryNote.validate_sales_invoice_references`; [delivery_note.py L432–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L432-L449) `DeliveryNote._validate_dependent_item_fields`

**Tests cited** `TestDeliveryNote.test_sales_order_reference_validation`

---

<a id="e-stk-rcpt-dlv-194"></a>

### E-STK-RCPT-DLV-194 · Customer project

`validation` · trigger `validate` · applies to Delivery Note · confidence high

When both fields exist require a Project of that name assigned to this customer or having blank or null customer.

**Conditions**

- When both fields exist require a Project of that name assigned to this customer or having blank or null customer.

**Refused when**

- Absent or differently assigned project reports the mismatch.

**Edge cases**

- When both fields exist require a Project of that name assigned to this customer or having blank or null customer.

**Evidence** [delivery_note.py L451–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L451-L463) `DeliveryNote.validate_proj_cust`

---

<a id="e-stk-rcpt-dlv-195"></a>

### E-STK-RCPT-DLV-195 · Stock warehouse

`validation` · trigger `validate` · applies to Delivery Note · confidence high

After inherited checks require warehouse on every expanded item whose cached stock flag equals one.

**Conditions**

- After inherited checks require warehouse on every expanded item whose cached stock flag equals one.

**Refused when**

- An empty warehouse identifies the stock item requiring it.

**Evidence** [delivery_note.py L465–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L465-L470) `DeliveryNote.validate_warehouse`

---

<a id="e-stk-rcpt-dlv-196"></a>

### E-STK-RCPT-DLV-196 · Current inventory

`defaulting` · trigger `validate` · applies to Delivery Note · confidence high

Only for populated actions other than `update_after_submit` group main and packed codes by warehouse and query bins per group. Set main actual quantity to bin value or null. Set packed actual and projected numerically only for found bins. Empty groups do nothing.

**Conditions**

- Only for populated actions other than `update_after_submit` group main and packed codes by warehouse and query bins per group.
- Set packed actual and projected numerically only for found bins.

**Steps**

1. Only for populated actions other than `update_after_submit` group main and packed codes by warehouse and query bins per group.
2. Set main actual quantity to bin value or null.
3. Set packed actual and projected numerically only for found bins.
4. Empty groups do nothing.

**Edge cases**

- Set main actual quantity to bin value or null.
- Empty groups do nothing.

**Evidence** [delivery_note.py L472–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L472-L500) `DeliveryNote.update_current_stock`

**Tests cited** `TestDeliveryNote.test_bin_details_of_packed_item`

---

<a id="e-stk-rcpt-dlv-197"></a>

### E-STK-RCPT-DLV-197 · Submission controls

`automation` · trigger `on_submit` · applies to Delivery Note · confidence high

Check packing then cached Authorization Control against type, company and base grand total. Configure returns and update prior documents, pick status and billing before checking customer credit for nonreturns or creating requested return credit.

**Conditions**

- Configure returns and update prior documents, pick status and billing before checking customer credit for nonreturns or creating requested return credit.

**Steps**

1. Check packing then cached Authorization Control against type, company and base grand total.
2. Configure returns and update prior documents, pick status and billing before checking customer credit for nonreturns or creating requested return credit.

**Evidence** [delivery_note.py L502–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L502-L519) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-198"></a>

### E-STK-RCPT-DLV-198 · Delivery posting order

`posting` · trigger `on_submit` · applies to Delivery Note · confidence medium

For each nonempty main then packed table build return and legacy bundles. Check standalone serial customer, create packed bundles and update reservations before stock posting. Check produced serial reservations before general entries, future repost and project consumption refresh.

**Conditions**

- For each nonempty main then packed table build return and legacy bundles.
- Check standalone serial customer, create packed bundles and update reservations before stock posting.
- Check produced serial reservations before general entries, future repost and project consumption refresh.

**Steps**

1. For each nonempty main then packed table build return and legacy bundles.
2. Check standalone serial customer, create packed bundles and update reservations before stock posting.
3. Check produced serial reservations before general entries, future repost and project consumption refresh.

**Open questions**

- How do shared stock and selling controllers allocate valuation differences and negative stock?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receiving warehouse for transfers | Issuing warehouse | Stock movement including packed components | Reverse on cancellation |

**Evidence** [delivery_note.py L521–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L521-L539) `DeliveryNote.on_submit`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_delivery_restricted_to_reserved_produced_serial_nos`

---

<a id="e-stk-rcpt-dlv-199"></a>

### E-STK-RCPT-DLV-199 · Packing equality

`validation` · trigger `on_submit` · applies to Delivery Note · confidence high

Only with a submitted slip check main and component rows excluding enabled bundle names selected by main codes. Zero packed quantity passes, but any nonzero numeric packed quantity must equal quantity.

**Conditions**

- Only with a submitted slip check main and component rows excluding enabled bundle names selected by main codes.
- Zero packed quantity passes, but any nonzero numeric packed quantity must equal quantity.

**Refused when**

- Mismatch identifies the row and requires complete packing.

**Edge cases**

- Zero packed quantity passes, but any nonzero numeric packed quantity must equal quantity.

**Evidence** [delivery_note.py L609–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L609-L624) `DeliveryNote.validate_packed_qty`; [delivery_note.py L721–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L721-L727) `DeliveryNote.get_product_bundle_list`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-200"></a>

### E-STK-RCPT-DLV-200 · Credit exposure

`calculation` · trigger `on_submit` · applies to Delivery Note · confidence high

Skip exactly 100 percent billed. Resolve company-specific customer limit then group then company on falsy limits, combining bypass flags from read rows. With order bypass require a check for any row without invoice and add proportional base gross exposure only on drafts, or entire gross if net total is zero and a check applies. Without bypass require at least one row with neither invoice nor order and add nothing. For a qualifying draft row the extra exposure is its base net amount divided by the base net total times the base grand total.

**Conditions**

- Skip exactly 100 percent billed.
- With order bypass require a check for any row without invoice and add proportional base gross exposure only on drafts, or entire gross if net total is zero and a check applies.
- Without bypass require at least one row with neither invoice nor order and add nothing.
- For a qualifying draft row the extra exposure is its base net amount divided by the base net total times the base grand total.

**Steps**

1. Skip exactly 100 percent billed.
2. Resolve company-specific customer limit then group then company on falsy limits, combining bypass flags from read rows.
3. With order bypass require a check for any row without invoice and add proportional base gross exposure only on drafts, or entire gross if net total is zero and a check applies.
4. Without bypass require at least one row with neither invoice nor order and add nothing.
5. For a qualifying draft row the extra exposure is its base net amount divided by the base net total times the base grand total.

**Settings**

- Customer Credit Limit `bypass_credit_limit_check` moves order exposure checks to delivery. The schema defaults `bypass_credit_limit_check` to disabled.

**Edge cases**

- Skip exactly 100 percent billed.
- With order bypass require a check for any row without invoice and add proportional base gross exposure only on drafts, or entire gross if net total is zero and a check applies.

**Formula**

`extra_amount` for nonzero draft net = sum of `base_net_amount` / `base_net_total` × `base_grand_total` for qualifying bypass rows

**Evidence** [delivery_note.py L573–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L573-L607) `DeliveryNote.check_credit_limit`; [customer.py L1068–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1068-L1069) `is_sales_order_credit_check_bypassed`; [customer.py L1072–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1072-L1101) `get_credit_limit_settings`; [customer_credit_limit.json L43–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.json#L43-L50) `<module>`

**Tests cited** `TestDeliveryNote.test_credit_limit_with_sales_order_bypass`

---

<a id="e-stk-rcpt-dlv-201"></a>

### E-STK-RCPT-DLV-201 · Credit override

`permission` · trigger `on_submit` · applies to Delivery Note · confidence high

Skip absent limit. Compute customer outstanding including only the delivered but unbilled share of open orders when bypassed, add only positive extra and round at company currency credit-limit precision. Only a positive limit strictly exceeded requires the configured controller role to proceed.

**Conditions**

- Skip absent limit.
- Compute customer outstanding including only the delivered but unbilled share of open orders when bypassed, add only positive extra and round at company currency credit-limit precision.
- Only a positive limit strictly exceeded requires the configured controller role to proceed.

**Settings**

- Accounts Settings `credit_controller` authorizes excess. The schema declares no explicit default for `credit_controller`.

**Refused when**

- Without override or controller users direct the user to an administrator.
- Otherwise unauthorized excess lists controllers and offers email only with customer email rights.

**Edge cases**

- Skip absent limit.

**Evidence** [delivery_note.py L604–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L604-L607) `DeliveryNote.check_credit_limit`; [customer.py L715–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L776) `check_credit_limit`; [customer.py L1022–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1061) `get_sales_order_outstanding`; [accounts_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L132-L138) `<module>`

**Tests cited** `TestDeliveryNote.test_credit_limit_with_sales_order_bypass`, `TestDeliveryNote.test_customer_outstanding_uses_delivery_base_net_amount`

---

<a id="e-stk-rcpt-dlv-202"></a>

### E-STK-RCPT-DLV-202 · Automatic credit

`state` · trigger `on_submit` · applies to Delivery Note · confidence high

On requested return credit skip creation if all creditable quantities vanish. Otherwise map invoice, mark return, cap rows, save and submit and show a link.

**Conditions**

- On requested return credit skip creation if all creditable quantities vanish.
- Otherwise map invoice, mark return, cap rows, save and submit and show a link.

**Steps**

1. On requested return credit skip creation if all creditable quantities vanish.
2. Otherwise map invoice, mark return, cap rows, save and submit and show a link.

**Refused when**

- No invoiced returns give a notice only.
- Successful creation reports the credit link.
- Any creation failure requests retry without automatic credit.

**Edge cases**

- On requested return credit skip creation if all creditable quantities vanish.
- Otherwise map invoice, mark return, cap rows, save and submit and show a link.

**Evidence** [delivery_note.py L689–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L689-L710) `DeliveryNote.make_return_invoice`

**Tests cited** `TestDeliveryNote.test_credit_note_from_return_covers_only_billed_qty`

---

<a id="e-stk-rcpt-dlv-203"></a>

### E-STK-RCPT-DLV-203 · Delivery reversal

`state` · trigger `on_cancel` · applies to Delivery Note · confidence high

After inherited cancellation check order holds and downstream submissions. Configure returns, refresh prior quantities, billing and reservations before stock reversal. Cancel slips, refresh picks, undo accounting, repost future entries and refresh project consumption. Ignore general and stock entries, valuation reposts, serial bundles and inspections for linkage and delete auto-created batches.

**Conditions**

- After inherited cancellation check order holds and downstream submissions.
- Configure returns, refresh prior quantities, billing and reservations before stock reversal.
- Ignore general and stock entries, valuation reposts, serial bundles and inspections for linkage and delete auto-created batches.

**Steps**

1. After inherited cancellation check order holds and downstream submissions.
2. Configure returns, refresh prior quantities, billing and reservations before stock reversal.
3. Cancel slips, refresh picks, undo accounting, repost future entries and refresh project consumption.
4. Ignore general and stock entries, valuation reposts, serial bundles and inspections for linkage and delete auto-created batches.

**Evidence** [delivery_note.py L541–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L541-L571) `DeliveryNote.on_cancel`

**Tests cited** `TestDeliveryNote.test_cancel_reverses_a_qty_posted_below_ledger_precision`

---

<a id="e-stk-rcpt-dlv-204"></a>

### E-STK-RCPT-DLV-204 · Downstream locks

`validation` · trigger `on_cancel` · applies to Delivery Note · confidence high

Search submitted invoice parents by child `delivery_note` then submitted installation parents by child `prevdoc_docname`. Use first match without ordering.

**Conditions**

- Use first match without ordering.

**Refused when**

- A submitted invoice blocks cancellation by name.
- A submitted installation blocks cancellation by name.

**Evidence** [delivery_note.py L626–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L626-L643) `DeliveryNote.check_next_docstatus`

---

<a id="e-stk-rcpt-dlv-205"></a>

### E-STK-RCPT-DLV-205 · Cascade slips

`state` · trigger `on_cancel` · applies to Delivery Note · confidence high

Cancel every submitted slip for this note after setting `cancelled_by_delivery_note`. Do nothing without matches.

**Conditions**

- Cancel every submitted slip for this note after setting `cancelled_by_delivery_note`.
- Do nothing without matches.

**Steps**

1. Cancel every submitted slip for this note after setting `cancelled_by_delivery_note`.
2. Do nothing without matches.

**Refused when**

- Successful cancellation displays a notice.

**Evidence** [delivery_note.py L645–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L645-L660) `DeliveryNote.cancel_packing_slips`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-206"></a>

### E-STK-RCPT-DLV-206 · Delivery status

`state` · trigger `called-by:update_delivery_note_status` · applies to Delivery Note · confidence high

For new amendments use Draft and otherwise skip new records. For saved records use requested status if truthy before evaluating in priority order. Preserve Closed unless cancelled, then prefer Cancelled. For submitted notes choose Return for zero billed returns, Return Issued for exactly 100 percent returned, Completed for exactly 100 billed, Partially Billed strictly between zero and 100 or To Bill at zero. Default to Draft. Persist changes on explicit update with a label comment except cancellation, notify and clear notifications.

**Conditions**

- For new amendments use Draft and otherwise skip new records.
- For saved records use requested status if truthy before evaluating in priority order.
- Preserve Closed unless cancelled, then prefer Cancelled.
- For submitted notes choose Return for zero billed returns, Return Issued for exactly 100 percent returned, Completed for exactly 100 billed, Partially Billed strictly between zero and 100 or To Bill at zero.
- Persist changes on explicit update with a label comment except cancellation, notify and clear notifications.

**Steps**

1. For new amendments use Draft and otherwise skip new records.
2. For saved records use requested status if truthy before evaluating in priority order.
3. Preserve Closed unless cancelled, then prefer Cancelled.
4. For submitted notes choose Return for zero billed returns, Return Issued for exactly 100 percent returned, Completed for exactly 100 billed, Partially Billed strictly between zero and 100 or To Bill at zero.
5. Default to Draft.
6. Persist changes on explicit update with a label comment except cancellation, notify and clear notifications.

**Edge cases**

- For new amendments use Draft and otherwise skip new records.
- For submitted notes choose Return for zero billed returns, Return Issued for exactly 100 percent returned, Completed for exactly 100 billed, Partially Billed strictly between zero and 100 or To Bill at zero.

**Evidence** [delivery_note.py L662–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L662-L665) `DeliveryNote.update_status`; [status_updater.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L110-L119) `<module>`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [status_updater.py L236–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L236-L281) `StatusUpdater.get_status`

**Tests cited** `TestDeliveryNote.test_closed_delivery_note`, `TestDeliveryNote.test_dn_is_completed_when_unbilled_item_is_returned`

---

<a id="e-stk-rcpt-dlv-207"></a>

### E-STK-RCPT-DLV-207 · Refresh billing

`state` · trigger `called-by:DeliveryNote.on_cancel` · applies to Delivery Note · confidence high

Include current and linked original for returns. Write full amount for invoice-only rows and redistribute every order-linked row adding affected parents. Recompute distinct percentages reusing lazy other documents and protecting original timestamp. Refresh further returns excluding handled notes and reload current note.

**Conditions**

- Include current and linked original for returns.
- Write full amount for invoice-only rows and redistribute every order-linked row adding affected parents.

**Steps**

1. Include current and linked original for returns.
2. Write full amount for invoice-only rows and redistribute every order-linked row adding affected parents.
3. Recompute distinct percentages reusing lazy other documents and protecting original timestamp.
4. Refresh further returns excluding handled notes and reload current note.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.on_cancel`, `DeliveryNote.on_submit`.

**Evidence** [delivery_note.py L667–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L667-L687) `DeliveryNote.update_billing_status`

**Tests cited** `TestDeliveryNote.test_dn_billing_status_case1`, `TestDeliveryNote.test_dn_billing_status_case2`, `TestDeliveryNote.test_delivery_note_per_billed_after_return`

---

<a id="e-stk-rcpt-dlv-208"></a>

### E-STK-RCPT-DLV-208 · Draft credit reservation

`calculation` · trigger `called-by:DeliveryNote.make_return_invoice` · applies to Delivery Note · confidence high

Parse string targets. Sum absolute negative target quantities times factor or one by nonblank `dn_detail` and reserve them during credit computation. Divide each resulting stock allowance or zero by return factor or one and round to row quantity precision.

**Steps**

1. Parse string targets.
2. Sum absolute negative target quantities times factor or one by nonblank `dn_detail` and reserve them during credit computation.
3. Divide each resulting stock allowance or zero by return factor or one and round to row quantity precision.

**Edge cases**

- Sum absolute negative target quantities times factor or one by nonblank `dn_detail` and reserve them during credit computation.
- Divide each resulting stock allowance or zero by return factor or one and round to row quantity precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.make_return_invoice`, `make_sales_invoice`.

**Formula**

row allowance = rounded stock allowance / effective `conversion_factor`

**Evidence** [delivery_note.py L730–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L730-L735) `get_creditable_qty`; [delivery_note.py L738–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L738-L749) `get_creditable_stock_qty`

**Tests cited** `TestDeliveryNote.test_credit_note_for_a_return_in_another_unit`, `TestDeliveryNote.test_returns_share_invoiced_qty_on_one_credit_note`

---

<a id="e-stk-rcpt-dlv-209"></a>

### E-STK-RCPT-DLV-209 · Credit inventory

`integration` · trigger `called-by:get_creditable_stock_qty` · applies to Delivery Note · confidence high

Deduplicate originals and read delivery item names, parents, codes and indices by parent in index order. Without matching original item rows return empty. Load billed stock, consume earlier credits and read settlement and already credited quantities once.

**Conditions**

- Without matching original item rows return empty.

**Steps**

1. Deduplicate originals and read delivery item names, parents, codes and indices by parent in index order.
2. Without matching original item rows return empty.
3. Load billed stock, consume earlier credits and read settlement and already credited quantities once.

**Edge cases**

- Without matching original item rows return empty.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_stock_qty`, `validate_credit_of_returns`.

**Evidence** [delivery_note.py L752–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L768) `get_creditable_quantities`

**Tests cited** `TestDeliveryNote.test_credit_validation_batches_returns`

---

<a id="e-stk-rcpt-dlv-210"></a>

### E-STK-RCPT-DLV-210 · Reserve draft demand

`calculation` · trigger `called-by:get_creditable_stock_qty` · applies to Delivery Note · confidence high

When draft allocations exist fetch those named rows on return notes against these originals in index order. Consume from explicit original or all original rows of matching code across selected deliveries. Add entire mapped amount to prior credited stock for that row.

**Conditions**

- When draft allocations exist fetch those named rows on return notes against these originals in index order.
- Add entire mapped amount to prior credited stock for that row.

**Steps**

1. When draft allocations exist fetch those named rows on return notes against these originals in index order.
2. Consume from explicit original or all original rows of matching code across selected deliveries.
3. Add entire mapped amount to prior credited stock for that row.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_stock_qty`, `validate_credit_of_returns`.

**Evidence** [delivery_note.py L769–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L769-L791) `get_creditable_quantities`

**Tests cited** `TestDeliveryNote.test_returns_share_invoiced_qty_on_one_credit_note`

---

<a id="e-stk-rcpt-dlv-211"></a>

### E-STK-RCPT-DLV-211 · New credit demand

`calculation` · trigger `called-by:get_creditable_stock_qty` · applies to Delivery Note · confidence high

Process linked rows first preserving relative order. Use explicit source or same-code rows on that return’s original. Use the absolute value of stored stock quantity or, if zero, the absolute value of quantity times the factor, which defaults to one. Subtract settlement converted to stock and existing credits, floor at zero and optionally cap at requested amount default zero. Consume available stock in source order.

**Conditions**

- Use the absolute value of stored stock quantity or, if zero, the absolute value of quantity times the factor, which defaults to one.

**Steps**

1. Process linked rows first preserving relative order.
2. Use explicit source or same-code rows on that return’s original.
3. Use the absolute value of stored stock quantity or, if zero, the absolute value of quantity times the factor, which defaults to one.
4. Subtract settlement converted to stock and existing credits, floor at zero and optionally cap at requested amount default zero.
5. Consume available stock in source order.

**Edge cases**

- Use the absolute value of stored stock quantity or, if zero, the absolute value of quantity times the factor, which defaults to one.
- Subtract settlement converted to stock and existing credits, floor at zero and optionally cap at requested amount default zero.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_stock_qty`, `validate_credit_of_returns`.

**Formula**

needed = maximum of zero and returned − settled − credited stock

**Evidence** [delivery_note.py L793–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L793-L811) `get_creditable_quantities`

**Tests cited** `TestDeliveryNote.test_linked_return_row_keeps_its_credit_before_unlinked_rows`, `TestDeliveryNote.test_unlinked_returns_are_not_credited_twice`, `TestDeliveryNote.test_linked_and_unlinked_credits_stay_within_billed_qty`

---

<a id="e-stk-rcpt-dlv-212"></a>

### E-STK-RCPT-DLV-212 · Recheck candidates

`integration` · trigger `before_submit` · applies to Delivery Note · confidence high

Only negative credit rows with delivery detail participate. Find referenced return notes with original set, then read all their items by index including original links, units and quantities. Exit on empty candidates or originals.

**Conditions**

- The sales invoice must be a return undergoing submission.
- Only negative credit rows with delivery detail participate.
- Find referenced return notes with original set, then read all their items by index including original links, units and quantities.

**Steps**

1. Only negative credit rows with delivery detail participate.
2. Find referenced return notes with original set, then read all their items by index including original links, units and quantities.
3. Exit on empty candidates or originals.

**Edge cases**

- Only negative credit rows with delivery detail participate.
- Exit on empty candidates or originals.

**Evidence** [delivery_note.py L814–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L814-L853) `validate_credit_of_returns`; [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`

**Tests cited** `TestDeliveryNote.test_credit_validation_batches_returns`, `TestDeliveryNote.test_draft_credit_note_is_rejected_after_invoice_deducts_the_return`

---

<a id="e-stk-rcpt-dlv-213"></a>

### E-STK-RCPT-DLV-213 · Recheck credit cap

`validation` · trigger `before_submit` · applies to Delivery Note · confidence high

Group absolute requested stock by delivery detail retaining first credit index. Recalculate available quantities with those caps. Refuse only a positive difference after rounding at Sales Invoice Item stock precision.

**Conditions**

- The sales invoice must be a return undergoing submission.
- Recalculate available quantities with those caps.
- Refuse only a positive difference after rounding at Sales Invoice Item stock precision.

**Refused when**

- Excess identifies first row, allowed quantity and unit, item, return and original already billed or credited.

**Evidence** [delivery_note.py L854–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L854-L876) `validate_credit_of_returns`; [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`

**Tests cited** `TestDeliveryNote.test_draft_credit_note_is_rejected_after_invoice_deducts_the_return`, `TestDeliveryNote.test_return_after_credited_return_is_not_credited_again`

---

<a id="e-stk-rcpt-dlv-214"></a>

### E-STK-RCPT-DLV-214 · Consume credit

`calculation` · trigger `called-by:apply_earlier_credits` · applies to Delivery Note · confidence high

Visit sources in sequence taking the lesser of unmet need and nonnegative numeric balance. Decrease each balance in place and return total taken.

**Steps**

1. Visit sources in sequence taking the lesser of unmet need and nonnegative numeric balance.
2. Decrease each balance in place and return total taken.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `apply_earlier_credits`, `get_creditable_quantities`.

**Formula**

take = minimum of needed − taken and positive available stock

**Evidence** [delivery_note.py L879–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L879-L886) `take_credit`

**Tests cited** `TestDeliveryNote.test_returns_share_invoiced_qty_on_one_credit_note`

---

<a id="e-stk-rcpt-dlv-215"></a>

### E-STK-RCPT-DLV-215 · Prior credit priority

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Consume prior credits with recognized explicit detail first. Then allocate only unlinked credits across same-item rows of the referenced original in input order.

**Conditions**

- Consume prior credits with recognized explicit detail first.
- Then allocate only unlinked credits across same-item rows of the referenced original in input order.

**Steps**

1. Consume prior credits with recognized explicit detail first.
2. Then allocate only unlinked credits across same-item rows of the referenced original in input order.

**Evidence** [delivery_note.py L889–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L889-L902) `apply_earlier_credits`

**Tests cited** `TestDeliveryNote.test_linked_return_row_keeps_its_credit_before_unlinked_rows`, `TestDeliveryNote.test_linked_and_unlinked_credits_stay_within_billed_qty`

---

<a id="e-stk-rcpt-dlv-216"></a>

### E-STK-RCPT-DLV-216 · Billed stock

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Join submitted invoice items on requested delivery details to invoices, including returns only when updating delivery billing. Sum stock and amount per detail. Read original rows by name and multiply computed row billed quantity by numeric conversion factor or one.

**Conditions**

- Join submitted invoice items on requested delivery details to invoices, including returns only when updating delivery billing.

**Steps**

1. Join submitted invoice items on requested delivery details to invoices, including returns only when updating delivery billing.
2. Sum stock and amount per detail.
3. Read original rows by name and multiply computed row billed quantity by numeric conversion factor or one.

**Formula**

billed stock = billed row quantity × effective `conversion_factor`

**Evidence** [delivery_note.py L905–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L905-L933) `get_billed_stock_qty`

**Tests cited** `TestDeliveryNote.test_return_credit_keeps_billing_when_invoice_credit_does_not_update_it`, `TestDeliveryNote.test_invoice_credit_in_another_unit_counts_in_the_delivery_unit`

---

<a id="e-stk-rcpt-dlv-217"></a>

### E-STK-RCPT-DLV-217 · Infer order billing

`calculation` · trigger `called-by:get_billed_stock_qty` · applies to Delivery Note · confidence high

Divide direct stock by factor or one, using zero without invoice. With zero rate return direct quantity when invoiced else full quantity. Subtract direct amount from billed amount flooring at zero. If the original amount less direct invoicing is positive and no greater than the remaining order billing use larger of full and direct quantity. Otherwise add order amount divided by rate rounded to six places to direct quantity.

**Conditions**

- Divide direct stock by factor or one, using zero without invoice.
- With zero rate return direct quantity when invoiced else full quantity.
- If the original amount less direct invoicing is positive and no greater than the remaining order billing use larger of full and direct quantity.
- Otherwise add order amount divided by rate rounded to six places to direct quantity.

**Steps**

1. Divide direct stock by factor or one, using zero without invoice.
2. With zero rate return direct quantity when invoiced else full quantity.
3. Subtract direct amount from billed amount flooring at zero.
4. If the original amount less direct invoicing is positive and no greater than the remaining order billing use larger of full and direct quantity.
5. Otherwise add order amount divided by rate rounded to six places to direct quantity.

**Edge cases**

- Divide direct stock by factor or one, using zero without invoice.
- With zero rate return direct quantity when invoiced else full quantity.
- Subtract direct amount from billed amount flooring at zero.
- If the original amount less direct invoicing is positive and no greater than the remaining order billing use larger of full and direct quantity.
- Otherwise add order amount divided by rate rounded to six places to direct quantity.

**Formula**

partial quantity = `direct_qty` + rounded `order_billed_amount` / rate

**Evidence** [delivery_note.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L936-L948) `get_row_billed_qty`

**Tests cited** `TestDeliveryNote.test_credit_note_after_a_reduced_rate_invoice`, `TestDeliveryNote.test_credit_full_return_of_fractional_qty_billed_on_sales_order`

---

<a id="e-stk-rcpt-dlv-218"></a>

### E-STK-RCPT-DLV-218 · Earlier credits

`integration` · trigger `called-by:apply_earlier_credits` · applies to Delivery Note · confidence high

Join submitted negative invoice items through delivery detail to submitted returns. Group by original note, return row, original detail and item taking absolute summed stock. Union distinct matches by original row or original note.

**Steps**

1. Join submitted negative invoice items through delivery detail to submitted returns.
2. Group by original note, return row, original detail and item taking absolute summed stock.
3. Union distinct matches by original row or original note.

**Edge cases**

- Join submitted negative invoice items through delivery detail to submitted returns.

**Evidence** [delivery_note.py L951–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L951-L976) `get_earlier_credits`

**Tests cited** `TestDeliveryNote.test_unlinked_returns_are_not_credited_twice`, `TestDeliveryNote.test_return_after_credited_return_is_not_credited_again`

---

<a id="e-stk-rcpt-dlv-219"></a>

### E-STK-RCPT-DLV-219 · Settlement population

`integration` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Normalize one or multiple originals. Read submitted returns against them with populated original detail ordered by posting date, time and note name. Exit empty without rows. Read original children by parent and type, overlay order-based invoicing on direct quantities and collect invoice credits, overbilling and credited returns. There is no explicit tie break for multiple rows within the same return.

**Conditions**

- Read submitted returns against them with populated original detail ordered by posting date, time and note name.
- Exit empty without rows.
- There is no explicit tie break for multiple rows within the same return.

**Steps**

1. Normalize one or multiple originals.
2. Read submitted returns against them with populated original detail ordered by posting date, time and note name.
3. Exit empty without rows.
4. Read original children by parent and type, overlay order-based invoicing on direct quantities and collect invoice credits, overbilling and credited returns.
5. There is no explicit tie break for multiple rows within the same return.

**Edge cases**

- Exit empty without rows.
- There is no explicit tie break for multiple rows within the same return.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Evidence** [delivery_note.py L979–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L979-L1020) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_sibling_returns_share_settlement_reads`

---

<a id="e-stk-rcpt-dlv-220"></a>

### E-STK-RCPT-DLV-220 · Normalize returns

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Convert each absolute returned quantity by return factor over original factor, each default one. Subtract credited stock divided by original factor, floor at zero and aggregate by original detail.

**Steps**

1. Convert each absolute returned quantity by return factor over original factor, each default one.
2. Subtract credited stock divided by original factor, floor at zero and aggregate by original detail.

**Edge cases**

- Subtract credited stock divided by original factor, floor at zero and aggregate by original detail.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Formula**

`original_qty` = maximum of zero and returned − credited

**Evidence** [delivery_note.py L1021–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1021-L1032) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_return_in_another_unit_deducted_on_original_invoice_is_billed`

---

<a id="e-stk-rcpt-dlv-221"></a>

### E-STK-RCPT-DLV-221 · Settlement ceiling

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Round aggregate returned and original less invoiced separately at delivery quantity precision. Invoice-linked originals allow only invoice credit stock divided by factor or one rounded there. Otherwise require returned at least uninvoiced, cap at nonnegative lesser of both, subtract order overbilling and floor at zero.

**Conditions**

- Invoice-linked originals allow only invoice credit stock divided by factor or one rounded there.
- Otherwise require returned at least uninvoiced, cap at nonnegative lesser of both, subtract order overbilling and floor at zero.

**Steps**

1. Round aggregate returned and original less invoiced separately at delivery quantity precision.
2. Invoice-linked originals allow only invoice credit stock divided by factor or one rounded there.
3. Otherwise require returned at least uninvoiced, cap at nonnegative lesser of both, subtract order overbilling and floor at zero.

**Edge cases**

- Otherwise require returned at least uninvoiced, cap at nonnegative lesser of both, subtract order overbilling and floor at zero.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Formula**

ordinary capacity = maximum of zero and settleable − overbilled

**Evidence** [delivery_note.py L1034–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1034-L1050) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_full_return_of_unbilled_delivery_is_settled`, `TestDeliveryNote.test_full_return_of_delivery_made_from_invoice_is_not_settled`, `TestDeliveryNote.test_full_return_of_delivery_billed_through_sales_order_is_not_settled`, `TestDeliveryNote.test_return_after_mixed_dn_and_so_billing_is_not_settled`

---

<a id="e-stk-rcpt-dlv-222"></a>

### E-STK-RCPT-DLV-222 · Allocate settlement

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

In return order consume the lesser of row original-unit demand and remaining original capacity. Deduct before converting back and rounding at quantity precision.

**Conditions**

- Deduct before converting back and rounding at quantity precision.

**Steps**

1. In return order consume the lesser of row original-unit demand and remaining original capacity.
2. Deduct before converting back and rounding at quantity precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Formula**

settled row quantity = rounded settled / `to_original_uom`

**Evidence** [delivery_note.py L1052–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1052-L1058) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_fractional_return_deducted_on_original_invoice_is_billed`, `TestDeliveryNote.test_return_in_another_unit_settled_when_sales_order_billing_goes_to_next_delivery`

---

<a id="e-stk-rcpt-dlv-223"></a>

### E-STK-RCPT-DLV-223 · Excess billing candidates

`integration` · trigger `called-by:get_settled_return_qty` · applies to Delivery Note · confidence high

Skip when all order excesses vanish. Read submitted nonreturn deliveries for order rows by date, time, name and index. Read submitted children linking those deliveries, sum positive excess of absolute returned stock over credits per original, and load direct invoicing.

**Conditions**

- Skip when all order excesses vanish.
- Read submitted nonreturn deliveries for order rows by date, time, name and index.

**Steps**

1. Skip when all order excesses vanish.
2. Read submitted nonreturn deliveries for order rows by date, time, name and index.
3. Read submitted children linking those deliveries, sum positive excess of absolute returned stock over credits per original, and load direct invoicing.

**Edge cases**

- Skip when all order excesses vanish.

**Evidence** [delivery_note.py L1061–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1061-L1095) `get_overbilled_qty_of_delivery_rows`

**Tests cited** `TestDeliveryNote.test_overbilled_qty_is_shared_between_returns_of_sibling_deliveries`

---

<a id="e-stk-rcpt-dlv-224"></a>

### E-STK-RCPT-DLV-224 · Share order excess

`calculation` · trigger `called-by:get_settled_return_qty` · applies to Delivery Note · confidence high

In delivery order cap uncredited returns at uninvoiced row quantity times factor or one, flooring at zero. Take up to remaining order excess and decrease it. Divide share by factor and round to delivery quantity precision.

**Steps**

1. In delivery order cap uncredited returns at uninvoiced row quantity times factor or one, flooring at zero.
2. Take up to remaining order excess and decrease it.
3. Divide share by factor and round to delivery quantity precision.

**Edge cases**

- In delivery order cap uncredited returns at uninvoiced row quantity times factor or one, flooring at zero.

**Formula**

share = minimum of `uninvoiced_returned` and remaining order excess

**Evidence** [delivery_note.py L1096–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1096-L1108) `get_overbilled_qty_of_delivery_rows`

**Tests cited** `TestDeliveryNote.test_overbilled_qty_is_shared_between_returns_of_sibling_deliveries`

---

<a id="e-stk-rcpt-dlv-225"></a>

### E-STK-RCPT-DLV-225 · Order overbilling

`calculation` · trigger `called-by:get_overbilled_qty_of_delivery_rows` · applies to Delivery Note · confidence high

Without order rows return empty. Sum submitted nonstock-updating invoice stock by requested order detail including returns only when updating order billing, separately summing rows without delivery detail. Subtract submitted delivery stock including returns, round to delivery stock precision, cap by direct order sum and floor at zero.

**Conditions**

- Without order rows return empty.
- Sum submitted nonstock-updating invoice stock by requested order detail including returns only when updating order billing, separately summing rows without delivery detail.

**Steps**

1. Without order rows return empty.
2. Sum submitted nonstock-updating invoice stock by requested order detail including returns only when updating order billing, separately summing rows without delivery detail.
3. Subtract submitted delivery stock including returns, round to delivery stock precision, cap by direct order sum and floor at zero.

**Edge cases**

- Without order rows return empty.
- Subtract submitted delivery stock including returns, round to delivery stock precision, cap by direct order sum and floor at zero.

**Formula**

excess = nonnegative lesser of rounded billed less delivered and direct order billing

**Evidence** [delivery_note.py L1111–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1111-L1158) `get_so_overbilled_stock_qty`

**Tests cited** `TestDeliveryNote.test_return_settled_when_sales_order_is_also_billed_with_update_stock`, `TestDeliveryNote.test_overbilled_qty_is_shared_between_returns_of_sibling_deliveries`

---

<a id="e-stk-rcpt-dlv-226"></a>

### E-STK-RCPT-DLV-226 · Credited returns

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

For requested return details sum all submitted invoice item stock per delivery detail and take absolute value afterwards. Empty input yields empty mapping.

**Conditions**

- For requested return details sum all submitted invoice item stock per delivery detail and take absolute value afterwards.

**Steps**

1. For requested return details sum all submitted invoice item stock per delivery detail and take absolute value afterwards.
2. Empty input yields empty mapping.

**Edge cases**

- Empty input yields empty mapping.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_overbilled_qty_of_delivery_rows`, `get_settled_return_qty`.

**Formula**

credited stock = absolute net `stock_qty`

**Evidence** [delivery_note.py L1161–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1161-L1174) `get_credited_stock_qty`

**Tests cited** `TestDeliveryNote.test_return_credit_leaves_out_credits_made_from_the_invoice`

---

<a id="e-stk-rcpt-dlv-227"></a>

### E-STK-RCPT-DLV-227 · Sibling refresh

`state` · trigger `called-by:DeliveryNote.update_billing_status` · applies to Delivery Note · confidence high

Find submitted returns against supplied deliveries excluding already refreshed names. Skip empty inputs or results. Compute settlement once across distinct originals and refresh each lazy return with reuse enabled and modification timestamps preserved.

**Conditions**

- Skip empty inputs or results.
- Compute settlement once across distinct originals and refresh each lazy return with reuse enabled and modification timestamps preserved.

**Steps**

1. Find submitted returns against supplied deliveries excluding already refreshed names.
2. Skip empty inputs or results.
3. Compute settlement once across distinct originals and refresh each lazy return with reuse enabled and modification timestamps preserved.

**Edge cases**

- Skip empty inputs or results.

**Evidence** [delivery_note.py L1177–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1177-L1201) `update_billing_percentage_of_returns`

**Tests cited** `TestDeliveryNote.test_return_stays_settled_when_sibling_delivery_has_unsettled_return`, `TestDeliveryNote.test_return_settled_again_when_sibling_delivery_is_submitted`, `TestDeliveryNote.test_sibling_returns_share_settlement_reads`

---

<a id="e-stk-rcpt-dlv-228"></a>

### E-STK-RCPT-DLV-228 · Return billing percentage

`calculation` · trigger `called-by:get_return_billing_percentage` · applies to Delivery Note · confidence high

Fetch settlement only if omitted and reread children by parent and type. If all amounts are zero substitute quantities and direct invoiced quantities. Add absolute billed value plus absolute amount times settlement divided by absolute quantity, using zero settlement value for zero quantity. Cap per line at absolute value. Divide by summed absolute values and multiply by 100, nearest-even rounding to six places or zero for empty denominator.

**Conditions**

- Fetch settlement only if omitted and reread children by parent and type.
- If all amounts are zero substitute quantities and direct invoiced quantities.
- Add absolute billed value plus absolute amount times settlement divided by absolute quantity, using zero settlement value for zero quantity.
- Divide by summed absolute values and multiply by 100, nearest-even rounding to six places or zero for empty denominator.

**Steps**

1. Fetch settlement only if omitted and reread children by parent and type.
2. If all amounts are zero substitute quantities and direct invoiced quantities.
3. Add absolute billed value plus absolute amount times settlement divided by absolute quantity, using zero settlement value for zero quantity.
4. Cap per line at absolute value.
5. Divide by summed absolute values and multiply by 100, nearest-even rounding to six places or zero for empty denominator.

**Edge cases**

- If all amounts are zero substitute quantities and direct invoiced quantities.
- Add absolute billed value plus absolute amount times settlement divided by absolute quantity, using zero settlement value for zero quantity.
- Divide by summed absolute values and multiply by 100, nearest-even rounding to six places or zero for empty denominator.

**Formula**

percentage = round(`total_billed` / `total_amount` × 100, 6)

**Evidence** [delivery_note.py L1204–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1204-L1228) `get_return_billing_percentage`

**Tests cited** `TestDeliveryNote.test_return_deducted_on_original_invoice_is_billed`, `TestDeliveryNote.test_settled_return_of_free_items_leaves_billing_selector`

---

<a id="e-stk-rcpt-dlv-229"></a>

### E-STK-RCPT-DLV-229 · Trim credit invoice

`calculation` · trigger `called-by:DeliveryNote.make_return_invoice` · applies to Delivery Note · confidence high

Keep only rows with truthy allowance by delivery detail. Replace quantity by negative lesser of absolute current quantity and allowance.

**Conditions**

- Keep only rows with truthy allowance by delivery detail.

**Steps**

1. Keep only rows with truthy allowance by delivery detail.
2. Replace quantity by negative lesser of absolute current quantity and allowance.

**Edge cases**

- Replace quantity by negative lesser of absolute current quantity and allowance.

**Formula**

qty = negative minimum of absolute qty and allowance

**Evidence** [delivery_note.py L1231–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1231-L1239) `limit_to_creditable_qty`

**Tests cited** `TestDeliveryNote.test_credit_note_from_return_covers_only_billed_qty`

---

<a id="e-stk-rcpt-dlv-230"></a>

### E-STK-RCPT-DLV-230 · Allocate order amounts

`calculation` · trigger `called-by:DeliveryNote.update_billing_status` · applies to Delivery Note · confidence high

In delivery order start invoice-linked rows at amount less assigned credits, others at direct billing or zero. Only unlinked rows below amount absorb positive order pool up to shortfall. Decrease pool and persist each billed amount at delivery billed precision respecting timestamp flag. Return affected parents. The affected parent list can contain repetitions.

**Conditions**

- Only unlinked rows below amount absorb positive order pool up to shortfall.

**Steps**

1. In delivery order start invoice-linked rows at amount less assigned credits, others at direct billing or zero.
2. Only unlinked rows below amount absorb positive order pool up to shortfall.
3. Decrease pool and persist each billed amount at delivery billed precision respecting timestamp flag.
4. Return affected parents.
5. The affected parent list can contain repetitions.

**Edge cases**

- In delivery order start invoice-linked rows at amount less assigned credits, others at direct billing or zero.

**Formula**

unlinked billed = direct amount + available share of shortfall

**Evidence** [delivery_note.py L1242–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1242-L1281) `update_billed_amount_based_on_so`

**Tests cited** `TestDeliveryNote.test_dn_billing_status_case3`, `TestDeliveryNote.test_dn_billing_status_case4`, `TestDeliveryNote.test_dn_billing_status_case5`

---

<a id="e-stk-rcpt-dlv-231"></a>

### E-STK-RCPT-DLV-231 · Invoice credit pool

`calculation` · trigger `called-by:get_billed_against_so_for_fifo` · applies to Delivery Note · confidence high

Group requested field by source invoice item for submitted returns that do not update stock updating both delivery and order billing without delivery detail. Restrict through optional posting date inclusive. Negate sums and allocate positive balances once in input order capped by row field, reducing each pool. Skip absent invoice links.

**Conditions**

- Group requested field by source invoice item for submitted returns that do not update stock updating both delivery and order billing without delivery detail.
- Skip absent invoice links.

**Steps**

1. Group requested field by source invoice item for submitted returns that do not update stock updating both delivery and order billing without delivery detail.
2. Restrict through optional posting date inclusive.
3. Negate sums and allocate positive balances once in input order capped by row field, reducing each pool.
4. Skip absent invoice links.

**Edge cases**

- Skip absent invoice links.

**Formula**

credit = minimum of row value and remaining negated sum

**Evidence** [delivery_note.py L1284–1318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1284-L1318) `get_invoice_credits`

**Tests cited** `TestDeliveryNote.test_invoice_credit_stays_with_its_delivery`, `TestDeliveryNote.test_return_of_delivery_from_invoice_stays_with_its_invoice`

---

<a id="e-stk-rcpt-dlv-232"></a>

### E-STK-RCPT-DLV-232 · Reserve linked billing

`calculation` · trigger `called-by:get_invoiced_qty_based_on_so` · applies to Delivery Note · confidence high

From each order pool subtract every invoice-linked delivery field net of assigned credits. Floor final balances at zero and return them alongside credits.

**Steps**

1. From each order pool subtract every invoice-linked delivery field net of assigned credits.
2. Floor final balances at zero and return them alongside credits.

**Edge cases**

- Floor final balances at zero and return them alongside credits.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_so`, `update_billed_amount_based_on_so`.

**Formula**

available = maximum of zero and billed less linked net values

**Evidence** [delivery_note.py L1321–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1321-L1330) `get_billed_against_so_for_fifo`

**Tests cited** `TestDeliveryNote.test_sales_order_invoice_covers_delivery_from_invoice_and_from_order`

---
