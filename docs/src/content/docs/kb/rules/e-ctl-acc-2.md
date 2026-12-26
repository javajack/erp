---
title: "E-CTL-ACC: rules 121 to 240"
description: "Rule catalogue for Accounts controller and tax totals, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-121"></a>

### E-CTL-ACC-121 · Item discount pair

`posting` · trigger `called-by:get_gl_entries` · applies to Sales Invoice · confidence high

When discount accounting is enabled and an item has `discount_amount` and `discount_account`, debit that account and credit income unless the deferred reversal test selects deferred revenue. Reference the item on the credit only for deferred returns. Use customer, item dimensions and center on both, with header project fallback only on credit. Round transaction and converted company amounts separately at item discount precision. The deferred offset requires a return using that deferred income account and a historical excess credit under [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215). Otherwise retain ordinary income.

**Conditions**

- When discount accounting is enabled and an item has `discount_amount` and `discount_account`, debit that account and credit income unless the deferred reversal test selects deferred revenue.
- Reference the item on the credit only for deferred returns.
- Use customer, item dimensions and center on both, with header project fallback only on credit.
- The deferred offset requires a return using that deferred income account and a historical excess credit under [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215).
- Otherwise retain ordinary income.

**Steps**

1. When discount accounting is enabled and an item has `discount_amount` and `discount_account`, debit that account and credit income unless the deferred reversal test selects deferred revenue.
2. Reference the item on the credit only for deferred returns.
3. Use customer, item dimensions and center on both, with header project fallback only on credit.
4. Round transaction and converted company amounts separately at item discount precision.
5. The deferred offset requires a return using that deferred income account and a historical excess credit under [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215).
6. Otherwise retain ordinary income.

**Settings**

- Selling Settings.`enable_discount_accounting` enables item postings.

**Formula**

Signed transaction amount = `discount_amount` × `qty`. Company amount = that product × `conversion_rate` before rounding.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item discount account | Income or qualifying deferred revenue account | Signed quantity times unit discount in transaction and company currencies | The invoice ledger service reverses the voucher by type and number on cancellation. |

**Evidence** [accounts_controller.py L2529–2586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2586) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L1992–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1992-L1993) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2214–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2214-L2221) `SalesInvoice.reverses_discount_in_deferred_revenue`; [sales_invoice.py L2223–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2223-L2257) `SalesInvoice.get_deferred_accounts_with_discount`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

---

<a id="e-ctl-acc-122"></a>

### E-CTL-ACC-122 · Header discount debit

`posting` · trigger `called-by:get_gl_entries` · applies to Sales Invoice · confidence high

Debit `additional_discount_account` for `base_discount_amount` against the customer only with a populated account and nonzero `discount_amount` and either discount accounting or `is_cash_or_non_trade_discount`. Prefer header cost center then company default and use header dimensions.

**Conditions**

- Debit `additional_discount_account` for `base_discount_amount` against the customer only with a populated account and nonzero `discount_amount` and either discount accounting or `is_cash_or_non_trade_discount`.

**Steps**

1. Debit `additional_discount_account` for `base_discount_amount` against the customer only with a populated account and nonzero `discount_amount` and either discount accounting or `is_cash_or_non_trade_discount`.
2. Prefer header cost center then company default and use header dimensions.

**Settings**

- Selling Settings.`enable_discount_accounting` permits ordinary header discounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Additional discount account | No offset constructed here | Base discount amount | The invoice ledger service reverses the voucher by type and number on cancellation. |

**Evidence** [accounts_controller.py L2529–2532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2532) `AccountsController.make_discount_gl_entries`; [accounts_controller.py L2588–2603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2588-L2603) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L1992–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1992-L1993) `SalesInvoice.make_gl_entries`

---

<a id="e-ctl-acc-123"></a>

### E-CTL-ACC-123 · Billing ceiling

`calculation` · trigger `validate` · applies to Accounts transactions · confidence high

Fetch reference totals using `reference_field` or the billing measure. Stop when none exist. Always use the amount allowance, falling back from falsy item allowance to Accounts Settings. If both billed and limit are negative compare magnitudes. Accumulate signed differences including shortfalls. Flag only excess strictly above one unit of item field precision without override or rejected-quantity exemption. The override requires membership in the configured role. Only an amount check on Purchase Invoice with rejected billing enabled gets the rejected-quantity exemption.

**Conditions**

- Stop when none exist.
- If both billed and limit are negative compare magnitudes.
- Flag only excess strictly above one unit of item field precision without override or rejected-quantity exemption.
- Only an amount check on Purchase Invoice with rejected billing enabled gets the rejected-quantity exemption.

**Steps**

1. Fetch reference totals using `reference_field` or the billing measure.
2. Stop when none exist.
3. Always use the amount allowance, falling back from falsy item allowance to Accounts Settings.
4. If both billed and limit are negative compare magnitudes.
5. Accumulate signed differences including shortfalls.
6. Flag only excess strictly above one unit of item field precision without override or rejected-quantity exemption.
7. The override requires membership in the configured role.
8. Only an amount check on Purchase Invoice with rejected billing enabled gets the rejected-quantity exemption.

**Settings**

- Accounts Settings.`over_billing_allowance` supplies the fallback percentage.
- Accounts Settings.`role_allowed_to_over_bill` bypasses enforcement.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` exempts amount checks.

**Formula**

Limit = reference × (100 + allowance) / 100. Tolerance = 1 / 10 raised to item field precision.

**Evidence** [accounts_controller.py L2605–2643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2643) `AccountsController.validate_multiple_billing`; [status_updater.py L901–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L967) `get_allowance_for`; [accounts_controller.py L2634–2652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2634-L2652) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2654–2664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2654-L2664) `AccountsController.is_rejected_qty_billed_by_amount`

---

<a id="e-ctl-acc-124"></a>

### E-CTL-ACC-124 · Billing exceptions

`permission` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Users holding the configured overbilling role bypass rejection and receive an orange notice only for aggregate signed excess above 0.1. Without that role exempt amount-based Purchase Invoice checks when rejected quantity billing is enabled. Otherwise send offending rows for refusal.

**Conditions**

- Users holding the configured overbilling role bypass rejection and receive an orange notice only for aggregate signed excess above 0.1.
- Without that role exempt amount-based Purchase Invoice checks when rejected quantity billing is enabled.
- Otherwise send offending rows for refusal.

**Settings**

- Accounts Settings.`role_allowed_to_over_bill` bypasses enforcement.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` exempts amount checks.

**Edge cases**

- Without that role exempt amount-based Purchase Invoice checks when rejected quantity billing is enabled.
- Otherwise send offending rows for refusal.

**Evidence** [accounts_controller.py L2621–2622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2621-L2622) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2634–2652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2634-L2652) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2654–2664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2654-L2664) `AccountsController.is_rejected_qty_billed_by_amount`

---

<a id="e-ctl-acc-125"></a>

### E-CTL-ACC-125 · Reference billing values

`defaulting` · trigger `called-by:AccountsController.get_reference_wise_billed_amt` · applies to Accounts transactions · confidence high

For the requested child type select names in the supplied collection and return a name-to-value map for the requested billing field.

**Conditions**

- For the requested child type select names in the supplied collection and return a name-to-value map for the requested billing field.

**Edge cases**

- For the requested child type select names in the supplied collection and return a name-to-value map for the requested billing field.

**Evidence** [accounts_controller.py L2666–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2666-L2674) `AccountsController.get_billing_reference_details`

---

<a id="e-ctl-acc-126"></a>

### E-CTL-ACC-126 · Current billing groups

`calculation` · trigger `called-by:AccountsController.validate_multiple_billing` · applies to Accounts transactions · confidence high

Ignore rows without reference keys and return nothing if none exist. Round reference and each current measure at current item precision. Skip zero references and warn only if current value is nonzero. Group by reference, preserving first item and unit and all indices. Add the rounded prior aggregate only once per key.

**Conditions**

- Ignore rows without reference keys and return nothing if none exist.
- Skip zero references and warn only if current value is nonzero.
- Add the rounded prior aggregate only once per key.

**Steps**

1. Ignore rows without reference keys and return nothing if none exist.
2. Round reference and each current measure at current item precision.
3. Skip zero references and warn only if current value is nonzero.
4. Group by reference, preserving first item and unit and all indices.
5. Add the rounded prior aggregate only once per key.

**Edge cases**

- Ignore rows without reference keys and return nothing if none exist.
- Skip zero references and warn only if current value is nonzero.

**Formula**

`billed_amt` = sum of individually rounded current values + rounded prior sum.

**Evidence** [accounts_controller.py L2676–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2676-L2727) `AccountsController.get_reference_wise_billed_amt`

---

<a id="e-ctl-acc-127"></a>

### E-CTL-ACC-127 · Previous billing groups

`calculation` · trigger `called-by:AccountsController.get_reference_wise_billed_amt` · applies to Accounts transactions · confidence high

For requested links sum the chosen field across submitted child rows excluding this parent. If `billing_flag` is supplied join invoices and include only nonreturns or those with that flag equal to unity.

**Conditions**

- For requested links sum the chosen field across submitted child rows excluding this parent.
- If `billing_flag` is supplied join invoices and include only nonreturns or those with that flag equal to unity.

**Formula**

Prior billed value = sum grouped by reference link.

**Evidence** [accounts_controller.py L2729–2753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2753) `AccountsController.get_already_billed_amount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-128"></a>

### E-CTL-ACC-128 · Report overbilling

`validation` · trigger `called-by:AccountsController.validate_multiple_billing` · applies to Accounts transactions · confidence high

For the offending groups report each code and contributing indices with limit at the supplied precision. Format quantity with item unit and other limits as document currency.

**Conditions**

- For the offending groups report each code and contributing indices with limit at the supplied precision.
- Format quantity with item unit and other limits as document currency.

**Refused when**

- Block excess billing with grouped limits and point to allowance configuration.

**Evidence** [accounts_controller.py L2755–2771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2755-L2771) `AccountsController.throw_overbill_exception`; [accounts_controller.py L2773–2777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2773-L2777) `AccountsController.get_formatted_limit`

---

<a id="e-ctl-acc-129"></a>

### E-CTL-ACC-129 · Company default lookup

`defaulting` · trigger `called-by:PurchaseInvoice.set_expense_account` · applies to Accounts transactions · confidence high

Request the specified company field using this document company and forward `ignore_validation`, which defaults to false. Return the cached value.

**Conditions**

- Return the cached value.

**Refused when**

- Unless validation was bypassed, refuse a falsy value and request that field on Company.

**Edge cases**

- Return the cached value.

**Evidence** [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`

---

<a id="e-ctl-acc-130"></a>

### E-CTL-ACC-130 · Stock item subset

`defaulting` · trigger `called-by:ShippingRule.add_shipping_rule_to_tax_table` · applies to Accounts transactions · confidence high

Look up distinct document item codes in cached Item data and return names with `is_stock_item` enabled. Empty input yields an empty list.

**Conditions**

- Look up distinct document item codes in cached Item data and return names with `is_stock_item` enabled.
- Empty input yields an empty list.

**Edge cases**

- Look up distinct document item codes in cached Item data and return names with `is_stock_item` enabled.
- Empty input yields an empty list.

**Evidence** [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-131"></a>

### E-CTL-ACC-131 · Asset item subset

`defaulting` · trigger `called-by:ShippingRule.add_shipping_rule_to_tax_table` · applies to Accounts transactions · confidence high

Look up distinct document item codes in cached Item data and return names with `is_fixed_asset` enabled. Empty input yields an empty list.

**Conditions**

- Look up distinct document item codes in cached Item data and return names with `is_fixed_asset` enabled.
- Empty input yields an empty list.

**Edge cases**

- Look up distinct document item codes in cached Item data and return names with `is_fixed_asset` enabled.
- Empty input yields an empty list.

**Evidence** [accounts_controller.py L2794–2802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2794-L2802) `AccountsController.get_asset_items`

---

<a id="e-ctl-acc-132"></a>

### E-CTL-ACC-132 · Ledger advances

`calculation` · trigger `called-by:AccountsController.set_total_advance_paid` · applies to Sales Order, Purchase Order · confidence high

Select only nondelinked advance ledger entries for this company against this voucher type and name. Return currency together with the magnitude of the net sum.

**Conditions**

- Select only nondelinked advance ledger entries for this company against this voucher type and name.
- Return currency together with the magnitude of the net sum.

**Edge cases**

- Return currency together with the magnitude of the net sum.

**Porting notes**

- Currency is selected alongside an ungrouped aggregate. Mixed currencies need special attention.

**Formula**

Advance = absolute value of sum of signed amount.

**Evidence** [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`

---

<a id="e-ctl-acc-133"></a>

### E-CTL-ACC-133 · Store order advances

`state` · trigger `called-by:AccountsController.on_cancel` · applies to Sales Order, Purchase Order · confidence high

On Sales Order or Purchase Order cancellation, skip this refresh unless Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` is enabled. Unlink payment references before aggregating active advance entries. Use the first advance aggregate rounded at `advance_paid` precision or zero if absent. When account currency is populated update `party_account_currency` in memory and storage. Persist `advance_paid` then recompute status.

**Conditions**

- On Sales Order or Purchase Order cancellation, skip this refresh unless Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` is enabled.
- Unlink payment references before aggregating active advance entries.
- Use the first advance aggregate rounded at `advance_paid` precision or zero if absent.
- When account currency is populated update `party_account_currency` in memory and storage.

**Steps**

1. On Sales Order or Purchase Order cancellation, skip this refresh unless Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` is enabled.
2. Unlink payment references before aggregating active advance entries.
3. Use the first advance aggregate rounded at `advance_paid` precision or zero if absent.
4. When account currency is populated update `party_account_currency` in memory and storage.
5. Persist `advance_paid` then recompute status.

**Settings**

- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Evidence** [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`; [accounts_controller.py L2432–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2435) `AccountsController.on_cancel`; [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-134"></a>

### E-CTL-ACC-134 · Effective order payment

`calculation` · trigger `called-by:AccountsController.set_total_advance_paid` · applies to Sales Order, Purchase Order · confidence high

Sum grand total less outstanding across submitted Payment Requests referencing this document. For a nonzero advance whose party currency differs from transaction currency convert using the party-to-company rate on transaction date divided by document rate. Take the larger of converted advance and request payments to avoid overlap.

**Conditions**

- Sum grand total less outstanding across submitted Payment Requests referencing this document.
- For a nonzero advance whose party currency differs from transaction currency convert using the party-to-company rate on transaction date divided by document rate.

**Steps**

1. Sum grand total less outstanding across submitted Payment Requests referencing this document.
2. For a nonzero advance whose party currency differs from transaction currency convert using the party-to-company rate on transaction date divided by document rate.
3. Take the larger of converted advance and request payments to avoid overlap.

**Refused when**

- If the needed exchange rate is missing, identify the currency pair and date.

**Formula**

`paid_amount` = max(adjusted advance, numeric `requested_paid_amount`).

**Evidence** [accounts_controller.py L2833–2862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2862) `AccountsController.set_advance_payment_status`

---

<a id="e-ctl-acc-135"></a>

### E-CTL-ACC-135 · Advance payment states

`state` · trigger `called-by:AccountsController.set_total_advance_paid` · applies to Sales Order, Purchase Order · confidence high

At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise. Payable types such as Purchase Order become Not Initiated or Initiated respectively. Leave the proposed state null for unclassified zero payments. For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid. Only on change persist without touching modification time, update overall status and notify.

**Conditions**

- At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise.
- Leave the proposed state null for unclassified zero payments.
- For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid.
- Only on change persist without touching modification time, update overall status and notify.

**Steps**

1. At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise.
2. Payable types such as Purchase Order become Not Initiated or Initiated respectively.
3. Leave the proposed state null for unclassified zero payments.
4. For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid.
5. Only on change persist without touching modification time, update overall status and notify.

**Edge cases**

- At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise.
- Leave the proposed state null for unclassified zero payments.
- For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid.
- Only on change persist without touching modification time, update overall status and notify.

**Evidence** [accounts_controller.py L2833–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2836) `AccountsController.set_advance_payment_status`; [accounts_controller.py L2862–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2862-L2882) `AccountsController.set_advance_payment_status`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-ctl-acc-136"></a>

### E-CTL-ACC-136 · Company abbreviation

`defaulting` · trigger `called-by:AccountsController.company_abbr` · applies to Accounts transactions · confidence high

Cache the company abbreviation on first access and reuse that instance value while the attribute exists.

**Conditions**

- Cache the company abbreviation on first access and reuse that instance value while the attribute exists.

**Evidence** [accounts_controller.py L2885–2889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2885-L2889) `AccountsController.company_abbr`

---

<a id="e-ctl-acc-137"></a>

### E-CTL-ACC-137 · Missing settlement account

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

For a missing account distinguish the sales invoice debit and receivable defaults from credit and payable defaults elsewhere.

**Conditions**

- For a missing account distinguish the sales invoice debit and receivable defaults from credit and payable defaults elsewhere.

**Refused when**

- Raise `AccountMissingError` directing the user to party accounting or the company default and link both records.

**Edge cases**

- For a missing account distinguish the sales invoice debit and receivable defaults from credit and payable defaults elsewhere.

**Evidence** [accounts_controller.py L2891–2914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2891-L2914) `AccountsController.raise_missing_debit_credit_account_error`

---

<a id="e-ctl-acc-138"></a>

### E-CTL-ACC-138 · Party availability

`permission` · trigger `validate` · applies to Accounts transactions · confidence high

Unless `ignore_party_validation` is active, check a named Customer or Supplier for disabled status first and then freezing. A company-authorized role bypasses only freezing.

**Conditions**

- Unless `ignore_party_validation` is active, check a named Customer or Supplier for disabled status first and then freezing.
- A company-authorized role bypasses only freezing.

**Settings**

- Company.`role_allowed_for_frozen_entries` authorizes frozen transactions.

**Refused when**

- Refuse a disabled party and identify it.
- Refuse a frozen party without the authorized role and identify it.

**Evidence** [accounts_controller.py L2916–2918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2916-L2918) `AccountsController.validate_party`; [party.py L953–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L967) `validate_party_frozen_disabled`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-139"></a>

### E-CTL-ACC-139 · Party item eligibility

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Use the resolved party, substituting `party_name` for customer quotations. Skip missing parties, absent restriction predicates or empty eligible row sets. Query allowed Item names among distinct candidate codes and check rows in order.

**Conditions**

- Use the resolved party, substituting `party_name` for customer quotations.
- Skip missing parties, absent restriction predicates or empty eligible row sets.

**Steps**

1. Use the resolved party, substituting `party_name` for customer quotations.
2. Skip missing parties, absent restriction predicates or empty eligible row sets.
3. Query allowed Item names among distinct candidate codes and check rows in order.

**Refused when**

- Reject the first excluded code with row and party identity.

**Edge cases**

- Skip missing parties, absent restriction predicates or empty eligible row sets.

**Evidence** [accounts_controller.py L2920–2947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2920-L2947) `AccountsController.validate_party_specific_items`

---

<a id="e-ctl-acc-140"></a>

### E-CTL-ACC-140 · Exempt original reversals

`validation` · trigger `called-by:AccountsController.validate_party_specific_items` · applies to Transactions with item restrictions · confidence high

Only coded items enter restriction checks. On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row. Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise. Positive or unmatched rows remain subject.

**Conditions**

- Only coded items enter restriction checks.
- On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row.
- Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise.

**Steps**

1. Only coded items enter restriction checks.
2. On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row.
3. Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise.
4. Positive or unmatched rows remain subject.

**Edge cases**

- On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row.
- Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise.

**Evidence** [accounts_controller.py L2949–2970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2949-L2970) `AccountsController.get_rows_for_item_restrictions`

---

<a id="e-ctl-acc-141"></a>

### E-CTL-ACC-141 · Resolve party

`defaulting` · trigger `called-by:AccountsController.validate_party` · applies to Accounts transactions · confidence high

Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice select Customer. Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice select Supplier. Otherwise prefer customer metadata then supplier metadata. Read the corresponding lowercase field or return no party when unsupported.

**Conditions**

- Otherwise prefer customer metadata then supplier metadata.
- Read the corresponding lowercase field or return no party when unsupported.

**Steps**

1. Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice select Customer.
2. Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice select Supplier.
3. Otherwise prefer customer metadata then supplier metadata.
4. Read the corresponding lowercase field or return no party when unsupported.

**Edge cases**

- Otherwise prefer customer metadata then supplier metadata.
- Read the corresponding lowercase field or return no party when unsupported.

**Evidence** [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`

---

<a id="e-ctl-acc-142"></a>

### E-CTL-ACC-142 · Party transaction currency

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

With currency, party type and party present, obtain the party account currency for this company. A missing or company currency imposes no constraint here.

**Conditions**

- With currency, party type and party present, obtain the party account currency for this company.
- A missing or company currency imposes no constraint here.

**Refused when**

- Reject a document currency different from a known foreign party currency and state the required currency.

**Edge cases**

- A missing or company currency imposes no constraint here.

**Evidence** [accounts_controller.py L2995–3011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2995-L3011) `AccountsController.validate_currency`

---

<a id="e-ctl-acc-143"></a>

### E-CTL-ACC-143 · Initial invoice currency

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip types other than sales and purchase invoices and opening entries marked Yes. If no prior party ledger currency exists and multicurrency is disabled compare `debit_to` on sales or `credit_to` on purchases with invoice currency.

**Conditions**

- Skip types other than sales and purchase invoices and opening entries marked Yes.
- If no prior party ledger currency exists and multicurrency is disabled compare `debit_to` on sales or `credit_to` on purchases with invoice currency.

**Settings**

- Accounts Settings.`allow_multi_currency_invoices_against_single_party_account` bypasses this comparison.

**Refused when**

- Reject different account and invoice currencies and display both.

**Edge cases**

- Skip types other than sales and purchase invoices and opening entries marked Yes.

**Evidence** [accounts_controller.py L3017–3041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3017-L3041) `AccountsController.validate_party_account_currency`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-144"></a>

### E-CTL-ACC-144 · Delink invoice advances

`state` · trigger `called-by:PaymentEntry.delink_advance_entry_references` · applies to Accounts transactions · confidence high

Delete persisted advance children by row name when `reference_name` equals the supplied document name. Sum other allocations rounded separately to row precision. Write `total_advance` without changing modification time.

**Conditions**

- Delete persisted advance children by row name when `reference_name` equals the supplied document name.
- Write `total_advance` without changing modification time.

**Steps**

1. Delete persisted advance children by row name when `reference_name` equals the supplied document name.
2. Sum other allocations rounded separately to row precision.
3. Write `total_advance` without changing modification time.

**Edge cases**

- Write `total_advance` without changing modification time.

**Porting notes**

- The in-memory child list is not pruned here.

**Evidence** [accounts_controller.py L3043–3058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3043-L3058) `AccountsController.delink_advance_entries`

---

<a id="e-ctl-acc-145"></a>

### E-CTL-ACC-145 · Consolidate printed items

`calculation` · trigger `before_print` · applies to Accounts transactions · confidence high

When printing the supported transactions in [E-CTL-ACC-044](/kb/rules/e-ctl-acc-1/#e-ctl-acc-044), group only with `group_same_items` enabled. Sum distinct configured fields by item code, including quantity and amount. Keep first occurrence order, overwrite those fields, renumber consecutively from unity and remove duplicates. Use zero rate for zero quantity.

**Conditions**

- When printing the supported transactions in [E-CTL-ACC-044](/kb/rules/e-ctl-acc-1/#e-ctl-acc-044), group only with `group_same_items` enabled.
- Use zero rate for zero quantity.

**Steps**

1. When printing the supported transactions in [E-CTL-ACC-044](/kb/rules/e-ctl-acc-1/#e-ctl-acc-044), group only with `group_same_items` enabled.
2. Sum distinct configured fields by item code, including quantity and amount.
3. Keep first occurrence order, overwrite those fields, renumber consecutively from unity and remove duplicates.
4. Use zero rate for zero quantity.

**Settings**

- The `fields_for_group_similar_items` hook supplies additive fields.

**Formula**

rate = round(group amount / group quantity, rate precision) when quantity is nonzero.

**Evidence** [accounts_controller.py L3060–3092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3060-L3092) `AccountsController.group_similar_items`; [hooks.py L798–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L798-L798) `<module>`; [accounts_controller.py L892–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L892-L903) `AccountsController.before_print`

---

<a id="e-ctl-acc-146"></a>

### E-CTL-ACC-146 · Schedule basis

`defaulting` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation · confidence high

Initialize schedules on new-document load for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order and Quotation. Validation also calls generation for these types except invoice returns, which clear the schedule and exit. For point-of-sale Sales Invoice or any opening marked Yes clear the template and exit. Otherwise resolve missing party currency for a known party. Prefer bill, posting then transaction date and default missing due date to that basis. Use nonzero rounded totals or grand totals independently. Only for sales and purchase invoices subtract corresponding write-offs. Read upstream details and automatic terms setting for those invoices and Sales Order. These checks precede the advance adjustment in [E-CTL-ACC-147](/kb/rules/e-ctl-acc-2/#e-ctl-acc-147).

**Conditions**

- Initialize schedules on new-document load for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order and Quotation.
- Validation also calls generation for these types except invoice returns, which clear the schedule and exit.
- For point-of-sale Sales Invoice or any opening marked Yes clear the template and exit.
- Otherwise resolve missing party currency for a known party.
- Only for sales and purchase invoices subtract corresponding write-offs.
- Read upstream details and automatic terms setting for those invoices and Sales Order.

**Steps**

1. Initialize schedules on new-document load for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order and Quotation.
2. Validation also calls generation for these types except invoice returns, which clear the schedule and exit.
3. For point-of-sale Sales Invoice or any opening marked Yes clear the template and exit.
4. Otherwise resolve missing party currency for a known party.
5. Prefer bill, posting then transaction date and default missing due date to that basis.
6. Use nonzero rounded totals or grand totals independently.
7. Only for sales and purchase invoices subtract corresponding write-offs.
8. Read upstream details and automatic terms setting for those invoices and Sales Order.
9. These checks precede the advance adjustment in [E-CTL-ACC-147](/kb/rules/e-ctl-acc-2/#e-ctl-acc-147).

**Settings**

- Accounts Settings.`automatically_fetch_payment_terms` enables upstream schedules.

**Evidence** [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L3123–3133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3123-L3133) `AccountsController.set_payment_schedule`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-147"></a>

### E-CTL-ACC-147 · Schedule net totals

`calculation` · trigger `validate` · applies to Accounts transactions · confidence high

For validation use party currency from document or party lookup, prefer rounded to grand totals and deduct write-offs only on sales and purchase invoices. Both validation and generation deduct a nonzero `total_advance` from base if party currency equals company currency, otherwise from transaction total. Recompute only the opposite side at its grand total precision.

**Conditions**

- For validation use party currency from document or party lookup, prefer rounded to grand totals and deduct write-offs only on sales and purchase invoices.
- Both validation and generation deduct a nonzero `total_advance` from base if party currency equals company currency, otherwise from transaction total.
- Recompute only the opposite side at its grand total precision.

**Steps**

1. For validation use party currency from document or party lookup, prefer rounded to grand totals and deduct write-offs only on sales and purchase invoices.
2. Both validation and generation deduct a nonzero `total_advance` from base if party currency equals company currency, otherwise from transaction total.
3. Recompute only the opposite side at its grand total precision.

**Edge cases**

- Both validation and generation deduct a nonzero `total_advance` from base if party currency equals company currency, otherwise from transaction total.

**Formula**

Transaction = remaining base / `conversion_rate` for company advances. Base = remaining transaction × `conversion_rate` otherwise.

**Evidence** [accounts_controller.py L3123–3133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3123-L3133) `AccountsController.set_payment_schedule`; [accounts_controller.py L3380–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3407) `AccountsController.get_payment_schedule_grand_totals`; [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`

---

<a id="e-ctl-acc-148"></a>

### E-CTL-ACC-148 · Initial term rows

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation, Purchase Receipt · confidence high

Only for an empty schedule prefer automatic linked terms on sales and purchase invoices or Sales Order when enabled and eligible. If copied template is populated enable `ignore_default_payment_terms_template`. Otherwise, when no upstream fetch occurred, expand the selected template or append a single 100 percent row at the due date with both totals. Purchase Receipt skips this last fallback. Upstream eligibility requires the same populated reference throughout and a source template or schedule. Skip generation for opening Yes or a point-of-sale Sales Invoice.

**Conditions**

- Only for an empty schedule prefer automatic linked terms on sales and purchase invoices or Sales Order when enabled and eligible.
- If copied template is populated enable `ignore_default_payment_terms_template`.
- Otherwise, when no upstream fetch occurred, expand the selected template or append a single 100 percent row at the due date with both totals.
- Skip generation for opening Yes or a point-of-sale Sales Invoice.

**Steps**

1. Only for an empty schedule prefer automatic linked terms on sales and purchase invoices or Sales Order when enabled and eligible.
2. If copied template is populated enable `ignore_default_payment_terms_template`.
3. Otherwise, when no upstream fetch occurred, expand the selected template or append a single 100 percent row at the due date with both totals.
4. Purchase Receipt skips this last fallback.
5. Upstream eligibility requires the same populated reference throughout and a source template or schedule.
6. Skip generation for opening Yes or a point-of-sale Sales Invoice.

**Settings**

- Accounts Settings.`automatically_fetch_payment_terms` enables upstream schedules.

**Evidence** [accounts_controller.py L3135–3159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3135-L3159) `AccountsController.set_payment_schedule`; [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L3123–3133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3123-L3133) `AccountsController.set_payment_schedule`; [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-ctl-acc-149"></a>

### E-CTL-ACC-149 · Refresh schedule rows

`calculation` · trigger `validate` · applies to Accounts transactions · confidence high

When automatic fetch, template allocation and eligible upstream terms all hold, fetch again and mark `ignore_default_payment_terms_template`. Otherwise calculate both payments from a nonzero `invoice_portion` at each payment precision. For a zero portion retain payment and convert it at base payment precision. Refresh outstanding preserving settlements only when submitted and action differs from submit. Automatic copying requires `automatically_fetch_payment_terms` and the same populated upstream link on every row, with either a template or a stored schedule there. On this path only Sales Invoice, Purchase Invoice and Sales Order can enable automatic fetching.

**Conditions**

- When automatic fetch, template allocation and eligible upstream terms all hold, fetch again and mark `ignore_default_payment_terms_template`.
- Otherwise calculate both payments from a nonzero `invoice_portion` at each payment precision.
- For a zero portion retain payment and convert it at base payment precision.
- Refresh outstanding preserving settlements only when submitted and action differs from submit.
- Automatic copying requires `automatically_fetch_payment_terms` and the same populated upstream link on every row, with either a template or a stored schedule there.
- On this path only Sales Invoice, Purchase Invoice and Sales Order can enable automatic fetching.

**Steps**

1. When automatic fetch, template allocation and eligible upstream terms all hold, fetch again and mark `ignore_default_payment_terms_template`.
2. Otherwise calculate both payments from a nonzero `invoice_portion` at each payment precision.
3. For a zero portion retain payment and convert it at base payment precision.
4. Refresh outstanding preserving settlements only when submitted and action differs from submit.
5. Automatic copying requires `automatically_fetch_payment_terms` and the same populated upstream link on every row, with either a template or a stored schedule there.
6. On this path only Sales Invoice, Purchase Invoice and Sales Order can enable automatic fetching.

**Settings**

- Payment Terms Template.`allocate_payment_based_on_payment_terms` permits repeat fetch.
- Accounts Settings.`automatically_fetch_payment_terms` enables upstream schedules.

**Formula**

Each payment = corresponding total × `invoice_portion` / 100, or `base_payment_amount` = `payment_amount` × conversion rate for fixed terms.

**Evidence** [accounts_controller.py L3161–3188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3161-L3188) `AccountsController.set_payment_schedule`; [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-ctl-acc-150"></a>

### E-CTL-ACC-150 · Term balances

`calculation` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

When `keep_settled` is true subtract paid and discounted amounts in transaction currency and base paid plus converted discount in company currency. Otherwise retain full scheduled amounts. Round each result at its own outstanding precision.

**Conditions**

- When `keep_settled` is true subtract paid and discounted amounts in transaction currency and base paid plus converted discount in company currency.
- Otherwise retain full scheduled amounts.

**Steps**

1. When `keep_settled` is true subtract paid and discounted amounts in transaction currency and base paid plus converted discount in company currency.
2. Otherwise retain full scheduled amounts.
3. Round each result at its own outstanding precision.

**Edge cases**

- Otherwise retain full scheduled amounts.

**Formula**

outstanding = `payment_amount` − settled. `base_outstanding` = `base_payment_amount` − `base_settled`.

**Evidence** [accounts_controller.py L3190–3201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3190-L3201) `AccountsController.set_term_outstanding`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-151"></a>

### E-CTL-ACC-151 · Upstream term candidate

`defaulting` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Sales Invoice, Purchase Invoice, Sales Order · confidence high

Use the first item only. Sales Invoice reads `sales_order`, Purchase Invoice reads `purchase_order` and others read `prevdoc_docname` for Quotation. Return name, type and field or three nulls without items.

**Conditions**

- Use the first item only.
- Sales Invoice reads `sales_order`, Purchase Invoice reads `purchase_order` and others read `prevdoc_docname` for Quotation.
- Return name, type and field or three nulls without items.

**Steps**

1. Use the first item only.
2. Sales Invoice reads `sales_order`, Purchase Invoice reads `purchase_order` and others read `prevdoc_docname` for Quotation.
3. Return name, type and field or three nulls without items.

**Edge cases**

- Return name, type and field or three nulls without items.

**Evidence** [accounts_controller.py L3203–3218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3203-L3218) `AccountsController.get_order_details`

---

<a id="e-ctl-acc-152"></a>

### E-CTL-ACC-152 · Common source terms

`validation` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

Require a nonempty candidate and exact equality on the chosen link field across every item. Accept either a populated `payment_terms_template` on that source or any Payment Schedule row matching parent name alone.

**Conditions**

- Require a nonempty candidate and exact equality on the chosen link field across every item.
- Accept either a populated `payment_terms_template` on that source or any Payment Schedule row matching parent name alone.

**Evidence** [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-ctl-acc-153"></a>

### E-CTL-ACC-153 · Copy schedule dates

`defaulting` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

Replace the target schedule and template from the cached source. Copy each term, due date, portion, payment mode, description and discount type, value and date. In automatic mode recompute due dates with a basis and discount dates with both basis and nonzero discount from bill, posting or transaction date in priority order. Copy applicable bases and integer credit or validity intervals.

**Conditions**

- In automatic mode recompute due dates with a basis and discount dates with both basis and nonzero discount from bill, posting or transaction date in priority order.

**Steps**

1. Replace the target schedule and template from the cached source.
2. Copy each term, due date, portion, payment mode, description and discount type, value and date.
3. In automatic mode recompute due dates with a basis and discount dates with both basis and nonzero discount from bill, posting or transaction date in priority order.
4. Copy applicable bases and integer credit or validity intervals.

**Evidence** [accounts_controller.py L3242–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3242-L3276) `AccountsController.fetch_payment_terms_from_order`

---

<a id="e-ctl-acc-154"></a>

### E-CTL-ACC-154 · Scale inherited payments

`calculation` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

In automatic mode compute transaction and base portions at source row field precisions and initialize outstanding to transaction payment. For Amount discounts with a portion scale by new payment divided by old at payment precision or use zero when old payment is zero. In manual mode initially multiply source base payment by conversion rate and round at source base payment precision. For a manual row with a portion this step leaves transaction payment and outstanding unspecified. In either mode for absent portions use source payment for amount and outstanding and convert that amount for base. Always initialize base outstanding to base payment and append.

**Conditions**

- For Amount discounts with a portion scale by new payment divided by old at payment precision or use zero when old payment is zero.
- For a manual row with a portion this step leaves transaction payment and outstanding unspecified.
- In either mode for absent portions use source payment for amount and outstanding and convert that amount for base.

**Steps**

1. In automatic mode compute transaction and base portions at source row field precisions and initialize outstanding to transaction payment.
2. For Amount discounts with a portion scale by new payment divided by old at payment precision or use zero when old payment is zero.
3. In manual mode initially multiply source base payment by conversion rate and round at source base payment precision.
4. For a manual row with a portion this step leaves transaction payment and outstanding unspecified.
5. In either mode for absent portions use source payment for amount and outstanding and convert that amount for base.
6. Always initialize base outstanding to base payment and append.

**Formula**

Proportional payment = matching total × `invoice_portion` / 100. Fixed base = round(source payment × conversion rate, base payment precision).

**Evidence** [accounts_controller.py L3266–3314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3266-L3314) `AccountsController.fetch_payment_terms_from_order`

---

<a id="e-ctl-acc-155"></a>

### E-CTL-ACC-155 · Final maturity

`defaulting` · trigger `called-by:AccountsController.validate_invoice_documents_schedule` · applies to Accounts transactions · confidence high

Use the latest populated schedule due date as header `due_date`. Preserve the current date when none are supplied.

**Conditions**

- Preserve the current date when none are supplied.

**Edge cases**

- Preserve the current date when none are supplied.

**Evidence** [accounts_controller.py L3316–3319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3316-L3319) `AccountsController.set_due_date`

---

<a id="e-ctl-acc-156"></a>

### E-CTL-ACC-156 · Term date checks

`validation` · trigger `validate` · applies to Sales Invoice, Sales Order, Quotation, Purchase Invoice, Purchase Order · confidence high

Skip point-of-sale Sales Invoice. Clear `discount_date` for zero discounts and invoke the row date range check from discount to due date. For Sales Order and Quotation compare maturity with transaction date. Collect later occurrences of repeated due dates across the table.

**Conditions**

- Skip point-of-sale Sales Invoice.
- Clear `discount_date` for zero discounts and invoke the row date range check from discount to due date.
- For Sales Order and Quotation compare maturity with transaction date.
- Collect later occurrences of repeated due dates across the table.

**Steps**

1. Skip point-of-sale Sales Invoice.
2. Clear `discount_date` for zero discounts and invoke the row date range check from discount to due date.
3. For Sales Order and Quotation compare maturity with transaction date.
4. Collect later occurrences of repeated due dates across the table.

**Refused when**

- Reject an earlier maturity on those selling documents and identify its row.
- Reject repeated maturities together with dates and duplicate row indices.

**Edge cases**

- Skip point-of-sale Sales Invoice.
- Clear `discount_date` for zero discounts and invoke the row date range check from discount to due date.

**Evidence** [accounts_controller.py L3321–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3321-L3349) `AccountsController.validate_payment_schedule_dates`

---

<a id="e-ctl-acc-157"></a>

### E-CTL-ACC-157 · Schedule reconciliation

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Skip opening entries marked Yes, point-of-sale sales invoices and empty schedules. Sum each side after rounding individual payments at their own precision. Round each sum and expected total to matching grand total precision before comparing. Use the expected schedule totals after applicable invoice write-offs and party-side advances as detailed in [E-CTL-ACC-455](/kb/rules/e-ctl-acc-4/#e-ctl-acc-455).

**Conditions**

- Skip opening entries marked Yes, point-of-sale sales invoices and empty schedules.
- Sum each side after rounding individual payments at their own precision.
- Round each sum and expected total to matching grand total precision before comparing.
- Use the expected schedule totals after applicable invoice write-offs and party-side advances as detailed in [E-CTL-ACC-455](/kb/rules/e-ctl-acc-4/#e-ctl-acc-455).

**Steps**

1. Skip opening entries marked Yes, point-of-sale sales invoices and empty schedules.
2. Sum each side after rounding individual payments at their own precision.
3. Round each sum and expected total to matching grand total precision before comparing.
4. Use the expected schedule totals after applicable invoice write-offs and party-side advances as detailed in [E-CTL-ACC-455](/kb/rules/e-ctl-acc-4/#e-ctl-acc-455).

**Refused when**

- Reject if either absolute difference exceeds 0.1 and ask for schedule and invoice totals to agree.

**Evidence** [accounts_controller.py L3351–3378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3351-L3378) `AccountsController.validate_payment_schedule_amount`; [accounts_controller.py L3380–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3407) `AccountsController.get_payment_schedule_grand_totals`

---

<a id="e-ctl-acc-158"></a>

### E-CTL-ACC-158 · Rounding switch

`defaulting` · trigger `called-by:calculate_taxes_and_totals.set_rounded_total` · applies to Accounts transactions · confidence high

Prefer `disable_rounded_total` whenever its field exists, even if false. Otherwise use the global setting.

**Conditions**

- Prefer `disable_rounded_total` whenever its field exists, even if false.
- Otherwise use the global setting.

**Settings**

- Global Defaults.`disable_rounded_total` controls documents lacking the local switch.

**Edge cases**

- Otherwise use the global setting.

**Evidence** [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`

---

<a id="e-ctl-acc-159"></a>

### E-CTL-ACC-159 · Transfer offset

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

On internal transfers without `unrealized_profit_loss_account` use the cached company default. Preserve populated accounts and skip other transactions.

**Conditions**

- On internal transfers without `unrealized_profit_loss_account` use the cached company default.
- Preserve populated accounts and skip other transactions.

**Settings**

- Company.`unrealized_profit_loss_account` provides the transfer offset.

**Refused when**

- When the default is missing require an explicit account or company configuration.

**Edge cases**

- On internal transfers without `unrealized_profit_loss_account` use the cached company default.
- Preserve populated accounts and skip other transactions.

**Evidence** [accounts_controller.py L3415–3433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3415-L3433) `AccountsController.set_inter_company_account`

---

<a id="e-ctl-acc-160"></a>

### E-CTL-ACC-160 · Internal transfer definition

`validation` · trigger `called-by:AccountsController.disable_pricing_rule_on_internal_transfer` · applies to Accounts transactions · confidence high

Require `is_internal_customer` for Sales Invoice, Delivery Note or Sales Order or `is_internal_supplier` for Purchase Invoice, Purchase Receipt or Purchase Order. Also require `represents_company` equal to company. All other cases are external for this test.

**Conditions**

- Require `is_internal_customer` for Sales Invoice, Delivery Note or Sales Order or `is_internal_supplier` for Purchase Invoice, Purchase Receipt or Purchase Order.
- Also require `represents_company` equal to company.
- All other cases are external for this test.

**Steps**

1. Require `is_internal_customer` for Sales Invoice, Delivery Note or Sales Order or `is_internal_supplier` for Purchase Invoice, Purchase Receipt or Purchase Order.
2. Also require `represents_company` equal to company.
3. All other cases are external for this test.

**Evidence** [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-ctl-acc-161"></a>

### E-CTL-ACC-161 · Common party eligibility

`automation` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

Only for sales and purchase invoices with common party accounting enabled look up Party Link by secondary role and party. Start reconciliation with the returned primary role and party only for a match and nonzero outstanding.

**Conditions**

- Only for sales and purchase invoices with common party accounting enabled look up Party Link by secondary role and party.
- Start reconciliation with the returned primary role and party only for a match and nonzero outstanding.

**Settings**

- Accounts Settings.`enable_common_party_accounting` activates this flow.

**Evidence** [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

---

<a id="e-ctl-acc-162"></a>

### E-CTL-ACC-162 · Dual party journal

`defaulting` · trigger `on_submit` · applies to Accounts transactions · confidence high

Resolve each party account and currency. Prepare a system-generated journal on invoice date in the invoice company. Reference the invoice on the secondary row and mark the primary as an advance except on returns. Give both the document or company default cost center and all active header dimensions.

**Conditions**

- Prepare a system-generated journal on invoice date in the invoice company.
- Reference the invoice on the secondary row and mark the primary as an advance except on returns.
- Give both the document or company default cost center and all active header dimensions.

**Steps**

1. Resolve each party account and currency.
2. Prepare a system-generated journal on invoice date in the invoice company.
3. Reference the invoice on the secondary row and mark the primary as an advance except on returns.
4. Give both the document or company default cost center and all active header dimensions.

**Edge cases**

- Reference the invoice on the secondary row and mark the primary as an advance except on returns.

**Evidence** [accounts_controller.py L3471–3518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3518) `AccountsController.create_advance_and_reconcile`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

---

<a id="e-ctl-acc-163"></a>

### E-CTL-ACC-163 · Dual party settlement

`posting` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

Require enabled common-party accounting, a linked secondary party and nonzero invoice outstanding. Use the invoice reference on the secondary and mark the primary as an advance only on nonreturns. Apply active dimensions and the document or default center to both. Use absolute outstanding. Credit secondary for ordinary Sales Invoice or purchase return and debit otherwise. Post the opposite side to primary. If either currency differs from company use posting-date rates with unity for equal currencies, storing each account-to-company rate. With both currencies domestic, set only the corresponding account-currency amounts to absolute outstanding here, leaving company amounts unset. Append secondary then primary and save and submit the journal.

**Conditions**

- Require enabled common-party accounting, a linked secondary party and nonzero invoice outstanding.
- Use the invoice reference on the secondary and mark the primary as an advance only on nonreturns.
- Credit secondary for ordinary Sales Invoice or purchase return and debit otherwise.
- If either currency differs from company use posting-date rates with unity for equal currencies, storing each account-to-company rate.
- With both currencies domestic, set only the corresponding account-currency amounts to absolute outstanding here, leaving company amounts unset.

**Steps**

1. Require enabled common-party accounting, a linked secondary party and nonzero invoice outstanding.
2. Use the invoice reference on the secondary and mark the primary as an advance only on nonreturns.
3. Apply active dimensions and the document or default center to both.
4. Use absolute outstanding.
5. Credit secondary for ordinary Sales Invoice or purchase return and debit otherwise.
6. Post the opposite side to primary.
7. If either currency differs from company use posting-date rates with unity for equal currencies, storing each account-to-company rate.
8. With both currencies domestic, set only the corresponding account-currency amounts to absolute outstanding here, leaving company amounts unset.
9. Append secondary then primary and save and submit the journal.

**Settings**

- Accounts Settings.`enable_common_party_accounting` activates this flow.

**Formula**

Company amount = absolute outstanding × secondary-to-company rate. Primary account amount = absolute outstanding × secondary-to-primary rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Primary on standard sales and purchase returns, secondary otherwise | Secondary on standard sales and purchase returns, primary otherwise | Absolute outstanding in each corresponding currency | Cancellation invokes common party journal cleanup. |

**Evidence** [accounts_controller.py L3520–3567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3520-L3567) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [accounts_controller.py L3471–3518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3518) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L4556–4564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4556-L4564) `_set_je_amounts`

---

<a id="e-ctl-acc-164"></a>

### E-CTL-ACC-164 · Conversion integrity

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Require a company default currency and a truthy `conversion_rate`. With equal currencies require numeric unity. With different currencies unity causes a warning only.

**Conditions**

- Require a company default currency and a truthy `conversion_rate`.
- With equal currencies require numeric unity.
- With different currencies unity causes a warning only.

**Steps**

1. Require a company default currency and a truthy `conversion_rate`.
2. With equal currencies require numeric unity.
3. With different currencies unity causes a warning only.

**Refused when**

- Reject a missing company currency and request configuration.
- Reject an absent or zero exchange rate.
- Reject a nonunit rate when document and company currencies match.

**Evidence** [accounts_controller.py L3569–3583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3569-L3583) `AccountsController.check_conversion_rate`

---

<a id="e-ctl-acc-165"></a>

### E-CTL-ACC-165 · Asset book choice

`validation` · trigger `called-by:AccountsController.check_finance_books` · applies to Accounts transactions · confidence high

Only when the asset has multiple finance books and its first book is populated require `finance_book` on either item or header.

**Conditions**

- Only when the asset has multiple finance books and its first book is populated require `finance_book` on either item or header.

**Refused when**

- If both are missing request a book and identify the item and row.

**Evidence** [accounts_controller.py L3585–3594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3585-L3594) `AccountsController.check_finance_books`

---

<a id="e-ctl-acc-166"></a>

### E-CTL-ACC-166 · Detect accounting edits

`validation` · trigger `on_update_after_submit` · applies to Accounts transactions · confidence high

Extend the supplied parent comparison list with accounting dimensions, `cost_center` and project. Compare to the before-save snapshot, returning true at the first difference. Otherwise check each specified child table using its field list and return false only if none changed.

**Conditions**

- Extend the supplied parent comparison list with accounting dimensions, `cost_center` and project.
- Compare to the before-save snapshot, returning true at the first difference.
- Otherwise check each specified child table using its field list and return false only if none changed.

**Steps**

1. Extend the supplied parent comparison list with accounting dimensions, `cost_center` and project.
2. Compare to the before-save snapshot, returning true at the first difference.
3. Otherwise check each specified child table using its field list and return false only if none changed.

**Edge cases**

- Otherwise check each specified child table using its field list and return false only if none changed.

**Evidence** [accounts_controller.py L3596–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3614) `AccountsController.check_if_fields_updated`

---

<a id="e-ctl-acc-167"></a>

### E-CTL-ACC-167 · Request accounting repost

`automation` · trigger `on_update_after_submit` · applies to Accounts transactions · confidence high

Create a Repost Accounting Ledger for the company with this single voucher type and number. Ignore permissions, insert and submit.

**Conditions**

- Create a Repost Accounting Ledger for the company with this single voucher type and number.
- Ignore permissions, insert and submit.

**Evidence** [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`

---

<a id="e-ctl-acc-168"></a>

### E-CTL-ACC-168 · Advance document hooks

`defaulting` · trigger `called-by:AccountsController._remove_advance_payment_ledger_entries` · applies to Sales Order, Purchase Order · confidence high

Use the requested payment type hook or an empty list. Without a type concatenate receivable then payable lists. The application registers Sales Order and Purchase Order respectively.

**Conditions**

- Use the requested payment type hook or an empty list.
- Without a type concatenate receivable then payable lists.

**Steps**

1. Use the requested payment type hook or an empty list.
2. Without a type concatenate receivable then payable lists.
3. The application registers Sales Order and Purchase Order respectively.

**Edge cases**

- Use the requested payment type hook or an empty list.
- Without a type concatenate receivable then payable lists.

**Evidence** [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-ctl-acc-169"></a>

### E-CTL-ACC-169 · Annotate ledger currency

`state` · trigger `called-by:get_gl_entries` · applies to Accounts transactions · confidence high

Overwrite each ledger row with document transaction currency and conversion rate falling back to unity when falsy.

**Conditions**

- Overwrite each ledger row with document transaction currency and conversion rate falling back to unity when falsy.

**Evidence** [accounts_controller.py L3627–3630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3627-L3630) `AccountsController.set_transaction_currency_and_rate_in_gl_map`

---

<a id="e-ctl-acc-170"></a>

### E-CTL-ACC-170 · Drop mapped discounts

`state` · trigger `called-by:TransactionBase.process_item_selection` · applies to Accounts transactions · confidence high

Any nonzero `mapped_additional_discount_amount` marks a mapped document. Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains. Cash treatment requires both `is_cash_or_non_trade_discount` and `discount_amount`.

**Conditions**

- Any nonzero `mapped_additional_discount_amount` marks a mapped document.
- Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains.
- Cash treatment requires both `is_cash_or_non_trade_discount` and `discount_amount`.

**Steps**

1. Any nonzero `mapped_additional_discount_amount` marks a mapped document.
2. Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains.
3. Cash treatment requires both `is_cash_or_non_trade_discount` and `discount_amount`.

**Edge cases**

- Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains.

**Evidence** [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3637–3638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3637-L3638) `AccountsController.has_cash_discount`; [accounts_controller.py L3640–3642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3640-L3642) `AccountsController.drop_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`

---

<a id="e-ctl-acc-171"></a>

### E-CTL-ACC-171 · Manual discount edits

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Without a previous version do nothing. A change to `apply_discount_on`, `additional_discount_percentage` or `discount_amount` clears every current mapping if mappings exist, except for derived headers. A derived header uses Net Total, zero percentage and a discount equal to summed distributed amounts after rounding both sides at header precision. If the previous document had mappings and header stayed unchanged zero the header discount only if no current mapping remains.

**Conditions**

- Without a previous version do nothing.
- A change to `apply_discount_on`, `additional_discount_percentage` or `discount_amount` clears every current mapping if mappings exist, except for derived headers.
- A derived header uses Net Total, zero percentage and a discount equal to summed distributed amounts after rounding both sides at header precision.
- If the previous document had mappings and header stayed unchanged zero the header discount only if no current mapping remains.

**Steps**

1. Without a previous version do nothing.
2. A change to `apply_discount_on`, `additional_discount_percentage` or `discount_amount` clears every current mapping if mappings exist, except for derived headers.
3. A derived header uses Net Total, zero percentage and a discount equal to summed distributed amounts after rounding both sides at header precision.
4. If the previous document had mappings and header stayed unchanged zero the header discount only if no current mapping remains.

**Evidence** [accounts_controller.py L3658–3668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3658-L3668) `AccountsController.sync_mapped_discount_with_header`; [accounts_controller.py L3649–3656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3649-L3656) `AccountsController.is_discount_header_derived`; [accounts_controller.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L133-L133) `<module>`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`

---

<a id="e-ctl-acc-172"></a>

### E-CTL-ACC-172 · Same-side mapping

`validation` · trigger `called-by:AccountsController.before_mapping` · applies to Accounts transactions · confidence high

Require both types in the purchase set comprising Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, or both in the sales set comprising Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice.

**Conditions**

- Require both types in the purchase set comprising Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, or both in the sales set comprising Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice.

**Evidence** [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

---

<a id="e-ctl-acc-173"></a>

### E-CTL-ACC-173 · Prepare mixed discounts

`state` · trigger `before_mapping` · applies to Accounts transactions · confidence high

Only with existing items and a same-side source protect an existing cash discount first. Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis. For differences calculate totals, move discounts onto items and remember the old item count.

**Conditions**

- Only with existing items and a same-side source protect an existing cash discount first.
- Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis.
- For differences calculate totals, move discounts onto items and remember the old item count.

**Steps**

1. Only with existing items and a same-side source protect an existing cash discount first.
2. Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis.
3. For differences calculate totals, move discounts onto items and remember the old item count.

**Edge cases**

- Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis.

**Evidence** [accounts_controller.py L3676–3685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3676-L3685) `AccountsController.before_mapping`; [accounts_controller.py L3709–3718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3709-L3718) `AccountsController.has_different_discount`

---

<a id="e-ctl-acc-174"></a>

### E-CTL-ACC-174 · Cash combination restriction

`validation` · trigger `called-by:AccountsController.before_mapping` · applies to Accounts transactions · confidence high

When preserving a target cash discount store its basis, additional percentage and amount in `mapped_cash_discount` only if the source has neither discount amount nor mapped discount.

**Conditions**

- When preserving a target cash discount store its basis, additional percentage and amount in `mapped_cash_discount` only if the source has neither discount amount nor mapped discount.

**Refused when**

- Reject a discounted source and identify the document whose discount cannot be combined.

**Evidence** [accounts_controller.py L3698–3707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3698-L3707) `AccountsController.keep_cash_discount`; [accounts_controller.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L133-L133) `<module>`

---

<a id="e-ctl-acc-175"></a>

### E-CTL-ACC-175 · Complete discount mapping

`state` · trigger `after_mapping` · applies to Accounts transactions · confidence high

Consume both temporary flags. Restore saved cash fields and recalculate first if available. Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Conditions**

- Consume both temporary flags.
- Restore saved cash fields and recalculate first if available.
- Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Steps**

1. Consume both temporary flags.
2. Restore saved cash fields and recalculate first if available.
3. Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Edge cases**

- Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Evidence** [accounts_controller.py L3687–3696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3687-L3696) `AccountsController.after_mapping`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-176"></a>

### E-CTL-ACC-176 · Isolate appended items

`state` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

If the item count stayed equal clear additional percentage and amount. Otherwise temporarily keep only appended rows, copy source discount fields, adjust mapped amount, recalculate and move discount to items. Restore the old prefix even on failure. Recalculate the full document after successful processing.

**Conditions**

- If the item count stayed equal clear additional percentage and amount.
- Otherwise temporarily keep only appended rows, copy source discount fields, adjust mapped amount, recalculate and move discount to items.
- Restore the old prefix even on failure.
- Recalculate the full document after successful processing.

**Steps**

1. If the item count stayed equal clear additional percentage and amount.
2. Otherwise temporarily keep only appended rows, copy source discount fields, adjust mapped amount, recalculate and move discount to items.
3. Restore the old prefix even on failure.
4. Recalculate the full document after successful processing.

**Edge cases**

- Otherwise temporarily keep only appended rows, copy source discount fields, adjust mapped amount, recalculate and move discount to items.

**Evidence** [accounts_controller.py L3720–3730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3720-L3730) `AccountsController.apply_source_discount_to_mapped_items`; [accounts_controller.py L3733–3739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3733-L3739) `AccountsController.mapped_items_only`; [accounts_controller.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L133-L133) `<module>`

---

<a id="e-ctl-acc-177"></a>

### E-CTL-ACC-177 · Preserve per-unit discount

`calculation` · trigger `called-by:AccountsController.before_mapping` · applies to Accounts transactions · confidence high

Only with a nonzero header discount and no existing mapping assign per-stock-unit discounts on rows with nonzero stock quantity. Leave other rows unchanged. Use quantity times conversion factor, treating a missing or zero factor as unity.

**Conditions**

- Only with a nonzero header discount and no existing mapping assign per-stock-unit discounts on rows with nonzero stock quantity.

**Steps**

1. Only with a nonzero header discount and no existing mapping assign per-stock-unit discounts on rows with nonzero stock quantity.
2. Leave other rows unchanged.
3. Use quantity times conversion factor, treating a missing or zero factor as unity.

**Formula**

`mapped_additional_discount_amount` = `distributed_discount_amount` / stock quantity rounded at mapped field precision.

**Evidence** [accounts_controller.py L3741–3751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3741-L3751) `AccountsController.move_additional_discount_to_items`; [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`

---

<a id="e-ctl-acc-178"></a>

### E-CTL-ACC-178 · Fixed discount mapping scope

`validation` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount. When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount. Otherwise preserve the header in this branch. Recalculate taxes and totals and exit in either case. For unmapped sources always skip a populated additional percentage. Also skip same-type targets unless marked as returns.

**Conditions**

- Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount.
- When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount.
- Otherwise preserve the header in this branch.
- For unmapped sources always skip a populated additional percentage.
- Also skip same-type targets unless marked as returns.

**Steps**

1. Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount.
2. When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount.
3. Otherwise preserve the header in this branch.
4. Recalculate taxes and totals and exit in either case.
5. For unmapped sources always skip a populated additional percentage.
6. Also skip same-type targets unless marked as returns.

**Evidence** [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-179"></a>

### E-CTL-ACC-179 · Prior header consumption

`calculation` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount. Skip mapped or percentage sources and same-type nonreturns. Resolve the child table from the target items field. Sum nonzero discounts on submitted targets. For same-type returns restrict to returns against the source. Otherwise find the first standard child Link to the source type and stop if absent. Include distinct linked parents excluding any parent with a nonzero mapped item discount.

**Conditions**

- Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount.
- Skip mapped or percentage sources and same-type nonreturns.
- Sum nonzero discounts on submitted targets.
- For same-type returns restrict to returns against the source.
- Otherwise find the first standard child Link to the source type and stop if absent.
- Include distinct linked parents excluding any parent with a nonzero mapped item discount.

**Steps**

1. Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount.
2. Skip mapped or percentage sources and same-type nonreturns.
3. Resolve the child table from the target items field.
4. Sum nonzero discounts on submitted targets.
5. For same-type returns restrict to returns against the source.
6. Otherwise find the first standard child Link to the source type and stop if absent.
7. Include distinct linked parents excluding any parent with a nonzero mapped item discount.

**Formula**

Consumption = sum of eligible submitted header `discount_amount`.

**Evidence** [accounts_controller.py L3791–3833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3791-L3833) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

---

<a id="e-ctl-acc-180"></a>

### E-CTL-ACC-180 · Remaining mapped discount

`calculation` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

After the eligibility and selection checks in [E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178) and [E-CTL-ACC-179](/kb/rules/e-ctl-acc-2/#e-ctl-acc-179), stop if the query returns no row. Convert the first sum to a number, using zero for null. Only a marked same-type return negates prior consumption and omits item consumption. For every other eligible mapping, including different-type returns, add prior linked item consumption calculated under [E-CTL-ACC-181](/kb/rules/e-ctl-acc-2/#e-ctl-acc-181). Leave the target unchanged for zero combined usage. Subtract adjusted usage from the source discount and floor at zero. Negate a nonzero remainder only for a same-type return, then round at target discount precision, store even zero and recalculate taxes and totals.

**Conditions**

- After the eligibility and selection checks in [E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178) and [E-CTL-ACC-179](/kb/rules/e-ctl-acc-2/#e-ctl-acc-179), stop if the query returns no row.
- Convert the first sum to a number, using zero for null.
- Only a marked same-type return negates prior consumption and omits item consumption.
- For every other eligible mapping, including different-type returns, add prior linked item consumption calculated under [E-CTL-ACC-181](/kb/rules/e-ctl-acc-2/#e-ctl-acc-181).
- Leave the target unchanged for zero combined usage.
- Negate a nonzero remainder only for a same-type return, then round at target discount precision, store even zero and recalculate taxes and totals.

**Steps**

1. After the eligibility and selection checks in [E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178) and [E-CTL-ACC-179](/kb/rules/e-ctl-acc-2/#e-ctl-acc-179), stop if the query returns no row.
2. Convert the first sum to a number, using zero for null.
3. Only a marked same-type return negates prior consumption and omits item consumption.
4. For every other eligible mapping, including different-type returns, add prior linked item consumption calculated under [E-CTL-ACC-181](/kb/rules/e-ctl-acc-2/#e-ctl-acc-181).
5. Leave the target unchanged for zero combined usage.
6. Subtract adjusted usage from the source discount and floor at zero.
7. Negate a nonzero remainder only for a same-type return, then round at target discount precision, store even zero and recalculate taxes and totals.

**Formula**

Before field rounding, the result is the return sign times max(source `discount_amount` − adjusted use, 0).

**Evidence** [accounts_controller.py L3835–3855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3835-L3855) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3791–3833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3791-L3833) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [accounts_controller.py L3857–3878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3857-L3878) `AccountsController.get_mapped_discount_applied`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-181"></a>

### E-CTL-ACC-181 · Previous mapped consumption

`calculation` · trigger `called-by:AccountsController.set_discount_amount_after_mapping` · applies to Accounts transactions · confidence high

Sum nonzero mapped discounts on submitted child rows linked through the selected source field. If source distributed sum is zero return the sum directly. Otherwise scale by the header to distributed ratio.

**Conditions**

- Sum nonzero mapped discounts on submitted child rows linked through the selected source field.
- If source distributed sum is zero return the sum directly.
- Otherwise scale by the header to distributed ratio.

**Steps**

1. Sum nonzero mapped discounts on submitted child rows linked through the selected source field.
2. If source distributed sum is zero return the sum directly.
3. Otherwise scale by the header to distributed ratio.

**Edge cases**

- If source distributed sum is zero return the sum directly.
- Otherwise scale by the header to distributed ratio.

**Formula**

Applied = sum(`mapped_additional_discount_amount` × `qty` × `conversion_factor`) × source `discount_amount` / sum of source `distributed_discount_amount` when denominator is nonzero.

**Evidence** [accounts_controller.py L3857–3878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3857-L3878) `AccountsController.get_mapped_discount_applied`

---

<a id="e-ctl-acc-182"></a>

### E-CTL-ACC-182 · Account tax lookup

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_tax_rate` · applies to Accounts transactions · confidence high

Require select access when the user has only select permission on Account, otherwise read access on the named account. Return cached `tax_rate` and `account_name`.

**Conditions**

- Require select access when the user has only select permission on Account, otherwise read access on the named account.
- Return cached `tax_rate` and `account_name`.

**Refused when**

- Deny the lookup when the selected permission fails.

**Edge cases**

- Require select access when the user has only select permission on Account, otherwise read access on the named account.
- Return cached `tax_rate` and `account_name`.

**Evidence** [accounts_controller.py L3882–3887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3882-L3887) `get_tax_rate`

---

<a id="e-ctl-acc-183"></a>

### E-CTL-ACC-183 · Restrict tax master types

`permission` · trigger `called-by:_get_default_taxes_and_charges` · applies to Accounts transactions · confidence high

Only Sales Taxes and Charges Template and Purchase Taxes and Charges Template are valid master types. The name argument does not constrain this test.

**Conditions**

- Only Sales Taxes and Charges Template and Purchase Taxes and Charges Template are valid master types.

**Refused when**

- Reject any other type with a permission error identifying an invalid tax master.

**Evidence** [accounts_controller.py L3895–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3895-L3902) `validate_tax_master`; [accounts_controller.py L3892–3892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3892-L3892) `<module>`

---

<a id="e-ctl-acc-184"></a>

### E-CTL-ACC-184 · Default template access

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_default_taxes_and_charges` · applies to Accounts transactions · confidence high

Resolve default taxes first. Require select permission on a returned template identity before returning the response. Skip this test for empty results.

**Conditions**

- Require select permission on a returned template identity before returning the response.
- Skip this test for empty results.

**Refused when**

- Deny a default template the caller cannot select.

**Edge cases**

- Skip this test for empty results.

**Evidence** [accounts_controller.py L3906–3910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3906-L3910) `get_default_taxes_and_charges`

---

<a id="e-ctl-acc-185"></a>

### E-CTL-ACC-185 · Company tax replacement

`defaulting` · trigger `called-by:get_default_taxes_and_charges` · applies to Accounts transactions · confidence high

Return an empty mapping without company. Otherwise validate master type and return no replacement if the supplied template already belongs to that company. Else return the company default identified by `is_default` and its tax rows.

**Conditions**

- Return an empty mapping without company.
- Otherwise validate master type and return no replacement if the supplied template already belongs to that company.
- Else return the company default identified by `is_default` and its tax rows.

**Steps**

1. Return an empty mapping without company.
2. Otherwise validate master type and return no replacement if the supplied template already belongs to that company.
3. Else return the company default identified by `is_default` and its tax rows.

**Edge cases**

- Return an empty mapping without company.
- Otherwise validate master type and return no replacement if the supplied template already belongs to that company.
- Else return the company default identified by `is_default` and its tax rows.

**Evidence** [accounts_controller.py L3913–3929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3913-L3929) `_get_default_taxes_and_charges`; [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`

---

<a id="e-ctl-acc-186"></a>

### E-CTL-ACC-186 · Explicit template access

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_taxes_and_charges` · applies to Accounts transactions · confidence high

For a populated master name require select permission before fetching template rows. An empty name bypasses permission lookup.

**Conditions**

- For a populated master name require select permission before fetching template rows.
- An empty name bypasses permission lookup.

**Refused when**

- Refuse a named template without select access.

**Edge cases**

- An empty name bypasses permission lookup.

**Evidence** [accounts_controller.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3933-L3936) `get_taxes_and_charges`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-187"></a>

### E-CTL-ACC-187 · Copy tax children

`defaulting` · trigger `called-by:get_taxes_and_charges` · applies to Accounts transactions · confidence high

Without a name return no result. Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Conditions**

- Without a name return no result.
- Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Steps**

1. Without a name return no result.
2. Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Edge cases**

- Without a name return no result.
- Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Evidence** [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [__init__.py L86–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L86-L98) `<module>`

---

<a id="e-ctl-acc-188"></a>

### E-CTL-ACC-188 · Required exchange factor

`validation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Accounts transactions · confidence high

Check the supplied rate for truthiness using the company default currency for the diagnostic. No sign check occurs here.

**Conditions**

- Check the supplied rate for truthiness using the company default currency for the diagnostic.

**Refused when**

- For zero or missing rates request the labeled rate and suggest an exchange record for that pair.

**Evidence** [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

---

<a id="e-ctl-acc-189"></a>

### E-CTL-ACC-189 · Direct charge reference

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes` · applies to Accounts transactions · confidence high

Actual, On Net Total and On Paid Amount do not accept a populated `row_id`. After validation clear the rate on Actual charges.

**Conditions**

- Actual, On Net Total and On Paid Amount do not accept a populated `row_id`.
- After validation clear the rate on Actual charges.

**Refused when**

- Reject a supplied reference and explain that it belongs on dependent charges.

**Evidence** [accounts_controller.py L3975–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3975-L3979) `validate_taxes_and_charges`; [accounts_controller.py L3996–3997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3996-L3997) `validate_taxes_and_charges`

---

<a id="e-ctl-acc-190"></a>

### E-CTL-ACC-190 · Dependent tax order

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes` · applies to Accounts transactions · confidence high

On Previous Row Amount and On Previous Row Total require a populated earlier `row_id`. Compare integer indices without a separate positive lower bound.

**Conditions**

- On Previous Row Amount and On Previous Row Total require a populated earlier `row_id`.
- Compare integer indices without a separate positive lower bound.

**Refused when**

- Reject either dependent type on the first row.
- On later rows reject an absent reference and identify the row and table.
- Refuse a reference at or after the current row.

**Edge cases**

- Compare integer indices without a separate positive lower bound.

**Evidence** [accounts_controller.py L3980–3994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3980-L3994) `validate_taxes_and_charges`

---

<a id="e-ctl-acc-191"></a>

### E-CTL-ACC-191 · Posting account validity

`validation` · trigger `called-by:valdiate_taxes_and_charges_template` · applies to Accounts transactions · confidence high

Check the cached company of the given account before checking group status. Include supplied context and row in diagnostics.

**Conditions**

- Check the cached company of the given account before checking group status.

**Steps**

1. Check the cached company of the given account before checking group status.
2. Include supplied context and row in diagnostics.

**Refused when**

- Reject an account outside the given company.
- Reject a group and request an individual account.

**Evidence** [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`

---

<a id="e-ctl-acc-192"></a>

### E-CTL-ACC-192 · Exclude party accounts

`validation` · trigger `called-by:AccountsController.validate_tax_account_company` · applies to Accounts transactions · confidence high

Read the cached account type. Only Receivable and Payable are excluded by this test.

**Conditions**

- Only Receivable and Payable are excluded by this test.

**Refused when**

- Reject either party type for the requested context and request another account for the row.

**Evidence** [accounts_controller.py L4019–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4027) `validate_account_is_not_party_account`

---

<a id="e-ctl-acc-193"></a>

### E-CTL-ACC-193 · Tax cost center

`validation` · trigger `called-by:valdiate_taxes_and_charges_template` · applies to Accounts transactions · confidence high

Ignore a missing `cost_center`. Otherwise require its cached company to match the document company.

**Conditions**

- Ignore a missing `cost_center`.
- Otherwise require its cached company to match the document company.

**Refused when**

- Reject a mismatch identifying row, center and company.

**Edge cases**

- Ignore a missing `cost_center`.
- Otherwise require its cached company to match the document company.

**Evidence** [accounts_controller.py L4030–4042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4030-L4042) `validate_cost_center`

---

<a id="e-ctl-acc-194"></a>

### E-CTL-ACC-194 · Inclusive fixed charge

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes` · applies to Accounts transactions · confidence high

Only check rows whose `included_in_print_rate` is numerically enabled. Fixed Actual charges must remain exclusive.

**Conditions**

- Only check rows whose `included_in_print_rate` is numerically enabled.
- Fixed Actual charges must remain exclusive.

**Refused when**

- Reject an inclusive Actual row and identify its index.

**Evidence** [accounts_controller.py L4045–4045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4045-L4045) `validate_inclusive_tax`; [accounts_controller.py L4053–4060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4053-L4060) `validate_inclusive_tax`

**Tests cited** `TestSalesInvoice.test_inclusive_rate_validations`

---

<a id="e-ctl-acc-195"></a>

### E-CTL-ACC-195 · Inclusive prerequisites

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes` · applies to Accounts transactions · confidence high

For inclusive On Previous Row Amount require inclusion on the referenced row. For inclusive On Previous Row Total require inclusion on every row through the reference. Then disallow category Valuation for inclusive taxes.

**Conditions**

- For inclusive On Previous Row Amount require inclusion on the referenced row.
- For inclusive On Previous Row Total require inclusion on every row through the reference.
- Then disallow category Valuation for inclusive taxes.

**Steps**

1. For inclusive On Previous Row Amount require inclusion on the referenced row.
2. For inclusive On Previous Row Total require inclusion on every row through the reference.
3. Then disallow category Valuation for inclusive taxes.

**Refused when**

- When a prerequisite fails report the dependent row and required row or range.
- Reject inclusive valuation-only charges.

**Evidence** [accounts_controller.py L4061–4072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4061-L4072) `validate_inclusive_tax`; [accounts_controller.py L4046–4051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4046-L4051) `validate_inclusive_tax._on_previous_row_error`; [accounts_controller.py L4053–4053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4053-L4053) `validate_inclusive_tax`

**Tests cited** `TestSalesInvoice.test_inclusive_rate_validations`

---

<a id="e-ctl-acc-196"></a>

### E-CTL-ACC-196 · Valuation deduction exception

`validation` · trigger `called-by:BuyingController.validate_deduct_with_valuation_taxes` · applies to Accounts transactions · confidence high

A tax with category Valuation and direction Deduct requires an explicitly allowed account. The general check defaults to an empty set of accounts. On buying documents the controller allows an account if a non-draft purchase tax row on any identified source already uses that combination. Other tax combinations bypass the restriction. Use populated item purchase order, receipt, invoice and supplier quotation links plus amendment, return and Auto Repeat source names. Match tax parents by name alone, including cancelled rows.

**Conditions**

- A tax with category Valuation and direction Deduct requires an explicitly allowed account.
- On buying documents the controller allows an account if a non-draft purchase tax row on any identified source already uses that combination.

**Steps**

1. A tax with category Valuation and direction Deduct requires an explicitly allowed account.
2. The general check defaults to an empty set of accounts.
3. On buying documents the controller allows an account if a non-draft purchase tax row on any identified source already uses that combination.
4. Other tax combinations bypass the restriction.
5. Use populated item purchase order, receipt, invoice and supplier quotation links plus amendment, return and Auto Repeat source names.
6. Match tax parents by name alone, including cancelled rows.

**Refused when**

- Reject an unauthorized combination and identify the valuation row.

**Evidence** [accounts_controller.py L4079–4093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4079-L4093) `validate_deduct_with_valuation_category`; [accounts_controller.py L4075–4076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4076) `is_deduct_with_valuation`; [buying_controller.py L641–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L641-L644) `BuyingController.validate_deduct_with_valuation_taxes`; [buying_controller.py L646–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L646-L652) `BuyingController.get_deduct_with_valuation_source_names`; [buying_controller.py L654–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L654-L672) `BuyingController.get_deduct_with_valuation_heads_from_source`

---

<a id="e-ctl-acc-197"></a>

### E-CTL-ACC-197 · Ledger account amounts

`calculation` · trigger `called-by:AccountsController.get_gl_dict` · applies to Accounts transactions · confidence high

Within the ledger builder, convert only populated accounts outside Journal Entry, Payment Entry and Period Closing Voucher. Use a truthy supplied transaction exchange rate before the document rate. Require a conversion rate whenever account currency differs from company currency, even if amounts exist. Record account currency. Independently fill a zero account debit or credit when its company amount is nonzero. Preserve nonzero supplied values.

**Conditions**

- Within the ledger builder, convert only populated accounts outside Journal Entry, Payment Entry and Period Closing Voucher.
- Use a truthy supplied transaction exchange rate before the document rate.
- Require a conversion rate whenever account currency differs from company currency, even if amounts exist.
- Independently fill a zero account debit or credit when its company amount is nonzero.

**Steps**

1. Within the ledger builder, convert only populated accounts outside Journal Entry, Payment Entry and Period Closing Voucher.
2. Use a truthy supplied transaction exchange rate before the document rate.
3. Require a conversion rate whenever account currency differs from company currency, even if amounts exist.
4. Record account currency.
5. Independently fill a zero account debit or credit when its company amount is nonzero.
6. Preserve nonzero supplied values.

**Refused when**

- Reject a foreign account without a rate and identify its currency.

**Formula**

Account side = company side for equal currencies, otherwise round(company side / `conversion_rate`, 2 decimal places).

**Evidence** [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`; [accounts_controller.py L1743–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1766) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-198"></a>

### E-CTL-ACC-198 · Journal advances

`defaulting` · trigger `called-by:AccountsController.get_advance_entries` · applies to Accounts transactions · confidence high

Join submitted journals to advance rows marked Yes matching party type, party and candidate accounts. Require positive account credit for Customer or positive account debit otherwise. Accept null or blank references if including unallocated rows and matching order type and names when orders exist, combining alternatives by union. If neither alternative exists omit reference filtering. Return journal identity, remark, requested amount, row, order and exchange rate sorted by posting date.

**Conditions**

- Require positive account credit for Customer or positive account debit otherwise.
- Accept null or blank references if including unallocated rows and matching order type and names when orders exist, combining alternatives by union.
- If neither alternative exists omit reference filtering.
- Return journal identity, remark, requested amount, row, order and exchange rate sorted by posting date.

**Steps**

1. Join submitted journals to advance rows marked Yes matching party type, party and candidate accounts.
2. Require positive account credit for Customer or positive account debit otherwise.
3. Accept null or blank references if including unallocated rows and matching order type and names when orders exist, combining alternatives by union.
4. If neither alternative exists omit reference filtering.
5. Return journal identity, remark, requested amount, row, order and exchange rate sorted by posting date.

**Edge cases**

- Require positive account credit for Customer or positive account debit otherwise.
- Accept null or blank references if including unallocated rows and matching order type and names when orders exist, combining alternatives by union.
- Return journal identity, remark, requested amount, row, order and exchange rate sorted by posting date.

**Evidence** [accounts_controller.py L4120–4175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4120-L4175) `get_advance_journal_entries`

---

<a id="e-ctl-acc-199"></a>

### E-CTL-ACC-199 · Allocated payment candidates

`defaulting` · trigger `called-by:AccountsController.get_advance_entries` · applies to Accounts transactions · confidence high

The regional entry point forwards to payment selection by default. Only with orders or `against_all_orders` join payment references of the requested order type to the common selection. Restrict names only for a nonempty list, even in all-orders mode. Return allocated amount, reference row and order with payment and separate-account data. Keep each matching row regardless of allocation sign or repeated payment name.

**Conditions**

- Only with orders or `against_all_orders` join payment references of the requested order type to the common selection.
- Restrict names only for a nonempty list, even in all-orders mode.
- Return allocated amount, reference row and order with payment and separate-account data.

**Steps**

1. The regional entry point forwards to payment selection by default.
2. Only with orders or `against_all_orders` join payment references of the requested order type to the common selection.
3. Restrict names only for a nonempty list, even in all-orders mode.
4. Return allocated amount, reference row and order with payment and separate-account data.
5. Keep each matching row regardless of allocation sign or repeated payment name.

**Evidence** [accounts_controller.py L4179–4180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4179-L4180) `get_advance_payment_entries_for_regional`; [accounts_controller.py L4183–4222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4222) `get_advance_payment_entries`

---

<a id="e-ctl-acc-200"></a>

### E-CTL-ACC-200 · Unallocated candidates

`defaulting` · trigger `called-by:get_advance_payment_entries_for_regional` · applies to Accounts transactions · confidence high

When `include_unallocated` is enabled, by default, append common-query payments with strictly positive `unallocated_amount` as amount after allocated rows. Apply any limit independently to this second selection.

**Conditions**

- When `include_unallocated` is enabled, by default, append common-query payments with strictly positive `unallocated_amount` as amount after allocated rows.

**Steps**

1. When `include_unallocated` is enabled, by default, append common-query payments with strictly positive `unallocated_amount` as amount after allocated rows.
2. Apply any limit independently to this second selection.

**Evidence** [accounts_controller.py L4223–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4223-L4237) `get_advance_payment_entries`; [accounts_controller.py L4183–4194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4194) `get_advance_payment_entries`

---

<a id="e-ctl-acc-201"></a>

### E-CTL-ACC-201 · Payment account selection

`defaulting` · trigger `called-by:get_advance_payment_entries` · applies to Accounts transactions · confidence high

Select submitted payments for the given party and type. For Receivable use Receive with `paid_from` and source rate, otherwise Pay with `paid_to` and target rate. Require a candidate account or the specified default advance account with separate booking enabled. Return payment identifiers, date, remarks, separate flag, selected account and currency and exchange rate.

**Conditions**

- Select submitted payments for the given party and type.
- For Receivable use Receive with `paid_from` and source rate, otherwise Pay with `paid_to` and target rate.
- Require a candidate account or the specified default advance account with separate booking enabled.
- Return payment identifiers, date, remarks, separate flag, selected account and currency and exchange rate.

**Steps**

1. Select submitted payments for the given party and type.
2. For Receivable use Receive with `paid_from` and source rate, otherwise Pay with `paid_to` and target rate.
3. Require a candidate account or the specified default advance account with separate booking enabled.
4. Return payment identifiers, date, remarks, separate flag, selected account and currency and exchange rate.

**Edge cases**

- For Receivable use Receive with `paid_from` and source rate, otherwise Pay with `paid_to` and target rate.
- Return payment identifiers, date, remarks, separate flag, selected account and currency and exchange rate.

**Evidence** [accounts_controller.py L4240–4287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4240-L4287) `get_common_query`

---

<a id="e-ctl-acc-202"></a>

### E-CTL-ACC-202 · Filter payment candidates

`permission` · trigger `called-by:get_advance_payment_entries` · applies to Accounts transactions · confidence high

With conditions require company equality and optionally name substring and inclusive date bounds. Only when `get_payments` is exactly true apply optional center, dimension and truthy inclusive minimum and maximum unallocated amount filters. Scalar dimensions require equality. Collections require membership but permit null or empty values unless strict permissions apply. Combine all filters, sort by posting date and limit only when truthy.

**Conditions**

- With conditions require company equality and optionally name substring and inclusive date bounds.
- Only when `get_payments` is exactly true apply optional center, dimension and truthy inclusive minimum and maximum unallocated amount filters.
- Scalar dimensions require equality.
- Collections require membership but permit null or empty values unless strict permissions apply.
- Combine all filters, sort by posting date and limit only when truthy.

**Settings**

- System Settings.`apply_strict_user_permissions` excludes the extra blank dimension alternative.

**Edge cases**

- Collections require membership but permit null or empty values unless strict permissions apply.

**Evidence** [accounts_controller.py L4289–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4289-L4335) `get_common_query`

---

<a id="e-ctl-acc-203"></a>

### E-CTL-ACC-203 · Past due threshold

`calculation` · trigger `scheduler:daily_maintenance` · applies to Sales Invoice, Purchase Invoice · confidence high

For both invoice types sum schedule payments matching parent name and due strictly before today. Use base payments and totals if party and invoice currencies differ. Use grand totals only when `disable_rounded_total` is set, otherwise rounded totals without fallback. Restrict the status update to submitted positive balances with Unpaid or Partly Paid prefixes. Sales also has the alternative point-of-sale condition described in [E-CTL-ACC-204](/kb/rules/e-ctl-acc-2/#e-ctl-acc-204).

**Conditions**

- For both invoice types sum schedule payments matching parent name and due strictly before today.
- Use base payments and totals if party and invoice currencies differ.
- Use grand totals only when `disable_rounded_total` is set, otherwise rounded totals without fallback.
- Restrict the status update to submitted positive balances with Unpaid or Partly Paid prefixes.

**Steps**

1. For both invoice types sum schedule payments matching parent name and due strictly before today.
2. Use base payments and totals if party and invoice currencies differ.
3. Use grand totals only when `disable_rounded_total` is set, otherwise rounded totals without fallback.
4. Restrict the status update to submitted positive balances with Unpaid or Partly Paid prefixes.
5. Sales also has the alternative point-of-sale condition described in [E-CTL-ACC-204](/kb/rules/e-ctl-acc-2/#e-ctl-acc-204).

**Porting notes**

- An empty aggregate is not explicitly coalesced.

**Formula**

Past due when selected total − `outstanding_amount` &lt; sum of elapsed payments.

**Evidence** [accounts_controller.py L4338–4372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4338-L4372) `update_invoice_status`; [hooks.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L572) `<module>`; [accounts_controller.py L4372–4391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4372-L4391) `update_invoice_status`

---

<a id="e-ctl-acc-204"></a>

### E-CTL-ACC-204 · Mark overdue invoices

`state` · trigger `scheduler:daily_maintenance` · applies to Sales Invoice, Purchase Invoice · confidence medium

Daily maintenance updates only submitted sales and purchase invoices with positive outstanding and status starting Unpaid or Partly Paid. Require the schedule shortfall or the additional sales point-of-sale and past header due date condition. Set Overdue and Discounted for status ending Discounted and Overdue otherwise. Leave other statuses untouched.

**Conditions**

- Daily maintenance updates only submitted sales and purchase invoices with positive outstanding and status starting Unpaid or Partly Paid.
- Require the schedule shortfall or the additional sales point-of-sale and past header due date condition.
- Set Overdue and Discounted for status ending Discounted and Overdue otherwise.
- The scheduler considers only positive outstanding on submitted invoices in the indicated status families.

**Steps**

1. Daily maintenance updates only submitted sales and purchase invoices with positive outstanding and status starting Unpaid or Partly Paid.
2. Require the schedule shortfall or the additional sales point-of-sale and past header due date condition.
3. Set Overdue and Discounted for status ending Discounted and Overdue otherwise.
4. Leave other statuses untouched.

**Edge cases**

- Set Overdue and Discounted for status ending Discounted and Overdue otherwise.

**Porting notes**

- The sales expression combines the point-of-sale flag and due date before comparison in language precedence. Confirm query builder translation.

**Open questions**

- Does the database expression enforce the intended point-of-sale date conjunction?

**Evidence** [accounts_controller.py L4338–4344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4338-L4344) `update_invoice_status`; [accounts_controller.py L4372–4391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4372-L4391) `update_invoice_status`; [hooks.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L572) `<module>`

---

<a id="e-ctl-acc-205"></a>

### E-CTL-ACC-205 · Read schedule template

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_payment_terms` · applies to Accounts transactions · confidence high

Without a template return nothing. Otherwise convert its name to text, require read permission on that Payment Terms Template and expand it using dates and both totals.

**Conditions**

- Without a template return nothing.
- Otherwise convert its name to text, require read permission on that Payment Terms Template and expand it using dates and both totals.

**Refused when**

- Deny access if the named template cannot be read.

**Edge cases**

- Without a template return nothing.
- Otherwise convert its name to text, require read permission on that Payment Terms Template and expand it using dates and both totals.

**Evidence** [accounts_controller.py L4395–4409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4395-L4409) `get_payment_terms`

---

<a id="e-ctl-acc-206"></a>

### E-CTL-ACC-206 · Expand schedule template

`defaulting` · trigger `called-by:get_payment_terms` · applies to Accounts transactions · confidence high

For a populated template load its terms and return one calculated term detail per child in order, passing both dates and both totals. Otherwise return nothing.

**Conditions**

- For a populated template load its terms and return one calculated term detail per child in order, passing both dates and both totals.
- Otherwise return nothing.

**Steps**

1. For a populated template load its terms and return one calculated term detail per child in order, passing both dates and both totals.
2. Otherwise return nothing.

**Edge cases**

- For a populated template load its terms and return one calculated term detail per child in order, passing both dates and both totals.
- Otherwise return nothing.

**Evidence** [accounts_controller.py L4412–4425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4412-L4425) `_get_payment_terms`

---

<a id="e-ctl-acc-207"></a>

### E-CTL-ACC-207 · Payment term inputs

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_payment_term_details` · applies to Accounts transactions · confidence high

For text input require a nonempty selectable Payment Term and load it. For objects require a `payment_term` attribute and copy its value to the result. The text path skips that explicit copy.

**Conditions**

- For text input require a nonempty selectable Payment Term and load it.
- For objects require a `payment_term` attribute and copy its value to the result.

**Refused when**

- Deny blank or unselectable term names.
- Deny objects missing the required term attribute.

**Evidence** [accounts_controller.py L4429–4444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4429-L4444) `get_payment_term_details`

---

<a id="e-ctl-acc-208"></a>

### E-CTL-ACC-208 · Payment term details

`calculation` · trigger `api:erpnext.controllers.accounts_controller.get_payment_term_details` · applies to Accounts transactions · confidence high

For text input require a nonempty selectable Payment Term and load it. For objects require a `payment_term` attribute and copy its value to the result. The text path skips that explicit copy. Copy description, portion, discount type and value, payment mode, date bases and intervals. Compute both payment amounts without explicit rounding and initialize each outstanding to its payment. Prefer bill date to posting date. With a date compute maturity floored at that date and compute a discount deadline only for a nonzero discount, otherwise leave that deadline null.

**Conditions**

- For text input require a nonempty selectable Payment Term and load it.
- For objects require a `payment_term` attribute and copy its value to the result.
- Compute both payment amounts without explicit rounding and initialize each outstanding to its payment.
- With a date compute maturity floored at that date and compute a discount deadline only for a nonzero discount, otherwise leave that deadline null.

**Steps**

1. For text input require a nonempty selectable Payment Term and load it.
2. For objects require a `payment_term` attribute and copy its value to the result.
3. The text path skips that explicit copy.
4. Copy description, portion, discount type and value, payment mode, date bases and intervals.
5. Compute both payment amounts without explicit rounding and initialize each outstanding to its payment.
6. Prefer bill date to posting date.
7. With a date compute maturity floored at that date and compute a discount deadline only for a nonzero discount, otherwise leave that deadline null.

**Refused when**

- Deny blank or unselectable term names.
- Deny objects missing the required term attribute.

**Formula**

Each payment = numeric `invoice_portion` × matching numeric grand total / 100.

**Evidence** [accounts_controller.py L4446–4476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4446-L4476) `get_payment_term_details`; [accounts_controller.py L4429–4444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4429-L4444) `get_payment_term_details`

---

<a id="e-ctl-acc-209"></a>

### E-CTL-ACC-209 · Term maturity

`calculation` · trigger `called-by:get_payment_term_details` · applies to Accounts transactions · confidence high

Prefer bill date over posting date. Depending on `due_date_based_on` add integer credit days to that date or its month end, or take month end after adding integer credit months. Return null for unsupported bases.

**Conditions**

- Depending on `due_date_based_on` add integer credit days to that date or its month end, or take month end after adding integer credit months.
- Return null for unsupported bases.

**Steps**

1. Prefer bill date over posting date.
2. Depending on `due_date_based_on` add integer credit days to that date or its month end, or take month end after adding integer credit months.
3. Return null for unsupported bases.

**Edge cases**

- Return null for unsupported bases.

**Formula**

Maturity = date + `credit_days`, month end + `credit_days`, or month end of date shifted by `credit_months`.

**Evidence** [accounts_controller.py L4479–4488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4479-L4488) `get_due_date`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-210"></a>

### E-CTL-ACC-210 · Discount deadline

`calculation` · trigger `called-by:get_payment_term_details` · applies to Accounts transactions · confidence high

Prefer bill date to posting date. Use `discount_validity_based_on` to add integer validity days to the date or its month end, or take month end after adding validity months. Unknown bases yield null.

**Conditions**

- Use `discount_validity_based_on` to add integer validity days to the date or its month end, or take month end after adding validity months.

**Steps**

1. Prefer bill date to posting date.
2. Use `discount_validity_based_on` to add integer validity days to the date or its month end, or take month end after adding validity months.
3. Unknown bases yield null.

**Edge cases**

- Unknown bases yield null.

**Formula**

Deadline = date or its month end plus validity days, or end of the shifted month.

**Evidence** [accounts_controller.py L4491–4500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4491-L4500) `get_discount_date`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-211"></a>

### E-CTL-ACC-211 · Promotion compliance

`validation` · trigger `called-by:AccountsController.validate_applied_pricing_rules` · applies to Accounts transactions · confidence high

Request the rule rate with currency, numeric list rate, unit factor defaulting to unity, unit, code, group and brand. Accept no computed rate or an item rate at most the result rounded at item rate precision. A higher rate fails.

**Conditions**

- Request the rule rate with currency, numeric list rate, unit factor defaulting to unity, unit, code, group and brand.

**Steps**

1. Request the rule rate with currency, numeric list rate, unit factor defaulting to unity, unit, code, group and brand.
2. Accept no computed rate or an item rate at most the result rounded at item rate precision.
3. A higher rate fails.

**Evidence** [accounts_controller.py L4503–4515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4503-L4515) `is_pricing_rule_given`

---

<a id="e-ctl-acc-212"></a>

### E-CTL-ACC-212 · Supplier hold snapshot

`defaulting` · trigger `called-by:get_supplier_block_status` · applies to Accounts transactions · confidence high

Load the specified Supplier and return `on_hold`, `release_date` and `hold_type` unchanged without evaluating expiry.

**Conditions**

- Load the specified Supplier and return `on_hold`, `release_date` and `hold_type` unchanged without evaluating expiry.

**Edge cases**

- Load the specified Supplier and return `on_hold`, `release_date` and `hold_type` unchanged without evaluating expiry.

**Evidence** [accounts_controller.py L4518–4529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4518-L4529) `get_supplier_block_status`

---

<a id="e-ctl-acc-213"></a>

### E-CTL-ACC-213 · Child tax selection

`defaulting` · trigger `called-by:set_order_defaults` · applies to Accounts transactions · confidence high

Use code, parent transaction date as posting date, tax category, company and item base net rate. Prefer a template from item taxes then try item group. Store the selected template and its serialized tax map for the parent.

**Conditions**

- Store the selected template and its serialized tax map for the parent.

**Steps**

1. Use code, parent transaction date as posting date, tax category, company and item base net rate.
2. Prefer a template from item taxes then try item group.
3. Store the selected template and its serialized tax map for the parent.

**Evidence** [accounts_controller.py L4532–4553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4532-L4553) `set_child_tax_template_and_map`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-214"></a>

### E-CTL-ACC-214 · Journal side assignment

`defaulting` · trigger `called-by:AccountsController.create_advance_and_reconcile` · applies to Accounts transactions · confidence high

Set the account-currency credit by default or debit when `is_credit` is false. Set the same company side only for a nonnull `default_amount` including zero. Leave the opposite side untouched.

**Conditions**

- Set the account-currency credit by default or debit when `is_credit` is false.
- Set the same company side only for a nonnull `default_amount` including zero.

**Steps**

1. Set the account-currency credit by default or debit when `is_credit` is false.
2. Set the same company side only for a nonnull `default_amount` including zero.
3. Leave the opposite side untouched.

**Edge cases**

- Set the same company side only for a nonnull `default_amount` including zero.

**Evidence** [accounts_controller.py L4556–4564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4556-L4564) `_set_je_amounts`

---

<a id="e-ctl-acc-215"></a>

### E-CTL-ACC-215 · Historic discount offset

`validation` · trigger `called-by:get_gl_entries` · applies to Sales Invoice · confidence high

Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it. Group original deferred item base net amounts by account. Compare uncancelled original ledger credits less debits against those sums and cache accounts with positive excess after rounding at first item base net precision. Otherwise use ordinary income.

**Conditions**

- Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it.
- Compare uncancelled original ledger credits less debits against those sums and cache accounts with positive excess after rounding at first item base net precision.
- Otherwise use ordinary income.

**Steps**

1. Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it.
2. Group original deferred item base net amounts by account.
3. Compare uncancelled original ledger credits less debits against those sums and cache accounts with positive excess after rounding at first item base net precision.
4. Otherwise use ordinary income.

**Edge cases**

- Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it.
- Otherwise use ordinary income.

**Evidence** [accounts_controller.py L2538–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2538-L2542) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L2214–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2214-L2221) `SalesInvoice.reverses_discount_in_deferred_revenue`; [sales_invoice.py L2223–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2223-L2257) `SalesInvoice.get_deferred_accounts_with_discount`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-216"></a>

### E-CTL-ACC-216 · Insert missing order taxes

`defaulting` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

With populated serialized `item_tax_rate` and automatic item taxes enabled, skip `N/A` values and accounts already present. Append On Net Total with numeric rate, description before the first spaced hyphen and `set_by_item_tax_template`. Purchase Order also sets Total and Add. Insert directly by default unless `db_insert` is false.

**Conditions**

- With populated serialized `item_tax_rate` and automatic item taxes enabled, skip `N/A` values and accounts already present.
- Append On Net Total with numeric rate, description before the first spaced hyphen and `set_by_item_tax_template`.
- Insert directly by default unless `db_insert` is false.

**Steps**

1. With populated serialized `item_tax_rate` and automatic item taxes enabled, skip `N/A` values and accounts already present.
2. Append On Net Total with numeric rate, description before the first spaced hyphen and `set_by_item_tax_template`.
3. Purchase Order also sets Total and Add.
4. Insert directly by default unless `db_insert` is false.

**Settings**

- Accounts Settings.`add_taxes_from_item_tax_template` permits child-driven additions.

**Edge cases**

- With populated serialized `item_tax_rate` and automatic item taxes enabled, skip `N/A` values and accounts already present.

**Evidence** [accounts_controller.py L4567–4596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4567-L4596) `add_taxes_from_tax_template`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-ctl-acc-217"></a>

### E-CTL-ACC-217 · New order row defaults

`defaulting` · trigger `called-by:update_child_qty_rate.get_new_child_item` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Load parent and Item, create its child and copy code, name, description, group, weight per unit and weight unit. Use supplied then parent delivery date for Sales Order Item or schedule date otherwise. Use item stock unit, supplied unit or stock unit, resolved warehouse and supplied nonzero factor or lookup. Price only when rate key is absent, set numeric list rate and bin details. Initialize base rate and amount to unity for purchase order or supplier quotation items. Resolve item taxes and add missing charges.

**Conditions**

- Use supplied then parent delivery date for Sales Order Item or schedule date otherwise.
- Use item stock unit, supplied unit or stock unit, resolved warehouse and supplied nonzero factor or lookup.
- Price only when rate key is absent, set numeric list rate and bin details.
- Initialize base rate and amount to unity for purchase order or supplier quotation items.
- Resolve item taxes and add missing charges.

**Steps**

1. Load parent and Item, create its child and copy code, name, description, group, weight per unit and weight unit.
2. Use supplied then parent delivery date for Sales Order Item or schedule date otherwise.
3. Use item stock unit, supplied unit or stock unit, resolved warehouse and supplied nonzero factor or lookup.
4. Price only when rate key is absent, set numeric list rate and bin details.
5. Initialize base rate and amount to unity for purchase order or supplier quotation items.
6. Resolve item taxes and add missing charges.

**Edge cases**

- Use supplied then parent delivery date for Sales Order Item or schedule date otherwise.
- Price only when rate key is absent, set numeric list rate and bin details.
- Resolve item taxes and add missing charges.

**Evidence** [accounts_controller.py L4599–4630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4599-L4630) `set_order_defaults`

---

<a id="e-ctl-acc-218"></a>

### E-CTL-ACC-218 · Omitted price

`defaulting` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Fetch details from the parent using new row data and requested quantity. Round the list rate at child list rate precision and assign to both incoming rate and list rate.

**Conditions**

- Round the list rate at child list rate precision and assign to both incoming rate and list rate.

**Evidence** [accounts_controller.py L4633–4637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4633-L4637) `set_rate_from_price_list`

---

<a id="e-ctl-acc-219"></a>

### E-CTL-ACC-219 · Warehouse requirement

`defaulting` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Prefer requested warehouse then item warehouse lookup with overwrite enabled. Without a result require one on all Sales Order Item rows or Purchase Order Item and Supplier Quotation Item rows for stock items with nonzero quantity and no supplier delivery. Return null elsewhere.

**Conditions**

- Prefer requested warehouse then item warehouse lookup with overwrite enabled.
- Without a result require one on all Sales Order Item rows or Purchase Order Item and Supplier Quotation Item rows for stock items with nonzero quantity and no supplier delivery.
- Return null elsewhere.

**Steps**

1. Prefer requested warehouse then item warehouse lookup with overwrite enabled.
2. Without a result require one on all Sales Order Item rows or Purchase Order Item and Supplier Quotation Item rows for stock items with nonzero quantity and no supplier delivery.
3. Return null elsewhere.

**Refused when**

- When required and absent identify the item and ask for a warehouse or default.

**Edge cases**

- Without a result require one on all Sales Order Item rows or Purchase Order Item and Supplier Quotation Item rows for stock items with nonzero quantity and no supplier delivery.
- Return null elsewhere.

**Evidence** [accounts_controller.py L4640–4654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4640-L4654) `get_new_child_item_warehouse`; [accounts_controller.py L4662–4670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4662-L4670) `is_warehouse_required_for_new_child_item`

---

<a id="e-ctl-acc-220"></a>

### E-CTL-ACC-220 · Warehouse validity

`validation` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Check every resolved warehouse for company, disabled state and group status in that order. An empty warehouse company passes ownership.

**Conditions**

- Check every resolved warehouse for company, disabled state and group status in that order.
- An empty warehouse company passes ownership.

**Steps**

1. Check every resolved warehouse for company, disabled state and group status in that order.
2. An empty warehouse company passes ownership.

**Refused when**

- Reject a populated different company and identify the warehouse.
- Reject a disabled warehouse by name.
- Reject a group and require a leaf warehouse for the item.

**Edge cases**

- An empty warehouse company passes ownership.

**Evidence** [accounts_controller.py L4656–4659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4656-L4659) `get_new_child_item_warehouse`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`; [utils.py L653–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L653-L666) `is_group_warehouse`

---

<a id="e-ctl-acc-221"></a>

### E-CTL-ACC-221 · Retain picked reservations

`defaulting` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

Only for Sales Order with nonzero `per_picked` fetch reserved row keys. Translate packed component keys to parent item names and retain other keys directly. Otherwise return an empty set.

**Conditions**

- Only for Sales Order with nonzero `per_picked` fetch reserved row keys.
- Otherwise return an empty set.

**Steps**

1. Only for Sales Order with nonzero `per_picked` fetch reserved row keys.
2. Translate packed component keys to parent item names and retain other keys directly.
3. Otherwise return an empty set.

**Edge cases**

- Otherwise return an empty set.

**Evidence** [accounts_controller.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4673-L4684) `get_rows_with_kept_reservation`

---

<a id="e-ctl-acc-222"></a>

### E-CTL-ACC-222 · Sales row deletion

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

Before deleting a Sales Order item check numeric fulfillment, manufacturing and purchasing quantities in sequence. Zero passes each test.

**Conditions**

- Before deleting a Sales Order item check numeric fulfillment, manufacturing and purchasing quantities in sequence.
- Zero passes each test.

**Refused when**

- Refuse a delivered or returned row as already fulfilled.
- Refuse a row with work order quantity and identify the assignment.
- Refuse a row with ordered quantity and identify existing procurement.

**Edge cases**

- Zero passes each test.

**Evidence** [accounts_controller.py L4687–4707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4687-L4707) `validate_child_on_delete`

---

<a id="e-ctl-acc-223"></a>

### E-CTL-ACC-223 · Other deletion barriers

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

On Purchase Order check receipts and returns before billing. Both order types check billed amounts. Only Quotation checks the supplied ordered-item map here.

**Conditions**

- On Purchase Order check receipts and returns before billing.
- Both order types check billed amounts.
- Only Quotation checks the supplied ordered-item map here.

**Steps**

1. On Purchase Order check receipts and returns before billing.
2. Both order types check billed amounts.
3. Only Quotation checks the supplied ordered-item map here.

**Refused when**

- Block any received or returned purchase row and identify it.
- Block either order row with nonzero billed amount as invoiced.
- Block an already ordered quotation item.

**Edge cases**

- On Purchase Order check receipts and returns before billing.

**Evidence** [accounts_controller.py L4709–4725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4709-L4725) `validate_child_on_delete`

---

<a id="e-ctl-acc-224"></a>

### E-CTL-ACC-224 · Refresh deleted stock rows

`state` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

On Sales Order refresh reserved quantities for removed row names then stop. Otherwise refresh ordered quantities and group linked request items by Material Request to refresh requested quantities on each source.

**Conditions**

- On Sales Order refresh reserved quantities for removed row names then stop.
- Otherwise refresh ordered quantities and group linked request items by Material Request to refresh requested quantities on each source.

**Steps**

1. On Sales Order refresh reserved quantities for removed row names then stop.
2. Otherwise refresh ordered quantities and group linked request items by Material Request to refresh requested quantities on each source.

**Edge cases**

- Otherwise refresh ordered quantities and group linked request items by Material Request to refresh requested quantities on each source.

**Evidence** [accounts_controller.py L4728–4744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4728-L4744) `update_bin_on_delete`

---

<a id="e-ctl-acc-225"></a>

### E-CTL-ACC-225 · Changed item units

`validation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Compare incoming units by child name. When restriction is enabled check only changed rows with code and unit, allowing stock unit and positive conversion rows from the item or same-stock-unit variant template. Own conversions override inherited ones.

**Conditions**

- When restriction is enabled check only changed rows with code and unit, allowing stock unit and positive conversion rows from the item or same-stock-unit variant template.

**Steps**

1. Compare incoming units by child name.
2. When restriction is enabled check only changed rows with code and unit, allowing stock unit and positive conversion rows from the item or same-stock-unit variant template.
3. Own conversions override inherited ones.

**Settings**

- Stock Settings.`allow_uom_with_conversion_rate_defined_in_item` enforces configured units.

**Refused when**

- Reject an unavailable unit with row, item and instructions to configure conversion or relax the setting.

**Evidence** [accounts_controller.py L4747–4749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4747-L4749) `validate_changed_uoms`; [item.py L1878–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1878-L1903) `validate_item_uoms`; [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`

**Tests cited** `TestSalesOrder.test_update_items_rejects_unconfigured_uom`

---

<a id="e-ctl-acc-226"></a>

### E-CTL-ACC-226 · Blanket order capacity

`calculation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence high

For sales and purchase orders inspect existing rows linked and marked against blanket orders. Match proposed rows by name, skip matched rows lacking code and treat deletions as zero. Round proposed stock at item stock precision using supplied factor then existing then unity. Sum deltas by blanket and item, process sorted keys and lock each blanket for positive increases only before requesting quantity validation.

**Conditions**

- For sales and purchase orders inspect existing rows linked and marked against blanket orders.
- Match proposed rows by name, skip matched rows lacking code and treat deletions as zero.
- Sum deltas by blanket and item, process sorted keys and lock each blanket for positive increases only before requesting quantity validation.

**Steps**

1. For sales and purchase orders inspect existing rows linked and marked against blanket orders.
2. Match proposed rows by name, skip matched rows lacking code and treat deletions as zero.
3. Round proposed stock at item stock precision using supplied factor then existing then unity.
4. Sum deltas by blanket and item, process sorted keys and lock each blanket for positive increases only before requesting quantity validation.

**Edge cases**

- Match proposed rows by name, skip matched rows lacking code and treat deletions as zero.

**Formula**

Change = sum(proposed stock − stored `stock_qty`).

**Evidence** [accounts_controller.py L4752–4778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4752-L4778) `validate_blanket_order_changes`

---

<a id="e-ctl-acc-227"></a>

### E-CTL-ACC-227 · Proforma dependency

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

For nonempty deletion candidates collect submitted Proforma Invoice Item links by `so_detail`. Ignore drafts and cancelled records.

**Conditions**

- For nonempty deletion candidates collect submitted Proforma Invoice Item links by `so_detail`.
- Ignore drafts and cancelled records.

**Refused when**

- Reject a linked sales row with item identity and issued proforma reason.

**Evidence** [accounts_controller.py L4781–4799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4781-L4799) `validate_no_issued_proforma`

---

<a id="e-ctl-acc-228"></a>

### E-CTL-ACC-228 · Cross-order deletion

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For deletion candidates find opposite order child links with normalized parent type and item fields matching both header and row and status below cancelled.

**Conditions**

- For deletion candidates find opposite order child links with normalized parent type and item fields matching both header and row and status below cancelled.

**Refused when**

- Block deletion when linked and point to the conflicting order and row.

**Evidence** [accounts_controller.py L4802–4826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4802-L4826) `validate_no_linked_order`

**Audit** round 2: inaccurate

---

<a id="e-ctl-acc-229"></a>

### E-CTL-ACC-229 · Bundle deletion

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

Map packed items belonging to removed rows back to those rows. If any exist check draft and submitted Purchase Order Item links matching sales order and `sales_order_packed_item`.

**Conditions**

- If any exist check draft and submitted Purchase Order Item links matching sales order and `sales_order_packed_item`.

**Steps**

1. Map packed items belonging to removed rows back to those rows.
2. If any exist check draft and submitted Purchase Order Item links matching sales order and `sales_order_packed_item`.

**Refused when**

- For an ordered component reject its parent deletion and link the purchase order.

**Evidence** [accounts_controller.py L4829–4862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4829-L4862) `validate_no_ordered_packed_item`

---

<a id="e-ctl-acc-230"></a>

### E-CTL-ACC-230 · Replacement omissions

`validation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Treat every stored item whose name is absent from incoming docname values as deleted. Use supplied retained reservations or compute if unspecified. For Sales Order check proformas, linked purchases and ordered components. For Purchase Order check linked sales.

**Conditions**

- Treat every stored item whose name is absent from incoming docname values as deleted.
- Use supplied retained reservations or compute if unspecified.
- For Sales Order check proformas, linked purchases and ordered components.
- For Purchase Order check linked sales.

**Steps**

1. Treat every stored item whose name is absent from incoming docname values as deleted.
2. Use supplied retained reservations or compute if unspecified.
3. For Sales Order check proformas, linked purchases and ordered components.
4. For Purchase Order check linked sales.

**Refused when**

- If a removed row retains reservations require stock release first and identify the item.

**Edge cases**

- Treat every stored item whose name is absent from incoming docname values as deleted.

**Evidence** [accounts_controller.py L4865–4889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4865-L4889) `validate_and_delete_children`

---

<a id="e-ctl-acc-231"></a>

### E-CTL-ACC-231 · Delete omitted children

`state` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Validate each omission, bypass child permissions, cancel and delete. Remove corresponding sales delivery schedules. Update related sales quantities for purchases or quotation quantities for sales. Outside both quotation types update previous status before bin refresh, refreshing bins only for deletions. Return whether rows were removed.

**Conditions**

- Update related sales quantities for purchases or quotation quantities for sales.
- Outside both quotation types update previous status before bin refresh, refreshing bins only for deletions.
- Return whether rows were removed.

**Steps**

1. Validate each omission, bypass child permissions, cancel and delete.
2. Remove corresponding sales delivery schedules.
3. Update related sales quantities for purchases or quotation quantities for sales.
4. Outside both quotation types update previous status before bin refresh, refreshing bins only for deletions.
5. Return whether rows were removed.

**Edge cases**

- Return whether rows were removed.

**Evidence** [accounts_controller.py L4891–4913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4891-L4913) `validate_and_delete_children`

---

<a id="e-ctl-acc-232"></a>

### E-CTL-ACC-232 · Edited units and weight

`calculation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For a truthy supplied factor use unity when current units match, otherwise numeric input. A supplied unit then replaces the current one and takes the nonzero supplied factor or a fresh lookup. Only recompute weight with populated `weight_per_unit`.

**Conditions**

- For a truthy supplied factor use unity when current units match, otherwise numeric input.
- A supplied unit then replaces the current one and takes the nonzero supplied factor or a fresh lookup.
- Only recompute weight with populated `weight_per_unit`.

**Steps**

1. For a truthy supplied factor use unity when current units match, otherwise numeric input.
2. A supplied unit then replaces the current one and takes the nonzero supplied factor or a fresh lookup.
3. Only recompute weight with populated `weight_per_unit`.

**Edge cases**

- For a truthy supplied factor use unity when current units match, otherwise numeric input.

**Formula**

`total_weight` = round(`weight_per_unit` × `qty` × `conversion_factor`, `total_weight` precision).

**Evidence** [accounts_controller.py L4916–4934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4916-L4934) `update_child_item_uom_and_weight`

---

<a id="e-ctl-acc-233"></a>

### E-CTL-ACC-233 · Order update permission

`permission` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Check parent write before edits and again for existing rows. New rows additionally require parent create permission.

**Conditions**

- Check parent write before edits and again for existing rows.
- New rows additionally require parent create permission.

**Refused when**

- Translate permission failure into an action-specific denial for adding or updating that parent type.

**Evidence** [accounts_controller.py L4946–4957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4946-L4957) `update_child_qty_rate.check_doc_permissions`; [accounts_controller.py L5204–5204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5204-L5204) `update_child_qty_rate`; [accounts_controller.py L5241–5248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5241-L5248) `update_child_qty_rate`

---

<a id="e-ctl-acc-234"></a>

### E-CTL-ACC-234 · Buying edit states

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Purchase Order, Supplier Quotation · confidence high

Inspect purchase document status before processing proposed rows. Only the listed status sets block this step.

**Conditions**

- Inspect purchase document status before processing proposed rows.
- Only the listed status sets block this step.

**Steps**

1. Inspect purchase document status before processing proposed rows.
2. Only the listed status sets block this step.

**Refused when**

- Refuse Closed, On Hold or Delivered Purchase Order and show its status.
- Refuse Ordered, Stopped or Expired Supplier Quotation and show its status.

**Evidence** [accounts_controller.py L4959–4973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4959-L4973) `update_child_qty_rate.validate_parent_status`

---

<a id="e-ctl-acc-235"></a>

### E-CTL-ACC-235 · Selling quotation edits

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Quotation · confidence high

For Quotation check status first then a supplied `valid_till` date against today. Today itself is allowed.

**Conditions**

- For Quotation check status first then a supplied `valid_till` date against today.

**Steps**

1. For Quotation check status first then a supplied `valid_till` date against today.
2. Today itself is allowed.

**Refused when**

- Reject Lost or Ordered and identify status.
- Reject an earlier validity end as expired.

**Evidence** [accounts_controller.py L4975–4986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4975-L4986) `update_child_qty_rate.validate_parent_status`

---

<a id="e-ctl-acc-236"></a>

### E-CTL-ACC-236 · Editing scope

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For each populated incoming docname require membership in the parent's current items. Empty identities represent additions.

**Conditions**

- For each populated incoming docname require membership in the parent's current items.
- Empty identities represent additions.

**Refused when**

- Reject an unrelated row and identify it and the parent.

**Edge cases**

- Empty identities represent additions.

**Evidence** [accounts_controller.py L4988–4996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4988-L4996) `update_child_qty_rate.validate_rows_belong_to_parent`

---

<a id="e-ctl-acc-237"></a>

### E-CTL-ACC-237 · Stable item identity

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Compare populated `item_code` on existing rows against the stored code. Blank codes do not trigger this comparison.

**Conditions**

- Compare populated `item_code` on existing rows against the stored code.

**Refused when**

- Reject replacement with both codes and direct the caller to remove and add separately.

**Evidence** [accounts_controller.py L4998–5007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4998-L5007) `update_child_qty_rate.validate_item_codes_unchanged`

---

<a id="e-ctl-acc-238"></a>

### E-CTL-ACC-238 · New item eligibility

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Only for rows without docname check nonblank item codes. Sales Order and Quotation require `is_sales_item`, others `is_purchase_item`. Look up existing items with the relevant flag zero.

**Conditions**

- Only for rows without docname check nonblank item codes.
- Sales Order and Quotation require `is_sales_item`, others `is_purchase_item`.
- Look up existing items with the relevant flag zero.

**Steps**

1. Only for rows without docname check nonblank item codes.
2. Sales Order and Quotation require `is_sales_item`, others `is_purchase_item`.
3. Look up existing items with the relevant flag zero.

**Refused when**

- Reject all flagged codes together and request enabling the appropriate use on their masters.

**Edge cases**

- Only for rows without docname check nonblank item codes.
- Look up existing items with the relevant flag zero.

**Evidence** [accounts_controller.py L5009–5019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5009-L5019) `update_child_qty_rate.validate_new_item_types`; [buying_controller.py L2157–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2157-L2195) `validate_item_type`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-239"></a>

### E-CTL-ACC-239 · Workflow state permission

`permission` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

After reload skip absent workflow. Otherwise read the configured state field and require a matching state with empty `allow_edit` or a role held by the user.

**Conditions**

- After reload skip absent workflow.
- Otherwise read the configured state field and require a matching state with empty `allow_edit` or a role held by the user.

**Refused when**

- Deny updates when no state permits editing and identify the workflow.

**Edge cases**

- After reload skip absent workflow.
- Otherwise read the configured state field and require a matching state with empty `allow_edit` or a role held by the user.

**Evidence** [accounts_controller.py L5021–5041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5021-L5041) `update_child_qty_rate.validate_workflow_conditions`; [accounts_controller.py L5465–5466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5465-L5466) `update_child_qty_rate`

**Tests cited** `TestSalesOrder.test_update_child_qty_rate_with_workflow`, `TestSalesOrder.test_update_child_qty_rate_follows_allow_edit`

---

<a id="e-ctl-acc-240"></a>

### E-CTL-ACC-240 · Zero edit quantity

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Require nonzero numeric `qty` except on Sales Order or Purchase Order with the corresponding option enabled. Neither quotation has an exception.

**Conditions**

- Require nonzero numeric `qty` except on Sales Order or Purchase Order with the corresponding option enabled.

**Settings**

- Selling Settings.`allow_zero_qty_in_sales_order` permits sales zero quantities.
- Buying Settings.`allow_zero_qty_in_purchase_order` permits purchase zero quantities.

**Refused when**

- Reject zero with row and item details.

**Evidence** [accounts_controller.py L5047–5052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5047-L5052) `update_child_qty_rate.is_allowed_zero_qty`; [accounts_controller.py L5054–5061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5054-L5061) `update_child_qty_rate.validate_quantity_and_rate`

---
