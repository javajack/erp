---
title: "E-ACC-PRICE-TAX: rules 481 to 524"
description: "Rule catalogue for Pricing rules, promotions, tax rules, tax templates and tax withholding, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Pricing rules, promotions, tax rules, tax templates and tax withholding](/kb/accounting/e-acc-price-tax/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-price-tax-481"></a>

### E-ACC-PRICE-TAX-481 · Reverse full voucher postings

`posting` · trigger `on_cancel` · applies to Journal Entry, Payment Entry, Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

For a mutable ledger mark the originals cancelled by name when all names are available, otherwise by voucher. Copy each entry without its name and swap debits and credits independently in company, account and transaction currencies. The new rows are also marked cancelled. Under immutable accounting leave the originals alone and save active reversals with the specified posting date or today's date. A supplied posting date also replaces the original date for mutable reversals. A nonzero transaction value alone cannot trigger insertion.

**Conditions**

- A full cancellation has entries. Insertion of a reversed row requires some nonzero debit or credit in company or account currency.

**Steps**

1. For a mutable ledger mark the originals cancelled by name when all names are available, otherwise by voucher.
2. Copy each entry without its name and swap debits and credits independently in company, account and transaction currencies.
3. The new rows are also marked cancelled.
4. Under immutable accounting leave the originals alone and save active reversals with the specified posting date or today's date.
5. A supplied posting date also replaces the original date for mutable reversals.
6. A nonzero transaction value alone cannot trigger insertion.

**Settings**

- Accounts Settings `enable_immutable_ledger` changes cancellation flags and the default reversal date.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit account | Original debit account | Exchange original sides at their original values in all three currencies. | This is the cancellation entry. |

**Evidence** [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`; [general_ledger.py L728–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L758) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Tests cited** `TestTaxWithholdingCategory.test_tds_payment_entry_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation`

---

<a id="e-acc-price-tax-482"></a>

### E-ACC-PRICE-TAX-482 · Journal exchange inputs

`defaulting` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

The journal prepares a withholding account line and requests the exchange rate for the posting date. The account currency comes from the account, or from its company default currency when the account has none, and is cached per account. When either currency is missing the lookup returns no value. Both codes are validated, equal currencies give 1, and otherwise the date is converted, with an empty date replaced by the current date.

**Conditions**

- The journal prepares a withholding account line and requests an exchange rate on the posting date.

**Steps**

1. Resolve the account currency through the request cache.
2. Return nothing when a currency is missing.
3. Validate both currency codes.
4. Return 1 for equal currencies.
5. Convert the date and continue with the rate sources.

**Refused when**

- A currency code that is not a string or does not exist is refused and named.
- A date that converts to nothing is refused as invalid; an empty input does not trigger this because it becomes the current date.

**Edge cases**

- The caller divides by the result without guarding against a missing or zero rate.

**Evidence** [tax_withholding_entry.py L1456–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1456-L1466) `JournalTaxWithholding._create_or_update_tds_row`; [utils.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L40-L41) `<module>`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [utils.py L100–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L100-L115) `get_exchange_rate`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-483"></a>

### E-ACC-PRICE-TAX-483 · Stored journal exchange rate

`calculation` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

The currencies differ and a date has been resolved. The journal passes no buying or selling restriction. Take the latest Currency Exchange record through the posting date for this direction, breaking ties by descending name. If stale rates are forbidden, exclude dates on or before the posting date less `stale_days`. Return a direct result even when zero. On absence, search the opposite direction with the same dates and take the reciprocal only for a nonzero result. If neither supplies a result, disabled exchange service returns zero, otherwise lookup continues.

**Conditions**

- The currencies differ and a date has been resolved. The journal passes no buying or selling restriction.

**Steps**

1. Take the latest Currency Exchange record through the posting date for this direction, breaking ties by descending name.
2. If stale rates are forbidden, exclude dates on or before the posting date less `stale_days`.
3. Return a direct result even when zero.
4. On absence, search the opposite direction with the same dates and take the reciprocal only for a nonzero result.
5. If neither supplies a result, disabled exchange service returns zero, otherwise lookup continues.

**Settings**

- Accounts Settings `allow_stale` bypasses the lower bound determined by `stale_days`.
- Currency Exchange Settings `disabled` ends lookup after stored rates.

**Formula**

Inverse rate = 1 divided by the reverse quote.

**Evidence** [tax_withholding_entry.py L1456–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1456-L1466) `JournalTaxWithholding._create_or_update_tds_row`; [utils.py L66–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L98) `<module>`; [utils.py L115–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L115-L137) `get_exchange_rate`

---

<a id="e-acc-price-tax-484"></a>

### E-ACC-PRICE-TAX-484 · Pegged journal currency fallback

`calculation` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

Stored rates did not resolve the pair, exchange service is enabled and `allow_pegged_currencies_exchange_rates` is on. Index the pegged currency rows by source. For two pegged currencies use the ratio of target to source ratios, multiplying by the recursively resolved rate between their bases on that date if the bases differ. For only a source pegged directly to the target, use the source ratio. For only a target pegged to the source use its reciprocal. No matching peg, a missing cross rate or a falsy result allows lookup to continue.

**Conditions**

- Stored rates did not resolve the pair, exchange service is enabled and `allow_pegged_currencies_exchange_rates` is on.

**Steps**

1. Index the pegged currency rows by source.
2. For two pegged currencies use the ratio of target to source ratios, multiplying by the recursively resolved rate between their bases on that date if the bases differ.
3. For only a source pegged directly to the target, use the source ratio.
4. For only a target pegged to the source use its reciprocal.
5. No matching peg, a missing cross rate or a falsy result allows lookup to continue.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` enables the pegged currency map.

**Porting notes**

- A cyclic base mapping or a zero divisor has no local protection.

**Formula**

Cross quote = target ratio × base quote ÷ source ratio, using 1 for identical bases.

**Evidence** [tax_withholding_entry.py L1456–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1456-L1466) `JournalTaxWithholding._create_or_update_tds_row`; [utils.py L18–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L63) `<module>`; [utils.py L136–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L145) `get_exchange_rate`

---

<a id="e-acc-price-tax-485"></a>

### E-ACC-PRICE-TAX-485 · Provider fallback for journal exchange

`integration` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

Stored and enabled pegged lookups have no usable result and exchange service is enabled. Only a system user may request a missing quote from a provider. Look for a cached quote keyed by date and the original ordered currency pair. On a falsy cache result, substitute the configured peg bases where present, format the endpoint with escaped values and the query parameters with the request values, then traverse the configured response keys. Cache the positive finite numeric quote before peg adjustment for 21600 seconds. Check positivity and finiteness again on retrieval. With pegs enabled multiply by the target ratio and divide by the source ratio where present. Permission failures propagate, while other failures are logged and prompt manual rate entry before returning zero.

**Conditions**

- Stored and enabled pegged lookups have no usable result and exchange service is enabled. Only a system user may request a missing quote from a provider.

**Steps**

1. Look for a cached quote keyed by date and the original ordered currency pair.
2. On a falsy cache result, substitute the configured peg bases where present, format the endpoint with escaped values and the query parameters with the request values, then traverse the configured response keys.
3. Cache the positive finite numeric quote before peg adjustment for 21600 seconds.
4. Check positivity and finiteness again on retrieval.
5. With pegs enabled multiply by the target ratio and divide by the source ratio where present.
6. Permission failures propagate, while other failures are logged and prompt manual rate entry before returning zero.

**Settings**

- Currency Exchange Settings supplies `api_endpoint`, `req_params` and `result_key`. The request uses `currency_exchange_request_timeout` or 10 when falsy.

**Refused when**

- A non-system user without a cached quote is refused access to the external rate provider.
- A boolean provider result fails validation and leads to a manual exchange rate warning.
- A nonpositive or nonfinite provider rate fails validation and leads to a manual exchange rate warning.
- A nonpositive or nonfinite retrieved value also fails validation and leads to the same manual entry warning.
- An HTTP error status from the provider leads to the same manual entry warning and a zero rate.

**Edge cases**

- A zero fallback reaches a division in the withholding caller.

**Evidence** [tax_withholding_entry.py L1456–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1456-L1466) `JournalTaxWithholding._create_or_update_tds_row`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`

---

<a id="e-acc-price-tax-486"></a>

### E-ACC-PRICE-TAX-486 · Certificate supplier identity

`defaulting` · trigger `validate` · applies to Lower Deduction Certificate, Tax Withholding Category, Tax Withholding Entry · India-specific · confidence high

Before the other certificate checks, obtain the supplier's tax identity through the regional lookup. Set `pan_no` when that identity is present. An absent identity leaves the value unchanged. Existing certificates already referenced by a submitted entry skip this refresh.

**Conditions**

- The certificate is new or has no submitted Tax Withholding Entry referencing it.

**Steps**

1. Before the other certificate checks, obtain the supplier's tax identity through the regional lookup.
2. Set `pan_no` when that identity is present.
3. An absent identity leaves the value unchanged.
4. Existing certificates already referenced by a submitted entry skip this refresh.

**Evidence** [tax_withholding_category.py L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L252-L255) `get_tax_id_for_party`; [lower_deduction_certificate.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L45-L50) `LowerDeductionCertificate.validate`; [lower_deduction_certificate.py L56–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L56-L62) `LowerDeductionCertificate.set_pan_from_supplier`; [lower_deduction_certificate.py L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L129-L134) `LowerDeductionCertificate.is_used`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`

---

<a id="e-acc-price-tax-487"></a>

### E-ACC-PRICE-TAX-487 · Certificate fiscal bounds

`validation` · trigger `validate` · applies to Lower Deduction Certificate, Tax Withholding Category, Tax Withholding Entry · India-specific · confidence high

The certificate must end on or after its starting date. Both endpoints must fall within the fiscal year, including its boundaries. A single day is permitted.

**Conditions**

- The certificate is being validated against its selected fiscal year.

**Steps**

1. The certificate must end on or after its starting date.
2. Both endpoints must fall within the fiscal year, including its boundaries.
3. A single day is permitted.

**Refused when**

- An end before the start stops validation with a date order error.
- A start outside the fiscal year is refused with the year and offending endpoint identified.
- An end outside the fiscal year is refused with the year and offending endpoint identified.

**Edge cases**

- At withholding time a certificate is selected only when the posting date lies between `valid_from` and `valid_upto`, both ends included.

**Evidence** [tax_withholding_category.py L209–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L209-L224) `TaxWithholdingDetails.get_valid_ldc_records`; [lower_deduction_certificate.py L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L64-L74) `LowerDeductionCertificate.validate_dates`

---

<a id="e-acc-price-tax-488"></a>

### E-ACC-PRICE-TAX-488 · Certificate rate and ceiling

`validation` · trigger `validate` · applies to Lower Deduction Certificate, Tax Withholding Category, Tax Withholding Entry · India-specific · confidence high

The reduced percentage must be greater than or equal to 0 and less than 100. The certificate limit must be strictly positive, even at a zero rate.

**Conditions**

- The certificate has passed through the numeric conversion of its rate and limit.

**Refused when**

- A negative rate or one at least 100 is rejected with the permitted interval.
- A limit at or below zero is rejected with a request for a positive limit.

**Edge cases**

- The withholding lookup reads the `rate` and `certificate_limit` of the selected certificate.

**Evidence** [tax_withholding_category.py L209–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L209-L218) `TaxWithholdingDetails.get_valid_ldc_records`; [lower_deduction_certificate.py L76–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L76-L80) `LowerDeductionCertificate.validate_rate_and_limit`

**Tests cited** `TestTaxWithholdingCategory.test_ldc_at_0_rate`

---

<a id="e-acc-price-tax-489"></a>

### E-ACC-PRICE-TAX-489 · Certificate conflict lookup

`validation` · trigger `validate` · applies to Lower Deduction Certificate, Tax Withholding Category, Tax Withholding Entry · India-specific · confidence high

Compare the proposed certificate with the single other record returned by the lookup. Either new endpoint inside the old interval, or full containment of the old interval by the new one, counts as overlap. Shared endpoints conflict. A missing result or disjoint interval passes.

**Conditions**

- Another certificate is found for the same supplier, company and withholding category under a different name.

**Steps**

1. Compare the proposed certificate with the single other record returned by the lookup.
2. Either new endpoint inside the old interval, or full containment of the old interval by the new one, counts as overlap.
3. Shared endpoints conflict.
4. A missing result or disjoint interval passes.

**Refused when**

- An overlap stops the save and identifies the other certificate, supplier and category.

**Edge cases**

- The withholding lookup orders nothing, so if two valid certificates for one category exist, which one applies is not defined.

**Porting notes**

- The query does not guarantee a comparison with every other certificate.

**Evidence** [tax_withholding_category.py L209–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L209-L229) `TaxWithholdingDetails.get_valid_ldc_records`; [lower_deduction_certificate.py L82–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L82-L113) `<module>`

---

<a id="e-acc-price-tax-490"></a>

### E-ACC-PRICE-TAX-490 · Protect used certificate terms

`validation` · trigger `validate` · applies to Lower Deduction Certificate, Tax Withholding Category, Tax Withholding Entry · India-specific · confidence high

Protect the company, supplier, withholding category, supplier identity, rate and both validity endpoints. Report all changed protected fields together. The certificate limit is outside this specific check. New and unused certificates skip it.

**Conditions**

- An existing certificate has a reference from a Tax Withholding Entry with `docstatus` equal to 1.

**Steps**

1. Protect the company, supplier, withholding category, supplier identity, rate and both validity endpoints.
2. Report all changed protected fields together.
3. The certificate limit is outside this specific check.
4. New and unused certificates skip it.

**Refused when**

- Editing any protected term on a used certificate stops the save with the affected field labels.

**Edge cases**

- The withholding lookup finds certificates by `pan_no` when the supplier has a tax identity and by `supplier` otherwise, which is why these terms are fixed.

**Evidence** [tax_withholding_category.py L209–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L209-L229) `TaxWithholdingDetails.get_valid_ldc_records`; [lower_deduction_certificate.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L13-L21) `<module>`; [lower_deduction_certificate.py L115–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L115-L134) `<module>`

---

<a id="e-acc-price-tax-491"></a>

### E-ACC-PRICE-TAX-491 · Protect referenced certificate

`validation` · trigger `on_trash` · applies to Lower Deduction Certificate, Tax Withholding Category, Tax Withholding Entry · India-specific · confidence high

Check for a submitted withholding entry that refers to the certificate, regardless of its settlement status. When none exists this check allows deletion.

**Conditions**

- Deletion is requested for a lower deduction certificate.

**Refused when**

- A submitted reference prevents deletion and explains that the certificate is in use.

**Edge cases**

- Certificate consumption is computed from withholding entries that name the certificate in `lower_deduction_certificate`.

**Evidence** [tax_withholding_category.py L231–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L231-L243) `TaxWithholdingDetails.get_ldc_utilization_by_category`; [lower_deduction_certificate.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L52-L54) `LowerDeductionCertificate.on_trash`; [lower_deduction_certificate.py L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L129-L134) `LowerDeductionCertificate.is_used`

---

<a id="e-acc-price-tax-492"></a>

### E-ACC-PRICE-TAX-492 · Convert valuation without stock or assets

`state` · trigger `validate` · applies to Purchase Taxes and Charges, Purchase Invoice, Purchase Order, Purchase Receipt, Supplier Quotation · confidence high

The buying document has a tax table but no stock items and no asset items. Before testing for valuation deductions, the buying controller changes each `Valuation` or `Valuation and Total` row to `Total` and informs the user when it makes any change. Other categories remain unchanged. A document containing stock or asset items skips this conversion.

**Conditions**

- The buying document has a tax table but no stock items and no asset items.

**Steps**

1. Before testing for valuation deductions, the buying controller changes each `Valuation` or `Valuation and Total` row to `Total` and informs the user when it makes any change.
2. Other categories remain unchanged.
3. A document containing stock or asset items skips this conversion.

**Evidence** [purchase_taxes_and_charges_template.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L35-L37) `PurchaseTaxesandChargesTemplate.validate`; [buying_controller.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L69-L70) `BuyingController.validate`; [buying_controller.py L636–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L636-L639) `BuyingController.validate_stock_or_nonstock_items`; [buying_controller.py L674–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L674-L683) `BuyingController.update_tax_category`

**Tests cited** `TestPurchaseTaxesandChargesTemplate.test_deduct_with_valuation_category_in_purchase_documents`

---

<a id="e-acc-price-tax-493"></a>

### E-ACC-PRICE-TAX-493 · Inherited purchase valuation deduction

`validation` · trigger `validate` · applies to Purchase Taxes and Charges, Purchase Invoice, Purchase Order, Purchase Receipt, Supplier Quotation · confidence high

A purchase document still has a pure valuation deduction. Only non-draft source charges can supply an exception. Collect nonempty source names from item purchase orders, receipts, invoices and supplier quotations, then add `amended_from`, `return_against` and any Auto Repeat reference document. Find distinct accounts of purchase tax rows whose parent name is in this set, status is nonzero, category is `Valuation` and direction is `Deduct`. Accept the combination only on those accounts. Cancelled sources can qualify and an empty set allows no exceptions. Templates pass no exception list.

**Conditions**

- A purchase document still has a pure valuation deduction. Only non-draft source charges can supply an exception.

**Steps**

1. Collect nonempty source names from item purchase orders, receipts, invoices and supplier quotations, then add `amended_from`, `return_against` and any Auto Repeat reference document.
2. Find distinct accounts of purchase tax rows whose parent name is in this set, status is nonzero, category is `Valuation` and direction is `Deduct`.
3. Accept the combination only on those accounts.
4. Cancelled sources can qualify and an empty set allows no exceptions.
5. Templates pass no exception list.

**Refused when**

- A pure valuation deduction on an account outside this set stops validation and identifies the row and incompatible category and direction.

**Evidence** [purchase_taxes_and_charges_template.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L35-L37) `PurchaseTaxesandChargesTemplate.validate`; [buying_controller.py L641–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L641-L672) `<module>`; [accounts_controller.py L4075–4093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4093) `<module>`

**Tests cited** `TestPurchaseTaxesandChargesTemplate.test_deduct_with_valuation_category_in_purchase_documents`, `TestPurchaseTaxesandChargesTemplate.test_deduct_with_valuation_category_in_existing_purchase_receipt`, `TestPurchaseTaxesandChargesTemplate.test_deduct_with_valuation_category_in_auto_repeat_of_existing_purchase_order`

---

<a id="e-acc-price-tax-494"></a>

### E-ACC-PRICE-TAX-494 · Margin units on the form

`defaulting` · trigger `client` · applies to Pricing Rule · confidence high

The user changes `margin_type`. The pricing form describes the margin value as a percentage when the type is `Percentage`. In all other cases it describes a monetary amount. The change affects the help text alone.

**Conditions**

- The user changes `margin_type`.

**Steps**

1. The pricing form describes the margin value as a percentage when the type is `Percentage`.
2. In all other cases it describes a monetary amount.
3. The change affects the help text alone.

**Evidence** [pricing_rule.js L147–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L147-L153) `<module>`

---

<a id="e-acc-price-tax-495"></a>

### E-ACC-PRICE-TAX-495 · Automatic loyalty enrollment candidates

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.get_loyalty_programs` · applies to Loyalty Program, Customer · confidence high

The customer lookup treats a null end date as 2500-01-01. Each specified group and territory must match the customer's value or be its ancestor. Unspecified dimensions do not restrict the result. Return all qualifying program names without a company filter or a viewer-dependent tree filter.

**Conditions**

- The program has `auto_opt_in` set and today falls between its start and end inclusively.

**Steps**

1. The customer lookup treats a null end date as 2500-01-01.
2. Each specified group and territory must match the customer's value or be its ancestor.
3. Unspecified dimensions do not restrict the result.
4. Return all qualifying program names without a company filter or a viewer-dependent tree filter.

**Settings**

- Loyalty Program `auto_opt_in` enables automatic enrollment eligibility.

**Evidence** [loyalty_program.py L25–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L25-L37) `<module>`; [customer.py L675–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L675-L705) `<module>`

---

<a id="e-acc-price-tax-496"></a>

### E-ACC-PRICE-TAX-496 · Customer program and tier retention

`defaulting` · trigger `validate` · applies to Loyalty Program, Customer · confidence high

Customer validation retains a selected program. Without one it assigns the sole eligible program, leaves the field empty if none qualifies and prompts for manual selection if several qualify. An existing customer with the same program and a blank tier recovers the saved tier. A change of program skips that recovery.

**Conditions**

- The customer needs a program or has an existing saved record with an unchanged program and missing tier.

**Steps**

1. Customer validation retains a selected program.
2. Without one it assigns the sole eligible program, leaves the field empty if none qualifies and prompts for manual selection if several qualify.
3. An existing customer with the same program and a blank tier recovers the saved tier.
4. A change of program skips that recovery.

**Evidence** [loyalty_program.py L25–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L25-L37) `<module>`; [customer.py L194–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L194-L206) `Customer.validate`; [customer.py L216–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L216-L219) `Customer.validate`; [customer.py L563–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L563-L578) `Customer.set_loyalty_program`

---

<a id="e-acc-price-tax-497"></a>

### E-ACC-PRICE-TAX-497 · Omitted program in combined lookup

`integration` · trigger `called-by:get_loyalty_program_details_with_points` · applies to Loyalty Program, Customer · confidence medium

The customer check and details call have succeeded but the program argument is null. The combined lookup loads the Loyalty Program again using the original null name. For an ordinary document this passes a null filter to the value lookup, which returns no record. The combined call therefore fails before merging points even if the details lookup resolved an enrollment or used silent mode.

**Conditions**

- The customer check and details call have succeeded but the program argument is null.

**Steps**

1. The combined lookup loads the Loyalty Program again using the original null name.
2. For an ordinary document this passes a null filter to the value lookup, which returns no record.
3. The combined call therefore fails before merging points even if the details lookup resolved an enrollment or used silent mode.

**Refused when**

- A missing customer permission prevents the combined lookup.
- An unavailable document controller raises a loading error naming the type.
- With no program record returned, the document loader reports a missing Loyalty Program.

**Evidence** [loyalty_program.py L89–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L89-L106) `get_loyalty_program_details_with_points`; [document.py L367–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L367-L374) `get_doc_str`; [document.py L460–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L460-L470) `Document.__init__`; [document.py L509–552](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L509-L552) `Document.load_from_db`; [database.py L590–616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L616) `Database.get_value`; [database.py L686–691](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L686-L691) `Database.get_values`; [database.py L715–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L715-L729) `Database.get_values`

---

<a id="e-acc-price-tax-498"></a>

### E-ACC-PRICE-TAX-498 · Expression restrictions

`validation` · trigger `called-by:get_pricing_rules and the transaction-level pricing pass` · applies to Pricing Rule · confidence high

The candidate has an expression and the caller supplies a transaction document. Normalize the expression with `NFKC` and parse it as an expression. Remove excluded tracking and thumbnail utilities from dictionary namespaces through depth 3. Evaluate against the transaction fields with empty built-ins and the permitted globals including `int`, `float`, `long` as integer conversion and `round`, using guarded access and iteration. Invalid expressions drop the candidate without a visible error. No document or no expression skips evaluation.

**Conditions**

- The candidate has an expression and the caller supplies a transaction document.

**Steps**

1. Normalize the expression with `NFKC` and parse it as an expression.
2. Remove excluded tracking and thumbnail utilities from dictionary namespaces through depth 3.
3. Evaluate against the transaction fields with empty built-ins and the permitted globals including `int`, `float`, `long` as integer conversion and `round`, using guarded access and iteration.
4. Invalid expressions drop the candidate without a visible error.
5. No document or no expression skips evaluation.

**Refused when**

- A named assignment expression or lambda causes a syntax failure inside evaluation. The pricing filter suppresses that failure and excludes the rule.

**Porting notes**

- The restricted compiler supplies further language-specific guards.

**Evidence** [utils.py L117–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L117-L130) `filter_pricing_rule_based_on_condition`; [__init__.py L1633–1633](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1633-L1633) `<module>`; [__init__.py L1310–1315](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L1310-L1315) `safe_eval`; [safe_exec.py L139–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L139-L152) `safe_eval`; [safe_exec.py L163–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L163-L192) `<module>`; [safe_exec.py L912–917](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L912-L917) `<module>`; [safe_exec.py L1181–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L1181-L1192) `<module>`

**Tests cited** `TestPricingRule.test_condition_filters_item_rule_before_group_rule_selection`, `TestPricingRule.test_pricing_rule_for_condition`

---

<a id="e-acc-price-tax-499"></a>

### E-ACC-PRICE-TAX-499 · Party checks ahead of withholding

`validation` · trigger `validate` · applies to Journal Entry, Tax Withholding Entry · confidence high

The journal checks every supplied party type for registration. A receivable or payable account requires both type and party unless `party_not_required` is set. For either kind, a specified type must agree with the account classification except for Employee. Passing these checks does not itself guarantee a named Customer or Supplier for withholding.

**Conditions**

- The journal validates its account rows before withholding. Receivable and payable accounts have extra party requirements.

**Steps**

1. The journal checks every supplied party type for registration.
2. A receivable or payable account requires both type and party unless `party_not_required` is set.
3. For either kind, a specified type must agree with the account classification except for Employee.
4. Passing these checks does not itself guarantee a named Customer or Supplier for withholding.

**Refused when**

- An unregistered type is refused with its row and type identified.
- A missing required party or type stops the journal with the affected account and row identified.
- A different account classification for a supplied nonemployee type is refused with the account, party type and row.

**Evidence** [tax_withholding_entry.py L1304–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1304-L1320) `JournalTaxWithholding._setup_party_info`; [tax_withholding_entry.py L1517–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1517-L1526) `JournalTaxWithholding._is_tax_withholding_applicable`; [journal_entry.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L141-L142) `JournalEntry.validate`; [journal_entry.py L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L159-L166) `JournalEntry.validate`; [journal_entry.py L637–663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L637-L663) `JournalEntry.validate_party`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-500"></a>

### E-ACC-PRICE-TAX-500 · Dimension account table

`data-model` · trigger `called-by:AccountingDimensionFilter` · applies to Applicable On Account · confidence high

The accounting dimension filter requires an accounts table of Applicable On Account rows. Each row carries its account reference and a separate mandatory flag.

**Conditions**

- The accounting dimension filter is configured.

**Evidence** [applicable_on_account.py L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/applicable_on_account/applicable_on_account.py#L17-L21) `<module>`; [accounting_dimension_filter.json L54–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.json#L54-L60) `<module>`

---

<a id="e-acc-price-tax-501"></a>

### E-ACC-PRICE-TAX-501 · VAT settings account table

`data-model` · trigger `called-by:SouthAfricaVATSettings` · applies to South Africa VAT Account · confidence high

South Africa VAT settings require the `vat_accounts` table. Its South Africa VAT Account children hold the account references.

**Conditions**

- The South Africa VAT settings are configured.

**Evidence** [south_africa_vat_account.py L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/south_africa_vat_account/south_africa_vat_account.py#L17-L21) `<module>`; [south_africa_vat_settings.json L23–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/south_africa_vat_settings/south_africa_vat_settings.json#L23-L29) `<module>`

---

<a id="e-acc-price-tax-502"></a>

### E-ACC-PRICE-TAX-502 · Item tax dashboard

`integration` · trigger `client: form dashboard of the document type` · applies to Item Tax Template · confidence high

Use `item_tax_template` to find both quotation types, sales invoices, sales orders, delivery notes, purchase invoices, purchase orders, purchase receipts, item groups and items. The dashboard declares links only.

**Conditions**

- The item tax template dashboard loads.

**Evidence** [item_tax_template_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template_dashboard.py#L4-L13) `get_data`

---

<a id="e-acc-price-tax-503"></a>

### E-ACC-PRICE-TAX-503 · Program dashboard

`integration` · trigger `client: form dashboard of the document type` · applies to Loyalty Program · confidence high

The dashboard groups Sales Invoice and Customer references under the `loyalty_program` field. This metadata computes no balance.

**Conditions**

- The loyalty program dashboard loads.

**Evidence** [loyalty_program_dashboard.py L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program_dashboard.py#L1-L5) `get_data`

---

<a id="e-acc-price-tax-504"></a>

### E-ACC-PRICE-TAX-504 · Scheme dashboard

`integration` · trigger `client: form dashboard of the document type` · applies to Promotional Scheme · confidence high

The dashboard exposes Pricing Rule records linked through `promotional_scheme`. It does not regenerate any rules.

**Conditions**

- The promotional scheme dashboard loads.

**Evidence** [promotional_scheme_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme_dashboard.py#L4-L8) `get_data`

---

<a id="e-acc-price-tax-505"></a>

### E-ACC-PRICE-TAX-505 · Purchase tax dashboard

`integration` · trigger `client: form dashboard of the document type` · applies to Purchase Taxes and Charges Template · confidence high

The dashboard uses `taxes_and_charges` for purchase invoices, orders, receipts and supplier quotations. Tax Rule references instead use `purchase_tax_template`.

**Conditions**

- The purchase template dashboard loads.

**Evidence** [purchase_taxes_and_charges_template_dashboard.py L4–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template_dashboard.py#L4-L17) `get_data`

---

<a id="e-acc-price-tax-506"></a>

### E-ACC-PRICE-TAX-506 · Sales tax dashboard

`integration` · trigger `client: form dashboard of the document type` · applies to Sales Taxes and Charges Template · confidence high

Use `taxes_and_charges` for sales invoices, sales orders, delivery notes and POS profiles. Subscription and Tax Rule instead use `sales_tax_template`.

**Conditions**

- The sales template dashboard loads.

**Evidence** [sales_taxes_and_charges_template_dashboard.py L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template_dashboard.py#L4-L15) `get_data`

---

<a id="e-acc-price-tax-507"></a>

### E-ACC-PRICE-TAX-507 · Shipping dashboard

`integration` · trigger `called-by:get_data` · applies to Shipping Rule · confidence high

The dashboard uses `shipping_rule` for quotations on both sides, sales orders, delivery notes, sales invoices, purchase invoices, purchase orders and purchase receipts. It also declares a Payment Entry exception using `party_name` without listing that type in the displayed groups.

**Conditions**

- The shipping rule dashboard loads.

**Evidence** [shipping_rule_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule_dashboard.py#L4-L13) `get_data`

---

<a id="e-acc-price-tax-508"></a>

### E-ACC-PRICE-TAX-508 · Category dashboard

`integration` · trigger `called-by:get_data` · applies to Tax Category · confidence high

Use `tax_category` to link both quotation types, sales invoices, delivery notes, sales orders, purchase invoices, purchase receipts, customers, suppliers, items and tax rules. These are navigation groups only.

**Conditions**

- The tax category dashboard loads.

**Evidence** [tax_category_dashboard.py L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category_dashboard.py#L4-L14) `get_data`

---

<a id="e-acc-price-tax-509"></a>

### E-ACC-PRICE-TAX-509 · Withholding dashboard

`integration` · trigger `called-by:get_data` · applies to Tax Withholding Category · confidence high

The dashboard declares Supplier as the linked document using `tax_withholding_category`. No threshold calculation runs here.

**Conditions**

- The withholding category dashboard loads.

**Evidence** [tax_withholding_category_dashboard.py L1–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category_dashboard.py#L1-L2) `get_data`

---

<a id="e-acc-price-tax-510"></a>

### E-ACC-PRICE-TAX-510 · Internal transfer exclusions

`state` · trigger `validate` · applies to Pricing Rule, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

For an internal transfer the controller turns on `ignore_pricing_rule` with an alert if it was off. It separately clears `included_in_print_rate` on every inclusive tax row and alerts only if it changed a row. Other types and transfers between different companies bypass these changes.

**Conditions**

- The represented company equals the billing company and the document has an internal customer on a Sales Invoice, Delivery Note or Sales Order or an internal supplier on a Purchase Invoice, Purchase Receipt or Purchase Order.

**Steps**

1. For an internal transfer the controller turns on `ignore_pricing_rule` with an alert if it was off.
2. It separately clears `included_in_print_rate` on every inclusive tax row and alerts only if it changed a row.
3. Other types and transfers between different companies bypass these changes.

**Evidence** [pricing_rule.py L506–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L506-L514) `get_pricing_rule_for_item`; [accounts_controller.py L341–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L341-L342) `AccountsController.validate`; [accounts_controller.py L1226–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1226-L1248) `<module>`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-acc-price-tax-511"></a>

### E-ACC-PRICE-TAX-511 · Return pricing initialization

`state` · trigger `called-by:make_return_doc` · applies to Pricing Rule, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

The mapper marks the target as a return, switches on `ignore_pricing_rule`, empties the pricing rule table, links the source and clears the warehouse default. A Sales Invoice loses its debit note flag. Sales Invoice and POS Invoice inherit the source point-of-sale flag.

**Conditions**

- The return mapper prepares a target from the source transaction. The consolidated point-of-sale check applies to Sales Invoice only.

**Steps**

1. The mapper marks the target as a return, switches on `ignore_pricing_rule`, empties the pricing rule table, links the source and clears the warehouse default.
2. A Sales Invoice loses its debit note flag.
3. Sales Invoice and POS Invoice inherit the source point-of-sale flag.

**Refused when**

- A source Sales Invoice that is both consolidated and point of sale cannot be returned through this mapper. The refusal identifies the invoice.

**Evidence** [pricing_rule.py L506–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L506-L514) `get_pricing_rule_for_item`; [sales_and_purchase_return.py L828–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L828-L856) `make_return_doc`

**Tests cited** `TestPricingRule.test_ignore_pricing_rule_for_credit_note`, `TestPricingRule.test_ignore_pricing_rule_for_debit_note`

---

<a id="e-acc-price-tax-512"></a>

### E-ACC-PRICE-TAX-512 · Assemble the server pricing context

`integration` · trigger `called-by:set_missing_item_details` · applies to Pricing Rule, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

The parent has an items table. Only rows with an item code enter this lookup. Copy valid parent columns and set the document item type for Quotation, Sales Order, Delivery Note and Sales Invoice. Map a customer quotation's named party to customer and reset header pricing tracking. Overlay each item's data, restoring the parent type and name, child type and name and the parent's ignore flag or zero if absent. Default transaction date to posting date, propagate a truthy subcontracting flag and request item details without overwriting warehouse. On a removal response accumulate old rule names absent from the new selection.

**Conditions**

- The parent has an items table. Only rows with an item code enter this lookup.

**Steps**

1. Copy valid parent columns and set the document item type for Quotation, Sales Order, Delivery Note and Sales Invoice.
2. Map a customer quotation's named party to customer and reset header pricing tracking.
3. Overlay each item's data, restoring the parent type and name, child type and name and the parent's ignore flag or zero if absent.
4. Default transaction date to posting date, propagate a truthy subcontracting flag and request item details without overwriting warehouse.
5. On a removal response accumulate old rule names absent from the new selection.

**Evidence** [pricing_rule.py L478–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L478-L504) `get_pricing_rule_for_item`; [accounts_controller.py L1350–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1350-L1402) `AccountsController.set_missing_item_details`

---

<a id="e-acc-price-tax-513"></a>

### E-ACC-PRICE-TAX-513 · Validation placement for pricing

`integration` · trigger `validate` · applies to Pricing Rule, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

Check the template and tax account company when the transaction supports a tax template, then populate charges. For currency documents calculate totals with advances before checking validation-only prices. After regional and electronic invoice validation, run the transaction pricing pass except for Material Request or an enabled `ignore_pricing_rule` flag. Set total in words after that decision.

**Conditions**

- The controller checks transaction taxes before the header discount pass. Row warnings require currency metadata, a save or submit action and pricing enabled.

**Steps**

1. Check the template and tax account company when the transaction supports a tax template, then populate charges.
2. For currency documents calculate totals with advances before checking validation-only prices.
3. After regional and electronic invoice validation, run the transaction pricing pass except for Material Request or an enabled `ignore_pricing_rule` flag.
4. Set total in words after that decision.

**Evidence** [pricing_rule.py L478–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L478-L504) `get_pricing_rule_for_item`; [accounts_controller.py L347–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L347-L358) `AccountsController.validate`; [accounts_controller.py L393–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L400) `AccountsController.validate`; [accounts_controller.py L1546–1562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1546-L1562) `AccountsController.validate_applied_pricing_rules`

**Tests cited** `TestPricingRule.test_validate_applied_rule_only_checks_the_row`, `TestPricingRule.test_validate_applied_rate_rule_in_rule_uom`

---

<a id="e-acc-price-tax-514"></a>

### E-ACC-PRICE-TAX-514 · Default invoice item withholding category

`defaulting` · trigger `called-by:set_missing_item_details` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

When an invoice line has an item code and no withholding category yet, the category comes from the item: the field `sales_tax_withholding_category` for a selling transaction and `purchase_tax_withholding_category` otherwise. If the item has none, a buying transaction takes the supplier's category and a selling transaction takes the customer's category. A category already on the line is preserved, and finding a category does not by itself switch withholding on.

**Conditions**

- An invoice item has an item code and its metadata supports `tax_withholding_category`. Assignment requires a missing category and a populated lookup result.

**Steps**

1. For a selling transaction read `sales_tax_withholding_category` from the item; for any other transaction read `purchase_tax_withholding_category`.
2. With no item value use the supplier category for buying with a supplier or the customer category for selling with a customer.
3. Preserve a category already on the line.
4. A missing result leaves the line empty and a populated category alone does not switch on withholding.

**Evidence** [tax_withholding_entry.py L369–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L369-L376) `TaxWithholdingController._get_category_names`; [get_item_details.py L164–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L164-L165) `_get_item_details`; [get_item_details.py L1789–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1789-L1812) `get_tax_withholding_category`; [accounts_controller.py L1374–1377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1374-L1377) `AccountsController.set_missing_item_details`; [accounts_controller.py L1465–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1465-L1469) `AccountsController.set_missing_item_details`

**Tests cited** `TestTaxWithholdingCategory.test_multi_category_single_supplier`

---

<a id="e-acc-price-tax-515"></a>

### E-ACC-PRICE-TAX-515 · Cost center for promoted items

`defaulting` · trigger `called-by:set_missing_item_details` · applies to Pricing Rule, Promotional Scheme · confidence high

Before applying returned pricing details, fill the row from the transaction cost center or use the company default when it is missing. This also covers rows added by promotions. Preserve the cost center on a row that already has one.

**Conditions**

- An item-code row supports cost center but has none.

**Steps**

1. Before applying returned pricing details, fill the row from the transaction cost center or use the company default when it is missing.
2. This also covers rows added by promotions.
3. Preserve the cost center on a row that already has one.

**Evidence** [pricing_rule.py L478–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L478-L504) `get_pricing_rule_for_item`; [accounts_controller.py L1374–1377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1374-L1377) `AccountsController.set_missing_item_details`; [accounts_controller.py L1471–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1471-L1481) `AccountsController.set_missing_item_details`

---

<a id="e-acc-price-tax-516"></a>

### E-ACC-PRICE-TAX-516 · Transaction charge account eligibility

`validation` · trigger `validate` · applies to Purchase Taxes and Charges, Sales Taxes and Charges · confidence high

The transaction supports a taxes and charges template and a charge has an account head. After checking template availability, reject receivable or payable heads first. Then compare the cached account company with the transaction company. Empty heads bypass these two checks. The controller performs this pass before populating further tax rows.

**Conditions**

- The transaction supports a taxes and charges template and a charge has an account head.

**Steps**

1. After checking template availability, reject receivable or payable heads first.
2. Then compare the cached account company with the transaction company.
3. Empty heads bypass these two checks.
4. The controller performs this pass before populating further tax rows.

**Refused when**

- A receivable or payable head is refused with its row and classification and a request for another tax account.
- A different company stops validation and identifies the row, account and expected company.

**Evidence** [purchase_taxes_and_charges.py L17–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L17-L19) `<module>`; [accounts_controller.py L347–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L347-L353) `AccountsController.validate`; [accounts_controller.py L1676–1686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1676-L1686) `AccountsController.validate_tax_account_company`; [accounts_controller.py L4019–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4027) `validate_account_is_not_party_account`

---

<a id="e-acc-price-tax-517"></a>

### E-ACC-PRICE-TAX-517 · Pricing rule form guidance

`integration` · trigger `client` · applies to Pricing Rule · confidence high

On each refresh the pricing form fills its help field with fixed notes. The notes describe a rate rule as replacing the price list rate, and discounts as applying to one price list or to all. They describe selection by application scope, then party filters, then quantity, then priority from 0 to 20 with higher values winning. They also state a tie order of item over group over brand, customer over customer group over territory, and supplier over supplier type, and ask the user to set priority when a conflict remains.

**Edge cases**

- The text is display only; the form script does not enforce any of the described selection order.

**Porting notes**

- Treat these notes as user guidance and take selection behaviour from the server rules.

**Evidence** [pricing_rule.js L39–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L39-L113) `<module>`

---

<a id="e-acc-price-tax-518"></a>

### E-ACC-PRICE-TAX-518 · Loyalty program form guidance

`integration` · trigger `client` · applies to Loyalty Program · confidence high

At form setup the loyalty program form supplies fixed help notes. The notes say points come from invoiced spend and the collection factor, tiers may vary the collection factor while one conversion factor serves redemption, and multi-tier customers move tiers by spend. They say an empty or 0 expiry duration means unlimited expiry, automatic opt-in links customers on save, and a customer belongs to only one program.

**Edge cases**

- The text is display only and performs no check of its own.

**Porting notes**

- Verify each stated behaviour against the server rules before relying on the notes.

**Evidence** [loyalty_program.js L7–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.js#L7-L45) `<module>`

---

<a id="e-acc-price-tax-519"></a>

### E-ACC-PRICE-TAX-519 · Loyalty value filled in before invoice totals

`calculation` · trigger `validate` · applies to Sales Invoice · confidence high

During Sales Invoice validation, before the common controller validation computes totals, the invoice writes `loyalty_amount` for a redemption so that the totals can count it as paid. It does so only when `redeem_loyalty_points` and `loyalty_points` are both set and the invoice is not consolidated. The program is the one on the invoice, or else the customer's `loyalty_program`; the value is the points multiplied by the program's `conversion_factor`. No balance, sign, company or ceiling check happens at this step; those follow later in the same validation.

**Conditions**

- `redeem_loyalty_points` and `loyalty_points` are set.
- The invoice is not consolidated (`is_consolidated`).

**Edge cases**

- When no program can be resolved, `loyalty_amount` is left as it was.

**Porting notes**

- The order matters: the value must exist before totals are calculated.

**Formula**

`loyalty_amount` = `loyalty_points` × `conversion_factor` (converted to float, no explicit precision).

**Evidence** [sales_invoice.py L354–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L354-L355) `SalesInvoice.validate`; [sales_invoice.py L454–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L454-L460) `SalesInvoice.set_loyalty_amount`; [loyalty_program.py L222–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L222-L225) `get_loyalty_program`; [loyalty_program.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L228-L230) `get_loyalty_amount`

---

<a id="e-acc-price-tax-521"></a>

### E-ACC-PRICE-TAX-521 · On-demand shipping rule application

`integration` · trigger `api:apply_shipping_rule (document method), client when shipping_rule is chosen, and calculate_net_weight` · applies to transaction documents with a shipping rule · confidence high

A document method applies the chosen shipping rule outside the normal totals pass. When `shipping_rule` is filled it loads the Shipping Rule, applies it to the document and then recalculates taxes and totals; with no rule it does nothing. This method has no point-of-sale exemption, unlike the totals pass, which skips shipping rules when `is_pos` is set. Recomputing the net weight, as the sum of each item's `total_weight` (zero when missing), also runs it.

**Conditions**

- `shipping_rule` is filled on the document.

**Steps**

1. Load the Shipping Rule and apply it to the document.
2. Recalculate taxes and totals.

**Edge cases**

- If the request fails, the form clears the chosen `shipping_rule`.

**Formula**

`total_net_weight` = sum of item `total_weight`, missing values counted as zero.

**Evidence** [accounts_controller.py L1883–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1883-L1888) `<module>`; [transaction_base.py L694–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L694-L696) `<module>`; [taxes_and_totals.py L548–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L548-L551) `calculate_taxes_and_totals.calculate_shipping_charges`; [transaction.js L1672–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1672-L1684) `<module>`; [shipping_rule.py L102–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L102-L131) `ShippingRule.apply`

---

<a id="e-acc-price-tax-522"></a>

### E-ACC-PRICE-TAX-522 · Split withholding rows are not marked submitted

`state` · trigger `on_submit (partial adjustment), on_cancel (return linkage reversal)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence medium

The row inserted for a partial adjustment and the row inserted when a return linkage is reversed are made with the framework document copy helper. Outside test mode the helper clears `docstatus` on the copy, and the insert does not set it back, so the new row is stored as a draft row under the old parent. Queries in this module that require `docstatus` 1, such as the search for open entries and the renumbering of rows, therefore do not see it.

**Conditions**

- The application is not running in test mode.

**Edge cases**

- In test mode the copy keeps the submitted `docstatus`, so the automated tests do not show this behaviour.
- For a return linkage reversal this means the newly opened under-withheld amount would not be offered to later offsetting.

**Porting notes**

- Decide explicitly whether these rows count as submitted; the tests assume that they do.

**Open questions**

- No database hook or later save that sets `docstatus` on these rows was found in the cited code; confirm against a running system.

**Evidence** [tax_withholding_entry.py L198–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L198-L200) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L324–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L324-L338) `TaxWithholdingEntry._handle_return_invoice_cancellation`; [document.py L4054–4069](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4054-L4069) `copy_doc`; [document.py L1080–1085](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1080-L1085) `Document.set_docstatus`; [tax_withholding_entry.py L736–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L736-L742) `TaxWithholdingController._get_historical_entries`; [tax_withholding_entry.py L1536–1540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1536-L1540) `_reset_idx`

---

<a id="e-acc-price-tax-523"></a>

### E-ACC-PRICE-TAX-523 · Status after cancellation is not written back

`state` · trigger `on_cancel` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence medium

When a voucher is cancelled, each of its withholding rows first releases its counterparts and then has its status derived again, which gives `Cancelled` for a cancelled row. This happens in the cancel hook, which the framework runs after it has already written the parent and child rows, and this code issues no save of the rows afterwards. The stored status of the cancelled rows can therefore remain the earlier value while their `docstatus` is 2.

**Conditions**

- The voucher is being cancelled.

**Edge cases**

- Readers of the history exclude these rows by requiring `docstatus` 1, not by their status.

**Porting notes**

- Do not rely on the status alone to recognise cancelled withholding rows.

**Open questions**

- A save of the child rows later in the same request by a caller outside this module was not searched exhaustively.

**Evidence** [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`; [tax_withholding_entry.py L60–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L60-L62) `TaxWithholdingEntry.get_status`; [document.py L856–866](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L856-L866) `Document._save`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [tax_withholding_entry.py L715–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L715-L716) `TaxWithholdingController._base_threshold_query`

---

<a id="e-acc-price-tax-524"></a>

### E-ACC-PRICE-TAX-524 · Payment amounts after tax are not refreshed by withholding

`calculation` · trigger `validate` · applies to Payment Entry · confidence medium

During payment validation the payment amounts are set, the taxes are applied and the amounts after tax are computed before the withholding controller runs. The controller then rewrites the withholding tax rows and recalculates only the taxes. It does not recompute the after-tax paid and received amounts, so on that save they reflect the tax rows as they stood before this withholding calculation.

**Conditions**

- The withholding calculation changes a tax row that is not included in the paid amount.

**Steps**

1. Set amounts, apply taxes and compute the after-tax amounts from tax rows outside the paid amount.
2. Run withholding validation, which applies taxes again.

**Edge cases**

- On the first save of a new payment the generated withholding row is missing from these amounts.
- Submitting validates again, so the amounts then use the rows kept from the previous save, which the amount step reads before the controller regenerates them.

**Porting notes**

- Recompute the after-tax amounts once withholding rows are final.

**Open questions**

- Whether a browser or later server step refreshes these fields before they are used was not established.

**Formula**

After-tax paid amount = `paid_amount` + excluded base tax ÷ `source_exchange_rate`, with Deduct rows negative.

**Evidence** [payment_entry.py L191–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L191-L204) `PaymentEntry.validate`; [payment_entry.py L1202–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1202-L1222) `PaymentEntry.set_amounts_after_tax`; [tax_withholding_entry.py L1256–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1256-L1257) `PaymentTaxWithholding.calculate_taxes_and_totals`; [payment_entry.py L1173–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1173-L1176) `PaymentEntry.apply_taxes`

---
