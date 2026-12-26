---
title: "E-ACC-PRICE-TAX: rules 361 to 480"
description: "Rule catalogue for Pricing rules, promotions, tax rules, tax templates and tax withholding, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Pricing rules, promotions, tax rules, tax templates and tax withholding](/kb/accounting/e-acc-price-tax/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-price-tax-361"></a>

### E-ACC-PRICE-TAX-361 · Unique withholding company

`validation` · trigger `validate` · applies to Tax Withholding Category · confidence high

A company occurs in the account mapping table. Track company names across all mappings. A later account cannot create another mapping for the same company. A repeated company is refused and identified by name.

**Conditions**

- A company occurs in the account mapping table.

**Refused when**

- A repeated company is refused and identified by name.

**Evidence** [tax_withholding_category.py L68–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L68-L75) `TaxWithholdingCategory.validate_companies_and_accounts`

---

<a id="e-acc-price-tax-362"></a>

### E-ACC-PRICE-TAX-362 · Withholding account uniqueness and ownership

`validation` · trigger `validate` · applies to Tax Withholding Category · confidence high

After checking company uniqueness, the withholding category rejects an account already mapped in another row. For a new account it checks the cached company and requires a leaf account belonging to the selected company. It records the account as seen only after both checks pass.

**Conditions**

- The company passed its uniqueness check.

**Refused when**

- A repeated account is rejected by name.
- An account from a different company blocks its row and identifies the required company.
- A group account blocks its row and prompts for a leaf.

**Evidence** [tax_withholding_category.py L69–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L69-L71) `TaxWithholdingCategory.validate_companies_and_accounts`; [tax_withholding_category.py L77–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L77-L82) `TaxWithholdingCategory.validate_companies_and_accounts`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`

---

<a id="e-acc-price-tax-363"></a>

### E-ACC-PRICE-TAX-363 · Withholding threshold order

`validation` · trigger `validate` · applies to Tax Withholding Category · confidence high

Both cumulative and single thresholds are truthy. Allow a cumulative limit equal to or above the single limit. A zero or missing limit bypasses comparison. A smaller cumulative threshold fails and the row is identified.

**Conditions**

- Both cumulative and single thresholds are truthy.

**Refused when**

- A smaller cumulative threshold fails and the row is identified.

**Evidence** [tax_withholding_category.py L84–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L84-L91) `TaxWithholdingCategory.validate_thresholds`

---

<a id="e-acc-price-tax-364"></a>

### E-ACC-PRICE-TAX-364 · First applicable withholding rate

`integration` · trigger `called-by:TaxWithholdingDetails.get (from invoice, payment entry and journal entry validate)` · applies to Tax Withholding Category · confidence high

The posting date lies between row dates inclusive and normalized group strings match. Scan rates in stored order. Return the first match, including a shared boundary day. Missing and empty group values compare equivalently as text. If no row qualifies, report missing withholding data for the date.

**Conditions**

- The posting date lies between row dates inclusive and normalized group strings match.

**Steps**

1. Scan rates in stored order.
2. Return the first match, including a shared boundary day.
3. Missing and empty group values compare equivalently as text.

**Refused when**

- If no row qualifies, report missing withholding data for the date.

**Evidence** [tax_withholding_category.py L93–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L93-L100) `TaxWithholdingCategory.get_applicable_tax_row`

**Tests cited** `TestTaxWithholdingCategory.test_tds_withholding_group_different_rates`, `TestTaxWithholdingCategory.test_null_and_empty_tax_withholding_group_are_equivalent`

---

<a id="e-acc-price-tax-365"></a>

### E-ACC-PRICE-TAX-365 · Withholding account resolution

`integration` · trigger `called-by:TaxWithholdingDetails.get (from invoice, payment entry and journal entry validate)` · applies to Tax Withholding Category · confidence high

A company account is requested from the category. Return the first mapping for that exact company. No cross-company fallback is used. If no mapping matches, stop and identify the missing company and category.

**Conditions**

- A company account is requested from the category.

**Refused when**

- If no mapping matches, stop and identify the missing company and category.

**Evidence** [tax_withholding_category.py L102–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L102-L111) `TaxWithholdingCategory.get_company_account`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds_with_account_change`

---

<a id="e-acc-price-tax-366"></a>

### E-ACC-PRICE-TAX-366 · Party tax identity

`integration` · trigger `called-by:TaxWithholdingDetails.__init__, LowerDeductionCertificate.set_pan_from_supplier` · applies to Tax Withholding Category · confidence high

Withholding details are initialized for category names, group, posting date, party and company. Retain the inputs and obtain the tax identifier from the party record. Dispatch via regional overrides, using local company country when set, otherwise country flag or system country. Use the last registered implementation for the current region and function, falling back to the party’s `tax_id`.

**Conditions**

- Withholding details are initialized for category names, group, posting date, party and company.

**Steps**

1. Retain the inputs and obtain the tax identifier from the party record.
2. Dispatch via regional overrides, using local company country when set, otherwise country flag or system country.
3. Use the last registered implementation for the current region and function, falling back to the party’s `tax_id`.

**Settings**

- System Settings `country` supplies the region if no company or country flag is set.

**Edge cases**

- The India Compliance application replaces this lookup for companies in India ([E-ACC-PRICE-TAX-367](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-367)).

**Evidence** [tax_withholding_category.py L115–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L115-L130) `TaxWithholdingDetails.__init__`; [tax_withholding_category.py L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L252-L255) `get_tax_id_for_party`; [__init__.py L121–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L155) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_tax_id_is_set_in_all_generated_entries_from_party_doctype`, `TestTaxWithholdingCategory.test_threshold_considers_two_parties_with_same_tax_id_with_overrided_hook`

---

<a id="e-acc-price-tax-367"></a>

### E-ACC-PRICE-TAX-367 · India party identifier

`integration` · trigger `called-by:get_tax_id_for_party` · applies to Tax Withholding Category · India-specific · confidence high

India is the resolved region and the India Compliance override wins registration order. Read `pan` for a Customer or Supplier from the party master. Return an empty string for other party types. Without this override the standard hook reads `tax_id`.

**Conditions**

- India is the resolved region and the India Compliance override wins registration order.

**Steps**

1. Read `pan` for a Customer or Supplier from the party master.
2. Return an empty string for other party types.
3. Without this override the standard hook reads `tax_id`.

**Evidence** [tax_withholding_category.py L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L252-L255) `get_tax_id_for_party`; [__init__.py L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L145-L153) `allow_regional.caller`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L413–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L413-L417) `<module>`; [tax_withholding_category.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/tax_withholding_category.py#L1-L9) `<module>`

---

<a id="e-acc-price-tax-368"></a>

### E-ACC-PRICE-TAX-368 · Category detail map

`defaulting` · trigger `called-by:TaxWithholdingController._get_category_details (validate of Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Category · confidence high

The requested category collection is nonempty. Obtain certificate details once. For each cached category resolve the dated group rate and company account. Store name, description, account, rate, period, both thresholds, deduction basis, rounding, excess and threshold switches, zero taxable balance and party tax identifier. Overlay available certificate fields by category. Empty input returns an empty map.

**Conditions**

- The requested category collection is nonempty.

**Steps**

1. Obtain certificate details once.
2. For each cached category resolve the dated group rate and company account.
3. Store name, description, account, rate, period, both thresholds, deduction basis, rounding, excess and threshold switches, zero taxable balance and party tax identifier.
4. Overlay available certificate fields by category.
5. Empty input returns an empty map.

**Edge cases**

- The detail constructor does not explicitly copy the group into the result.
- A category with no rate row for the posting date and group, or with no account for the company, stops the whole validation ([E-ACC-PRICE-TAX-364](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-364) and [E-ACC-PRICE-TAX-365](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-365)).

**Evidence** [tax_withholding_category.py L132–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L132-L173) `TaxWithholdingDetails.get`

**Tests cited** `TestTaxWithholdingCategory.test_tds_withholding_group_different_rates`, `TestTaxWithholdingCategory.test_multi_category_single_supplier`, `TestTaxWithholdingCategory.test_tax_id_is_set_in_all_generated_entries_from_party_doctype`

---

<a id="e-acc-price-tax-369"></a>

### E-ACC-PRICE-TAX-369 · Certificate candidates

`integration` · trigger `called-by:TaxWithholdingDetails.get` · applies to Tax Withholding Category · confidence high

Only suppliers are eligible and at least one matching record must exist. Read certificate name, category, rate and limit for the company and requested categories with inclusive validity at posting. Match `pan_no` to tax identity when available and supplier otherwise. There is no explicit submission filter. Nonsuppliers and no matches produce empty details.

**Conditions**

- Only suppliers are eligible and at least one matching record must exist.

**Steps**

1. Read certificate name, category, rate and limit for the company and requested categories with inclusive validity at posting.
2. Match `pan_no` to tax identity when available and supplier otherwise.
3. There is no explicit submission filter.
4. Nonsuppliers and no matches produce empty details.

**Evidence** [tax_withholding_category.py L175–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L175-L191) `TaxWithholdingDetails.get_ldc_details`; [tax_withholding_category.py L209–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L209-L229) `TaxWithholdingDetails.get_valid_ldc_records`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`

---

<a id="e-acc-price-tax-370"></a>

### E-ACC-PRICE-TAX-370 · Certificate consumption

`calculation` · trigger `called-by:TaxWithholdingDetails.get_ldc_details` · applies to Tax Withholding Category · confidence high

Submitted Settled or Over Withheld entries match company, party type, categories and certificates plus tax identifier when present or party otherwise. Group by certificate and sum signed taxable amounts, without a further date cutoff. Returns can restore capacity. Duplicate and under-withheld entries do not count.

**Conditions**

- Submitted Settled or Over Withheld entries match company, party type, categories and certificates plus tax identifier when present or party otherwise.

**Steps**

1. Group by certificate and sum signed taxable amounts, without a further date cutoff.
2. Returns can restore capacity.
3. Duplicate and under-withheld entries do not count.

**Formula**

Consumed capacity = sum of `taxable_amount` per eligible certificate.

**Evidence** [tax_withholding_category.py L231–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L231-L249) `TaxWithholdingDetails.get_ldc_utilization_by_category`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`, `TestTaxWithholdingCategory.test_return_reverses_at_certificate_rate_and_gives_limit_back`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`

---

<a id="e-acc-price-tax-371"></a>

### E-ACC-PRICE-TAX-371 · Certificate remainder

`calculation` · trigger `called-by:TaxWithholdingDetails.get` · applies to Tax Withholding Category · confidence high

The supplier has eligible certificates. Subtract consumption or zero from each limit. Skip exactly zero remainders. Store certificate, balance and rate by category, replacing a prior record on later matches. Negative balances are retained at this stage.

**Conditions**

- The supplier has eligible certificates.

**Steps**

1. Subtract consumption or zero from each limit.
2. Skip exactly zero remainders.
3. Store certificate, balance and rate by category, replacing a prior record on later matches.
4. Negative balances are retained at this stage.

**Porting notes**

- No explicit candidate ordering resolves competing certificates.
- Separate reads of consumption and later submission leave concurrent certificate uses competing for the same capacity.

**Formula**

Unused capacity = `certificate_limit` − consumed amount.

**Evidence** [tax_withholding_category.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L190-L207) `TaxWithholdingDetails.get_ldc_details`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`, `TestTaxWithholdingCategory.test_ldc_at_0_rate`

---

<a id="e-acc-price-tax-372"></a>

### E-ACC-PRICE-TAX-372 · Entry status precedence

`state` · trigger `validate, on_cancel (called-by:TaxWithholdingController._process_withholding_entries and TaxWithholdingController.on_cancel)` · applies to Tax Withholding Entry · confidence high

In derived status, cancellation takes precedence and yields `Cancelled`. Otherwise no withholding name and no populated reason means Under Withheld, even without a taxable name. Next, no taxable name means Over Withheld. All remaining entries are Settled. A supplied status is retained verbatim.

**Conditions**

- The entry uses a supplied status if truthy. Only a missing or falsy status invokes derivation.

**Steps**

1. In derived status, cancellation takes precedence and yields `Cancelled`.
2. Otherwise no withholding name and no populated reason means Under Withheld, even without a taxable name.
3. Next, no taxable name means Over Withheld.
4. All remaining entries are Settled.
5. A supplied status is retained verbatim.

**Edge cases**

- During validation each row passes its stored status back in, so a row that already has a status keeps it even if its document links were edited; only rows without a status are derived. On cancellation the status is derived afresh.

**Evidence** [tax_withholding_entry.py L54–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L54-L58) `TaxWithholdingEntry.set_status`; [tax_withholding_entry.py L60–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L60-L73) `TaxWithholdingEntry.get_status`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`; [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`

**Tests cited** `TestTaxWithholdingCategory.test_tax_withholding_entry_status_determination`

---

<a id="e-acc-price-tax-373"></a>

### E-ACC-PRICE-TAX-373 · At least one parent link

`validation` · trigger `validate (every withholding row, generated or manual, of Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry · confidence high

Compare each side’s type and name to the parent. A difference in either component makes that side external. At least one of the taxable and withholding links must equal the full parent identity. This check also treats missing link components as different. If both sides differ from the parent reject the adjustment and identify its row.

**Conditions**

- Compare each side’s type and name to the parent.

**Steps**

1. A difference in either component makes that side external.
2. At least one of the taxable and withholding links must equal the full parent identity.
3. This check also treats missing link components as different.

**Refused when**

- If both sides differ from the parent reject the adjustment and identify its row.

**Evidence** [tax_withholding_entry.py L75–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L75-L81) `TaxWithholdingEntry.validate_adjustments`; [tax_withholding_entry.py L99–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L99-L101) `TaxWithholdingEntry.is_taxable_different`; [tax_withholding_entry.py L104–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L104-L105) `TaxWithholdingEntry.is_withholding_different`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`

**Tests cited** `TestTaxWithholdingCategory.test_manual_tax_withholding_validation`

---

<a id="e-acc-price-tax-374"></a>

### E-ACC-PRICE-TAX-374 · Withholding tolerance

`validation` · trigger `validate (every withholding row, generated or manual, of Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry · confidence high

A withholding name exists and no under-withholding reason is set. Round the percentage calculation to withholding amount field precision and compare the absolute discrepancy. Accept a difference of exactly 0.5. Missing withholding name or any truthy reason bypasses validation. If discrepancy exceeds 0.5, reject the row and give supplied and computed amounts.

**Conditions**

- A withholding name exists and no under-withholding reason is set.

**Steps**

1. Round the percentage calculation to withholding amount field precision and compare the absolute discrepancy.
2. Accept a difference of exactly 0.5.
3. Missing withholding name or any truthy reason bypasses validation.

**Refused when**

- If discrepancy exceeds 0.5, reject the row and give supplied and computed amounts.

**Formula**

Expected = `flt`(`taxable_amount` × `tax_rate` ÷ 100, withholding amount precision).

**Evidence** [tax_withholding_entry.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L83-L97) `TaxWithholdingEntry.validate_tax_withheld_amount`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tds_rounding_with_decimal_amounts`, `TestTaxWithholdingCategory.test_invalid_withholding_amount_validation`

---

<a id="e-acc-price-tax-375"></a>

### E-ACC-PRICE-TAX-375 · Adjustment dispatch

`state` · trigger `on_submit (Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry)` · applies to Tax Withholding Entry · confidence high

Only Settled rows on submission participate. For each child use the taxable side first when its type or name differs from the parent. Otherwise use a different withholding side. No differing side or a nonsettled status produces no historical update.

**Conditions**

- Only Settled rows on submission participate.

**Steps**

1. For each child use the taxable side first when its type or name differs from the parent.
2. Otherwise use a different withholding side.
3. No differing side or a nonsettled status produces no historical update.

**Evidence** [tax_withholding_entry.py L99–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L99-L101) `TaxWithholdingEntry.is_taxable_different`; [tax_withholding_entry.py L104–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L104-L105) `TaxWithholdingEntry.is_withholding_different`; [tax_withholding_entry.py L107–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L107-L116) `TaxWithholdingEntry._process_tax_withholding_adjustments`; [tax_withholding_entry.py L1157–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1157-L1160) `TaxWithholdingController.on_submit`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`

---

<a id="e-acc-price-tax-376"></a>

### E-ACC-PRICE-TAX-376 · Find offset candidates

`integration` · trigger `on_submit` · applies to Tax Withholding Entry · confidence high

A settled adjustment references a different document on one side. Find submitted entries of the same category and that side’s type and name. Require Under Withheld for taxable matching and Over Withheld for withholding matching. Match the corresponding amount except at a falsy rate where taxable amount always controls. Initialize absolute demand and sign, taking zero as positive.

**Conditions**

- A settled adjustment references a different document on one side.

**Steps**

1. Find submitted entries of the same category and that side’s type and name.
2. Require Under Withheld for taxable matching and Over Withheld for withholding matching.
3. Match the corresponding amount except at a falsy rate where taxable amount always controls.
4. Initialize absolute demand and sign, taking zero as positive.

**Porting notes**

- There is no explicit sort, group, party, company or date filter on this lookup.

**Evidence** [tax_withholding_entry.py L118–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L118-L153) `TaxWithholdingEntry._adjust_against_old_entries`

**Tests cited** `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_partial_adjustment_and_rate_change`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_rate_change`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_zero_rate`

---

<a id="e-acc-price-tax-377"></a>

### E-ACC-PRICE-TAX-377 · Consume matching historical entries

`calculation` · trigger `on_submit` · applies to Tax Withholding Entry · confidence high

The old amount is not opposite in sign to the selected current amount. In returned order match the smaller of absolute old amount and remaining demand. Write matched values directly for a full match, including a zero old amount, and split partial matches. Subtract the matched magnitude and stop at nonpositive remainder, then reindex affected parents. Exhausting the loop without that break fails even for an empty result. Exhaustion without completing the adjustment identifies the row, required status and remaining amount.

**Conditions**

- The old amount is not opposite in sign to the selected current amount.

**Steps**

1. In returned order match the smaller of absolute old amount and remaining demand.
2. Write matched values directly for a full match, including a zero old amount, and split partial matches.
3. Subtract the matched magnitude and stop at nonpositive remainder, then reindex affected parents.
4. Exhausting the loop without that break fails even for an empty result.

**Refused when**

- Exhaustion without completing the adjustment identifies the row, required status and remaining amount.

**Edge cases**

- The remaining demand is a plain decimal difference that is not rounded before the test for zero or less, so a tiny floating point residue after the last candidate would still raise the shortage error.
- Renumbering covers only parents that received a split copy: their rows with `docstatus` 1 are numbered again from 1.

**Porting notes**

- Updates precede this possible failure and require rollback as one transaction.
- The match loop updates historical rows before its final shortage check. Roll back all updates on failure. Concurrent adjustments can compete for the same open amount.

**Formula**

Matched fraction = matched magnitude ÷ absolute old amount, or zero for a zero denominator.

**Evidence** [tax_withholding_entry.py L150–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L150-L171) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L204–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L204-L215) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L1533–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1533-L1546) `_reset_idx`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_partial_adjustment_and_rate_change`

---

<a id="e-acc-price-tax-378"></a>

### E-ACC-PRICE-TAX-378 · Mark counterpart duplicate

`state` · trigger `on_submit` · applies to Tax Withholding Entry · confidence high

A prior entry is being matched wholly or partially. Populate the opposite link’s type, name and date from the current row and its amount times the matched fraction. Copy tax rate, mark Duplicate and clear the reason. When filling taxable data also copy currency, conversion rate, reason and certificate. Category remains unchanged.

**Conditions**

- A prior entry is being matched wholly or partially.

**Steps**

1. Populate the opposite link’s type, name and date from the current row and its amount times the matched fraction.
2. Copy tax rate, mark Duplicate and clear the reason.
3. When filling taxable data also copy currency, conversion rate, reason and certificate.
4. Category remains unchanged.

**Edge cases**

- The fraction is measured against the old row, while it is applied to the whole opposite amount of the current row. When one adjustment row is matched with several old rows that are each consumed completely, every one of those old rows receives the full opposite amount of the current row, not a share of it.
- A fully matched old row takes the current tax rate as written here; its own matched-side amount is not recalculated at that rate.

**Evidence** [tax_withholding_entry.py L217–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L217-L241) `TaxWithholdingEntry._get_values_to_update`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_rate_change`

---

<a id="e-acc-price-tax-379"></a>

### E-ACC-PRICE-TAX-379 · Retain open balance

`calculation` · trigger `on_submit` · applies to Tax Withholding Entry · confidence high

The historical magnitude exceeds the matched part. Update the original row with the signed remainder on the matching amount. Round its opposite amount times the unused fraction to that field’s precision. The explicit matching amount assignment occurs last.

**Conditions**

- The historical magnitude exceeds the matched part.

**Steps**

1. Update the original row with the signed remainder on the matching amount.
2. Round its opposite amount times the unused fraction to that field’s precision.
3. The explicit matching amount assignment occurs last.

**Edge cases**

- At a falsy current rate the matching amount is the taxable amount. When the old row is over-withheld in that case, the other amount computed by the helper is also the taxable amount and is then overwritten by the signed remainder, so the old row keeps its full withholding amount.

**Formula**

Balance = (old magnitude − match) × current direction. Other balance = round(old other amount × (1 − fraction), field precision).

**Evidence** [tax_withholding_entry.py L172–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L172-L180) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L243–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L243-L251) `TaxWithholdingEntry._get_balance_values_to_update`; [tax_withholding_entry.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L132-L133) `TaxWithholdingEntry._adjust_against_old_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_partial_adjustment_and_rate_change`

---

<a id="e-acc-price-tax-380"></a>

### E-ACC-PRICE-TAX-380 · Insert matched split

`state` · trigger `on_submit` · applies to Tax Withholding Entry · confidence high

The historical row was partially matched. For the copied match replace both amounts by old amounts times matched fraction. If rate changed to zero clear withheld money. For another changed rate recalculate taxable value from the proportional withholding at taxable field precision. Insert the amended copy and queue its original parent for reindexing.

**Conditions**

- The historical row was partially matched.

**Steps**

1. For the copied match replace both amounts by old amounts times matched fraction.
2. If rate changed to zero clear withheld money.
3. For another changed rate recalculate taxable value from the proportional withholding at taxable field precision.
4. Insert the amended copy and queue its original parent for reindexing.

**Edge cases**

- The split row is a copy of the old row, so it stays attached to the old parent document. The copy helper clears `docstatus` outside test mode ([E-ACC-PRICE-TAX-522](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-522)).

**Formula**

Changed nonzero rate taxable value = round(proportional withholding × 100 ÷ new rate, taxable precision).

**Evidence** [tax_withholding_entry.py L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L153-L153) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L182–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L182-L202) `TaxWithholdingEntry._adjust_against_old_entries`

**Tests cited** `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_partial_adjustment_and_rate_change`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_zero_rate`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_partial_invoice_adjustment`

---

<a id="e-acc-price-tax-381"></a>

### E-ACC-PRICE-TAX-381 · Reopen taxable counterpart

`state` · trigger `on_cancel` · applies to Tax Withholding Entry · confidence high

The cancelling entry was Settled or Duplicate and its taxable reference differs from its parent. Find other submitted rows matching category and both document links. Clear their withholding name, type and date, zero the withheld amount, blank the reason and certificate and set them to Under Withheld. Entries with any other status trigger no reference cleanup.

**Conditions**

- The cancelling entry was Settled or Duplicate and its taxable reference differs from its parent.

**Steps**

1. Find other submitted rows matching category and both document links.
2. Clear their withholding name, type and date, zero withheld amount, blank reason and certificate and set Under Withheld.
3. Other prior statuses bypass reference cleanup.

**Edge cases**

- Rows of the voucher being cancelled are not matched by the submitted-row filter. The status derived for the cancelling row afterwards is covered by [E-ACC-PRICE-TAX-523](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-523).

**Evidence** [tax_withholding_entry.py L254–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L254-L281) `TaxWithholdingEntry._clear_old_references`; [tax_withholding_entry.py L1162–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1165) `TaxWithholdingController.on_cancel`

**Tests cited** `TestTaxWithholdingCategory.test_tds_payment_entry_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation_and_adjustment`

---

<a id="e-acc-price-tax-382"></a>

### E-ACC-PRICE-TAX-382 · Reopen withholding counterpart

`state` · trigger `on_cancel` · applies to Tax Withholding Entry · confidence high

The entry is Settled or Duplicate with parent taxable link and different withholding link. Target other submitted rows with the same category and both references. For nonnegative taxable amount blank taxable type and name, null taxable date and mark Over Withheld without zeroing amounts. Negative taxable amounts take return repair instead.

**Conditions**

- The entry is Settled or Duplicate with parent taxable link and different withholding link.
- The status of the cancelling entry is one of Settled or Duplicate, and only rows with `docstatus` 1 are changed.

**Steps**

1. Target other submitted rows with the same category and both references.
2. For nonnegative taxable amount blank taxable type and name, null taxable date and mark Over Withheld without zeroing amounts.
3. Negative taxable amounts take return repair instead.

**Evidence** [tax_withholding_entry.py L254–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L254-L268) `TaxWithholdingEntry._clear_old_references`; [tax_withholding_entry.py L283–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L283-L297) `TaxWithholdingEntry._clear_old_references`

**Tests cited** `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation_and_adjustment`

---

<a id="e-acc-price-tax-383"></a>

### E-ACC-PRICE-TAX-383 · Reverse return linkage

`state` · trigger `on_cancel` · applies to Tax Withholding Entry · confidence high

The negative taxable cancellation branch selects historical counterparts. Reset each counterpart’s taxable identity and date to its own withholding identity and date. Skip copying when its withholding is zero. Otherwise insert a copy with absolute taxable amount, zero withholding, Under Withheld status, empty reason, taxable link to the old withholding document and cleared withholding link and date. Reindex parents of inserted copies.

**Conditions**

- The negative taxable cancellation branch selects historical counterparts.

**Steps**

1. Reset each counterpart’s taxable identity and date to its own withholding identity and date.
2. Skip copying when its withholding is zero.
3. Otherwise insert a copy with absolute taxable amount, zero withholding, Under Withheld status, empty reason, taxable link to the old withholding document and cleared withholding link and date.
4. Reindex parents of inserted copies.

**Edge cases**

- The update of a counterpart changes only its taxable type, name and date; its amounts and status stay as they were. The inserted copy is made from the counterpart as it is loaded after that update, and outside test mode it is stored without the submitted `docstatus` ([E-ACC-PRICE-TAX-522](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-522)).

**Evidence** [tax_withholding_entry.py L283–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L283-L286) `TaxWithholdingEntry._clear_old_references`; [tax_withholding_entry.py L299–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L299-L342) `TaxWithholdingEntry._handle_return_invoice_cancellation`

**Tests cited** `TestTaxWithholdingCategory.test_tds_for_return_invoices`

---

<a id="e-acc-price-tax-384"></a>

### E-ACC-PRICE-TAX-384 · Reindex split histories

`state` · trigger `on_submit (after partial adjustments), on_cancel (after a return linkage reversal)` · applies to Tax Withholding Entry · confidence high

After split rows were inserted, the withholding rows of each affected parent are renumbered. For each parent type and name, the rows with `docstatus` 1 are listed in the order the database returns them and given `idx` values starting at 1. The values are written in one bulk update that does not change the modification timestamps. Nothing is written when there is nothing to number.

**Conditions**

- At least one affected parent has submitted withholding children.

**Steps**

1. For each parent type and name enumerate submitted entries in returned order beginning at one.
2. Bulk update their indices without changing modification timestamps.
3. Skip the write when empty.

**Edge cases**

- Rows of the same parent that are not submitted, including split copies stored as drafts ([E-ACC-PRICE-TAX-522](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-522)), are not listed and keep their earlier `idx`.

**Porting notes**

- The query specifies no order.

**Evidence** [tax_withholding_entry.py L1533–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1533-L1546) `_reset_idx`; [tax_withholding_entry.py L202–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L202-L215) `TaxWithholdingEntry._adjust_against_old_entries`; [tax_withholding_entry.py L340–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L340-L342) `TaxWithholdingEntry._handle_return_invoice_cancellation`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`

---

<a id="e-acc-price-tax-385"></a>

### E-ACC-PRICE-TAX-385 · Controller lifecycle entry

`integration` · trigger `validate` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

An invoice, payment or journal validator constructs its corresponding controller. Keep the parent and initialize an empty generated collection. Start with withholding amount precision from its child table. Only if applicable run calculation, loading category details with names, group, posting date, party type, party and company.

**Conditions**

- An invoice, payment or journal validator constructs its corresponding controller.

**Steps**

1. Keep the parent and initialize an empty generated collection.
2. Start with withholding amount precision from its child table.
3. Only if applicable run calculation, loading category details with names, group, posting date, party type, party and company.

**Evidence** [tax_withholding_entry.py L351–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L351-L354) `TaxWithholdingController.__init__`; [tax_withholding_entry.py L356–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L356-L367) `TaxWithholdingController._get_category_details`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`; [sales_invoice.py L362–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L362-L362) `SalesInvoice.validate`; [purchase_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L355-L355) `PurchaseInvoice.validate`; [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [journal_entry.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L166-L166) `JournalEntry.validate`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`

---

<a id="e-acc-price-tax-386"></a>

### E-ACC-PRICE-TAX-386 · Submit sequencing

`integration` · trigger `on_submit` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Each parent submission reaches its withholding hook. Payment requires zero difference. Process adjustments per child. Purchase invoices do this after superclass submission and before previous-document checks. Payments adjust before ledger creation, whereas journals create ledger entries first. Sales invoices dispatch to their sales controller. A nonzero payment difference stops submission before withholding and requires a balanced payment.

**Conditions**

- Each parent submission reaches its withholding hook. Payment requires zero difference.

**Steps**

1. Process adjustments per child.
2. Purchase invoices do this after superclass submission and before previous-document checks.
3. Payments adjust before ledger creation, whereas journals create ledger entries first.
4. Sales invoices dispatch to their sales controller.
5. A sales invoice runs the adjustments after its authority and previous-document checks and before the previous-document status update.

**Refused when**

- A nonzero payment difference stops submission before withholding and requires a balanced payment.

**Edge cases**

- The adjustments run for every row of the withholding table without testing `apply_tds`; a shortage error raised by one row stops the submission ([E-ACC-PRICE-TAX-377](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-377)).

**Evidence** [tax_withholding_entry.py L1157–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1157-L1160) `TaxWithholdingController.on_submit`; [sales_invoice.py L563–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L563-L579) `SalesInvoice.on_submit`; [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [payment_entry.py L266–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L266-L272) `PaymentEntry.on_submit`; [journal_entry.py L217–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L224) `JournalEntry.on_submit`; [tax_withholding_entry.py L1172–1172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1172-L1172) `TaxWithholdingController._is_tax_withholding_applicable`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_journal_entry_with_adjustment_in_invoice`

---

<a id="e-acc-price-tax-387"></a>

### E-ACC-PRICE-TAX-387 · Cancel sequencing

`integration` · trigger `on_cancel` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

When a voucher is cancelled, each of its withholding rows releases the rows of other documents that it had matched and then has its status derived again. A sales invoice does this before its stock and ledger reversal, a purchase invoice after the inherited cancel logic and before its stock and ledger reversal, a payment entry before its ledger reversal, and a journal entry after its ledger reversal. All four add the Tax Withholding Entry type to the link types ignored at cancellation, so withholding rows of other vouchers that name the cancelled one do not block it.

**Conditions**

- A parent cancellation reaches its withholding hook.

**Steps**

1. Release matched references and derive the status for each row ([E-ACC-PRICE-TAX-381](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-381), [E-ACC-PRICE-TAX-382](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-382), [E-ACC-PRICE-TAX-383](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-383)).
2. Ignore links from withholding rows when the framework checks back links.

**Edge cases**

- The derived status is set only in memory ([E-ACC-PRICE-TAX-523](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-523)).

**Evidence** [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`; [sales_invoice.py L753–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L753-L759) `SalesInvoice.on_cancel`; [purchase_invoice.py L2100–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2100-L2101) `PurchaseInvoice.on_cancel`; [payment_entry.py L378–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L378-L384) `PaymentEntry.on_cancel`; [journal_entry.py L327–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L327-L334) `JournalEntry.on_cancel`; [sales_invoice.py L785–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L785-L799) `SalesInvoice.on_cancel`; [purchase_invoice.py L2137–2151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2137-L2151) `PurchaseInvoice.on_cancel`; [payment_entry.py L366–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L366-L381) `PaymentEntry.on_cancel`

**Tests cited** `TestTaxWithholdingCategory.test_tds_payment_entry_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation_and_adjustment`

---

<a id="e-acc-price-tax-388"></a>

### E-ACC-PRICE-TAX-388 · Manual versus generated details

`state` · trigger `validate` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Applicability passed. Automatic regeneration requires the override switch to be off. Fetch category details and compute taxable values even with overrides. In automatic mode clear the child table, evaluate thresholds, accumulate generated entries category by category and extend the table. Manual mode retains supplied rows. Process the resulting table in both modes.

**Conditions**

- Applicability passed. Automatic regeneration requires the override switch to be off.

**Steps**

1. Fetch category details and compute taxable values even with overrides.
2. In automatic mode clear the child table, evaluate thresholds, accumulate generated entries category by category and extend the table.
3. Manual mode retains supplied rows.
4. Process the resulting table in both modes.

**Settings**

- Parent `override_tax_withholding_entries` preserves manually supplied entries.

**Edge cases**

- In manual mode thresholds are not evaluated, so no category has an unused allowance when the item-wise breakup is built. A manual row withheld on this document whose category is not used by any item line is not found among the category details and the validation fails with an unhandled error.

**Evidence** [tax_withholding_entry.py L378–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L386) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L388–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L388-L396) `TaxWithholdingController._generate_withholding_entries`; [tax_withholding_entry.py L917–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L917-L921) `TaxWithholdingController._calculate_account_wise_amount`; [tax_withholding_entry.py L648–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L648-L650) `TaxWithholdingController._evaluate_thresholds`

**Tests cited** `TestTaxWithholdingCategory.test_manual_tax_withholding_validation`, `TestTaxWithholdingCategory.test_manual_tax_adjustment_with_partial_adjustment_and_rate_change`, `TestTaxWithholdingCategory.test_invalid_withholding_amount_validation`

---

<a id="e-acc-price-tax-389"></a>

### E-ACC-PRICE-TAX-389 · Finalize table before validation

`validation` · trigger `validate` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

The applicable document’s automatic or manual entries are ready. Update parent tax rows first. For each child retain a supplied status or derive it, validate both document links and then test withheld amount. An empty table still invokes the tax row update.

**Conditions**

- The applicable document’s automatic or manual entries are ready.

**Steps**

1. Update parent tax rows first.
2. For each child retain a supplied status or derive it, validate both document links and then test withheld amount.
3. An empty table still invokes the tax row update.

**Evidence** [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`

**Tests cited** `TestTaxWithholdingCategory.test_manual_tax_withholding_validation`, `TestTaxWithholdingCategory.test_tax_withholding_entry_status_determination`, `TestTaxWithholdingCategory.test_invalid_withholding_amount_validation`

---

<a id="e-acc-price-tax-390"></a>

### E-ACC-PRICE-TAX-390 · Seed references

`defaulting` · trigger `called-by:TaxWithholdingController._create_under_withheld_entry, _create_threshold_exemption_entry and _get_open_entries_for_category` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Every default withholding entry starts with the company, party type, party, tax identity, category, category rate and the controller conversion rate. Both document references start at the current document type, name and posting date, and both amounts start at zero. The initializer also copies `tax_withholding_group` from the category detail, but the category detail map never sets that key, so the value is empty on these entries even when the document has a withholding group.

**Conditions**

- A category needs a default withholding entry.

**Edge cases**

- The entries produced by the merging pass are built without `tax_withholding_group` as well.

**Evidence** [tax_withholding_entry.py L759–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L759-L779) `TaxWithholdingController._create_default_entry`; [tax_withholding_category.py L147–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L147-L171) `TaxWithholdingDetails.get`; [tax_withholding_entry.py L1118–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1118-L1136) `TaxWithholdingController._create_base_entry`

**Tests cited** `TestTaxWithholdingCategory.test_tax_id_is_set_in_all_generated_entries_from_party_doctype`

---

<a id="e-acc-price-tax-391"></a>

### E-ACC-PRICE-TAX-391 · Below-threshold entry

`state` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Return no entries for zero taxable amount. Otherwise when below threshold create one row for the entire taxable amount, blank the withholding type, name and date, set withheld amount to zero, zero the working category amount and stop.

**Conditions**

- The controller tests the category taxable amount before deciding whether to generate a below-threshold entry.

**Edge cases**

- A negative category amount, as on a return, is not zero and therefore produces entries; if the threshold is not crossed it is recorded as a single negative under-withheld entry with no reason, and no certificate processing takes place.

**Evidence** [tax_withholding_entry.py L398–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L398-L408) `TaxWithholdingController._create_entries_for_category`; [tax_withholding_entry.py L435–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L435-L444) `TaxWithholdingController._create_under_withheld_entry`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds`, `TestTaxWithholdingCategory.test_tax_withholding_category_checks`

---

<a id="e-acc-price-tax-392"></a>

### E-ACC-PRICE-TAX-392 · Apply unused exemption

`calculation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

When the category passed the threshold test and its unused allowance is not zero, take the smaller of the allowance and the taxable amount, subtract it from the working balance and create a row for it with the reason `Threshold Exemption` and no withholding amount. The row keeps the current document on both the taxable and the withholding side. Stop if the remaining balance is zero or negative.

**Conditions**

- The category passed its threshold test and its unused allowance is nonzero.

**Steps**

1. When the category passes the threshold test and has a nonzero unused allowance, take the smaller of the allowance and the taxable amount.
2. Deduct this portion from the working balance and create a row for it with reason `Threshold Exemption`.
3. Stop if the balance is nonpositive.
4. A zero allowance skips this split.

**Edge cases**

- A negative allowance is not floored: the smaller value is the negative allowance, so the exemption row is negative and the working balance grows by the same size.
- On a return the taxable amount is negative and therefore smaller than a positive allowance, so the whole return amount is booked as exemption and no tax is reversed for it.
- Because the row has a withholding name and a taxable name, its derived status is Settled, which is how later allowance calculations find it ([E-ACC-PRICE-TAX-397](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-397)).

**Formula**

Exemption = min(`unused_threshold`, `taxable_amount`).

**Evidence** [tax_withholding_entry.py L410–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L410-L414) `TaxWithholdingController._create_entries_for_category`; [tax_withholding_entry.py L446–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L446-L455) `TaxWithholdingController._create_threshold_exemption_entry`; [tax_withholding_entry.py L770–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L770-L777) `TaxWithholdingController._create_default_entry`; [tax_withholding_entry.py L66–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L66-L73) `TaxWithholdingEntry.get_status`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_with_tax_on_excess_amount`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_tax_on_excess_threshold_resets_in_new_fiscal_year`, `TestTaxWithholdingCategory.test_tds_multiple_payments_with_unused_threshold`

---

<a id="e-acc-price-tax-393"></a>

### E-ACC-PRICE-TAX-393 · Settlement phase order

`automation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

A category continues after threshold handling. A linked return requires both return flag and original reference. Build open queues, offset under against over first, then handle original certificates for linked returns. Otherwise process an available certificate balance. Finally process residual queues at the regular rate. Preserve generated order.

**Conditions**

- A category continues after threshold handling. A linked return requires both return flag and original reference.

**Steps**

1. Build open queues, offset under against over first, then handle original certificates for linked returns.
2. Otherwise process an available certificate balance.
3. Finally process residual queues at the regular rate.
4. Preserve generated order.

**Evidence** [tax_withholding_entry.py L416–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L416-L433) `TaxWithholdingController._create_entries_for_category`; [tax_withholding_entry.py L525–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L525-L526) `TaxWithholdingController._is_return_against_invoice`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`, `TestTaxWithholdingCategory.test_return_reverses_at_certificate_rate_and_gives_limit_back`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`

---

<a id="e-acc-price-tax-394"></a>

### E-ACC-PRICE-TAX-394 · Threshold decision precedence

`validation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Automatic generation evaluates every category. Checks stop at the first applicable branch. A document threshold override always passes. With cumulative checking disabled require current taxable amount at least the single threshold. Otherwise a zero cumulative threshold or excess taxation passes directly. Remaining cases use historical comparison. Compute unused threshold separately even after a forced pass.

**Conditions**

- Automatic generation evaluates every category. Checks stop at the first applicable branch.

**Steps**

1. A document threshold override always passes.
2. With cumulative checking disabled require current taxable amount at least the single threshold.
3. Otherwise a zero cumulative threshold or excess taxation passes directly.
4. Remaining cases use historical comparison.
5. Compute unused threshold separately even after a forced pass.

**Settings**

- Parent `ignore_tax_withholding_threshold` forces passage.
- Category `disable_cumulative_threshold` makes the single limit decisive before `tax_on_excess_amount`.

**Edge cases**

- When cumulative checking is disabled the single threshold decides even if transaction checking is also disabled; a single threshold of zero then passes every non-negative amount and fails a negative one.
- Payment entries replace both the threshold test and the allowance calculation: they always pass and have no allowance.

**Evidence** [tax_withholding_entry.py L639–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L639-L650) `TaxWithholdingController._evaluate_thresholds`; [tax_withholding_entry.py L652–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L652-L670) `TaxWithholdingController._is_threshold_crossed_for_category`; [tax_withholding_entry.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1277-L1283) `PaymentTaxWithholding._is_threshold_crossed_for_category`

**Tests cited** `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_cumulative_threshold_with_tax_on_excess_amount`, `TestTaxWithholdingCategory.test_threshold_resets_in_new_fiscal_year`

---

<a id="e-acc-price-tax-395"></a>

### E-ACC-PRICE-TAX-395 · Threshold history population

`calculation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Use submitted rows of this company, category and party type whose taxable date falls within the rate period inclusively. Match tax identity across parties when present and otherwise require the exact party. Sum taxable amounts by status. The query does not constrain group or cut off at the transaction date.

**Conditions**

- Use submitted rows of this company, category and party type whose taxable date falls within the rate period inclusively.

**Steps**

1. Match tax identity across parties when present and otherwise require the exact party.
2. Sum taxable amounts by status.
3. The query does not constrain group or cut off at the transaction date.

**Formula**

Historical status amount = sum of signed `taxable_amount` per status.

**Evidence** [tax_withholding_entry.py L707–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L707-L728) `TaxWithholdingController._base_threshold_query`

**Tests cited** `TestTaxWithholdingCategory.test_threshold_resets_in_new_fiscal_year`, `TestTaxWithholdingCategory.test_tax_on_excess_threshold_resets_in_new_fiscal_year`, `TestTaxWithholdingCategory.test_threshold_considers_two_parties_with_same_tax_id_with_overrided_hook`

---

<a id="e-acc-price-tax-396"></a>

### E-ACC-PRICE-TAX-396 · Historical threshold test

`calculation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Normal threshold mode examines Settled and Under Withheld totals only. A strictly positive settled sum immediately qualifies. Otherwise subtract the under-withheld sum from the cumulative threshold. Unless transaction checking is disabled, take the lower of that difference and the single threshold. Missing sums count as zero. Pass for current amount at least the result.

**Conditions**

- Normal threshold mode examines Settled and Under Withheld totals only.

**Steps**

1. A strictly positive settled sum immediately qualifies.
2. Otherwise subtract the under-withheld sum from the cumulative threshold.
3. Unless transaction checking is disabled, take the lower of that difference and the single threshold.
4. Missing sums count as zero.
5. Pass for current amount at least the result.

**Settings**

- Category `disable_transaction_threshold` removes the single ceiling.

**Edge cases**

- With a `single_threshold` of zero and `disable_transaction_threshold` off, the lower of the two limits is zero or less, so every non-negative current amount crosses the threshold regardless of the cumulative limit. A cumulative-only category therefore needs the single check disabled.
- The settled test uses the signed sum: settled returns that net the sum to zero or below no longer force passage.

**Formula**

Required amount = cumulative threshold − prior under-withheld amount, capped at single threshold when enabled.

**Evidence** [tax_withholding_entry.py L672–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L672-L691) `TaxWithholdingController._check_historical_threshold_status`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds`, `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_threshold_resets_in_new_fiscal_year`, `TestTaxWithholdingCategory.test_threshold_considers_two_parties_with_same_tax_id_with_overrided_hook`, `TestTaxWithholdingCategory.test_cumulative_threshold_with_party_ledger_amount_on_net_total`

---

<a id="e-acc-price-tax-397"></a>

### E-ACC-PRICE-TAX-397 · Unused excess allowance

`calculation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

The category taxes only excess amounts. Restrict history to the Threshold Exemption reason. Subtract only the settled taxable total, default zero, from the cumulative limit. Do not clamp. Return zero when excess taxation is off.

**Conditions**

- The category taxes only excess amounts.

**Steps**

1. Restrict history to the Threshold Exemption reason.
2. Subtract only the settled taxable total, default zero, from the cumulative limit.
3. Do not clamp.
4. Return zero when excess taxation is off.

**Settings**

- Category `tax_on_excess_amount` activates this calculation.

**Edge cases**

- The settled total includes negative exemption rows from returns, which give allowance back. Exemption rows of the document being validated are not counted because only rows with `docstatus` 1 are read. The history is matched by tax identity when present and by party otherwise, within the rate period.

**Formula**

Unused allowance = `cumulative_threshold` − settled exempt amount.

**Evidence** [tax_withholding_entry.py L693–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L693-L705) `TaxWithholdingController._get_unused_threshold`; [tax_withholding_entry.py L707–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L707-L728) `TaxWithholdingController._base_threshold_query`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_with_tax_on_excess_amount`, `TestTaxWithholdingCategory.test_tax_on_excess_threshold_resets_in_new_fiscal_year`

---

<a id="e-acc-price-tax-398"></a>

### E-ACC-PRICE-TAX-398 · Open adjustment history

`integration` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Submitted rows match category, party type, exact party and company. Union under-withheld rows within the inclusive taxable-date period with over-withheld rows from any date. This lookup does not group by shared tax identity or require matching withholding group.

**Conditions**

- Submitted rows match category, party type, exact party and company.

**Porting notes**

- The union gives no explicit processing order.

**Evidence** [tax_withholding_entry.py L730–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L730-L749) `TaxWithholdingController._get_historical_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tds_multiple_payments_adjust_only_linked`, `TestTaxWithholdingCategory.test_tds_across_fiscal_year`

---

<a id="e-acc-price-tax-399"></a>

### E-ACC-PRICE-TAX-399 · Prioritize current invoice

`state` · trigger `validate (Sales Invoice, Purchase Invoice, Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

The standard invoice or journal path needs open rows. Classify historical entries into under and over queues using linked advances. Prepend the current default entry with remaining taxable amount and blank withholding type, name and date to the under queue. Earlier historical under entries wait behind it.

**Conditions**

- The standard invoice or journal path needs open rows.

**Steps**

1. Classify historical entries into under and over queues using linked advances.
2. Prepend the current default entry with remaining taxable amount and blank withholding type, name and date to the under queue.
3. Earlier historical under entries wait behind it.

**Evidence** [tax_withholding_entry.py L457–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L457-L479) `TaxWithholdingController._get_open_entries_for_category`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`

---

<a id="e-acc-price-tax-400"></a>

### E-ACC-PRICE-TAX-400 · Advance reference value

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Iterate the parent’s advance rows. Map reference type and name to the allocated value converted using the document rate. Repeated keys overwrite, without summing. Empty advances produce an empty map.

**Conditions**

- Iterate the parent’s advance rows.

**Steps**

1. Map reference type and name to the allocated value converted using the document rate.
2. Repeated keys overwrite, without summing.
3. Empty advances produce an empty map.

**Formula**

Linked value = `allocated_amount` × `conversion_rate`.

**Evidence** [tax_withholding_entry.py L751–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L751-L757) `TaxWithholdingController._get_linked_payments`

**Tests cited** `TestTaxWithholdingCategory.test_tds_multiple_payments_adjust_only_linked`, `TestTaxWithholdingCategory.test_tds_with_multi_currency_invoice`

---

<a id="e-acc-price-tax-401"></a>

### E-ACC-PRICE-TAX-401 · Queue linked advance fractions

`calculation` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Historical under entries always append. Other entries need a linked key for preferential processing. For a linked withholding type and name, skip a zero net value. Cap the allocated-to-net ratio above at one, multiply only withheld money by it and prepend the entry to the over queue. Ignore unlinked Payment Entry and Journal Entry rows. Append other unlinked over entries at the back.

**Conditions**

- Historical under entries always append. Other entries need a linked key for preferential processing.

**Steps**

1. For a linked withholding type and name, skip a zero net value.
2. Cap the allocated-to-net ratio above at one, multiply only withheld money by it and prepend the entry to the over queue.
3. Ignore unlinked Payment Entry and Journal Entry rows.
4. Append other unlinked over entries at the back.

**Edge cases**

- There is no lower clamp. Multiple prepends reverse encounter order.

**Formula**

Adjusted withholding = original withholding × min(linked amount ÷ (taxable amount − withholding), 1).

**Evidence** [tax_withholding_entry.py L481–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L481-L508) `TaxWithholdingController._categorize_historical_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tds_multiple_payments_adjust_only_linked`, `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`, `TestTaxWithholdingCategory.test_journal_entry_with_adjustment_in_invoice`, `TestTaxWithholdingCategory.test_tds_multiple_payments_with_unused_threshold`

---

<a id="e-acc-price-tax-402"></a>

### E-ACC-PRICE-TAX-402 · Pair outstanding amounts

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

While both withholding queues have rows, use the first over-withheld row’s rate on the first under-withheld taxable amount, respecting the category rounding flag. Cap the computed tax at the available withheld amount and round it at controller precision. At a zero rate the covered taxable amount is the smaller of the two taxable values. Otherwise divide the capped tax by the rate and multiply by 100 at controller precision. If either queue starts empty, the pass returns no matches.

**Conditions**

- Both queues have entries. Repeat while both remain populated.

**Steps**

1. While both withholding queues have rows, use the first over-withheld row’s rate on the first under-withheld taxable amount, respecting the category rounding flag.
2. Cap the computed tax at the available withheld amount and round it at controller precision.
3. At a zero rate the covered taxable amount is the smaller of the two taxable values.
4. Otherwise divide the capped tax by the rate and multiply by 100 at controller precision.
5. If either queue starts empty, the pass returns no matches.

**Edge cases**

- A negative under-withheld amount gives a negative computed tax, which is the smaller value against a positive over-withheld balance. The pair is therefore negative, and subtracting it raises the over-withheld balance; on a return or other negative basis the current row can be netted against an earlier over-withheld row instead of reducing tax on this voucher.
- Rounding the tax up to whole units can make the covered taxable amount larger than the under-withheld amount.
- When the tax on the remaining under-withheld amount rounds to zero at a nonzero rate while both balances stay positive, neither balance changes and neither row is removed, so the loop does not end. With whole-unit rounding a small remainder such as an amount whose tax is below one unit is enough.
- At a zero rate the over-withheld taxable amount used as the cap is never reduced by the pass.

**Porting notes**

- Add an explicit exit for a pair that makes no progress.

**Formula**

Covered taxable = `flt`(100 ÷ over rate × matched tax, controller precision) for nonzero rate.

**Evidence** [tax_withholding_entry.py L930–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L930-L962) `TaxWithholdingController._adjust_under_over_withheld`; [tax_withholding_entry.py L983–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L983-L989) `TaxWithholdingController._adjust_under_over_withheld`; [tax_withholding_entry.py L1143–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1143-L1146) `TaxWithholdingController.compute_withheld_amount`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`, `TestTaxWithholdingCategory.test_ldc_at_0_rate`

---

<a id="e-acc-price-tax-403"></a>

### E-ACC-PRICE-TAX-403 · Consume paired fronts

`state` · trigger `validate (Sales Invoice, Purchase Invoice and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

An under and over pair has been measured. Include only pairs where either document name equals the current name. Copy the under entry, replacing amounts and taking withholding references, reason, rate and certificate from the over entry. Append only eligible pairs. Even for omitted pairs subtract covered taxable value from under and matched money from over. Remove each front whose corresponding rounded remainder is nonpositive. The over taxable value is not decremented here.

**Conditions**

- An under and over pair has been measured. Include only pairs where either document name equals the current name.

**Steps**

1. Copy the under entry, replacing amounts and taking withholding references, reason, rate and certificate from the over entry.
2. Append only eligible pairs.
3. Even for omitted pairs subtract covered taxable value from under and matched money from over.
4. Remove each front whose corresponding rounded remainder is nonpositive.
5. The over taxable value is not decremented here.

**Edge cases**

- An older under-withheld row matched with an older over-withheld row is not recorded, because neither side names the current voucher. Both balances are still consumed in memory, so the later passes no longer withhold on that part of the old under-withheld row.
- A recorded pair takes its certificate and reason from the over-withheld side; the values of the under-withheld side are replaced.

**Porting notes**

- The inclusion check compares names alone.

**Evidence** [tax_withholding_entry.py L964–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L964-L991) `TaxWithholdingController._adjust_under_over_withheld`; [tax_withholding_entry.py L1138–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1138-L1139) `TaxWithholdingController._should_include_entry`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_tds_deduction_with_partial_payment_adjustment`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`

---

<a id="e-acc-price-tax-404"></a>

### E-ACC-PRICE-TAX-404 · Reduced-rate pass

`state` · trigger `validate (called-by:TaxWithholdingController.calculate for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

On the ordinary certificate path, a queue must remain and certificate balance must be positive. Merge with the certificate rate, explicitly preserving zero. Limit processing to unused certificate capacity. Seed the reason and certificate identifier on generated entries. Nonpositive capacity produces no reduced entries.

**Conditions**

- On the ordinary certificate path, a queue must remain and certificate balance must be positive.

**Steps**

1. Merge with the certificate rate, explicitly preserving zero.
2. Limit processing to unused certificate capacity.
3. Seed the reason and certificate identifier on generated entries.
4. Nonpositive capacity produces no reduced entries.

**Evidence** [tax_withholding_entry.py L510–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L510-L523) `TaxWithholdingController._process_ldc_entries`; [tax_withholding_entry.py L993–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L993-L1012) `TaxWithholdingController._merge_entries`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`, `TestTaxWithholdingCategory.test_ldc_at_0_rate`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_partial_invoice_adjustment`

---

<a id="e-acc-price-tax-405"></a>

### E-ACC-PRICE-TAX-405 · Return certificate capacity

`calculation` · trigger `validate (linked return invoices)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Submitted settled rows have this taxable document type, category, a nonblank certificate and taxable name equal to the original or a submitted document referencing it. Sum signed taxable amounts by certificate and tax rate. Keep only positive totals in ascending certificate then rate order. Withholding can come from later documents because the match uses the taxable link.

**Conditions**

- Submitted settled rows have this taxable document type, category, a nonblank certificate and taxable name equal to the original or a submitted document referencing it.

**Steps**

1. Sum signed taxable amounts by certificate and tax rate.
2. Keep only positive totals in ascending certificate then rate order.
3. Withholding can come from later documents because the match uses the taxable link.

**Formula**

Reversible capacity per certificate and rate = positive net sum of `taxable_amount`.

**Evidence** [tax_withholding_entry.py L562–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L562-L586) `TaxWithholdingController._get_original_ldc_entries`; [tax_withholding_entry.py L588–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L588-L594) `TaxWithholdingController._get_original_and_return_names`

**Tests cited** `TestTaxWithholdingCategory.test_return_reverses_at_certificate_rate_and_gives_limit_back`, `TestTaxWithholdingCategory.test_return_reverses_certificate_deduction_made_by_a_later_invoice`, `TestTaxWithholdingCategory.test_return_reverses_each_certificate_at_its_own_rate`

---

<a id="e-acc-price-tax-406"></a>

### E-ACC-PRICE-TAX-406 · Reverse original certificate rates

`calculation` · trigger `validate (linked return invoices)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

A linked return’s under queue starts with the current document and rounded remaining taxable amount is negative. For each available original certificate portion copy the current row, bound its negative part by that certificate’s capacity and subtract the part from the working row. Merge the part alone with the original rate, reason and certificate. Stop at a nonnegative rounded balance and remove the current front only at rounded zero. Without a matching first row return no entries.

**Conditions**

- A linked return’s under queue starts with the current document and rounded remaining taxable amount is negative.

**Steps**

1. For each available original certificate portion copy the current row, bound its negative part by that certificate’s capacity and subtract the part from the working row.
2. Merge the part alone with the original rate, reason and certificate.
3. Stop at a nonnegative rounded balance and remove the current front only at rounded zero.
4. Without a matching first row return no entries.

**Formula**

Part = max(current negative taxable amount, −original net certificate amount).

**Evidence** [tax_withholding_entry.py L525–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L525-L526) `TaxWithholdingController._is_return_against_invoice`; [tax_withholding_entry.py L528–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L528-L544) `TaxWithholdingController._process_return_ldc_entries`; [tax_withholding_entry.py L546–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L546-L560) `TaxWithholdingController._reverse_ldc_entry`

**Tests cited** `TestTaxWithholdingCategory.test_return_reverses_at_certificate_rate_and_gives_limit_back`, `TestTaxWithholdingCategory.test_return_reverses_certificate_deduction_made_by_a_later_invoice`, `TestTaxWithholdingCategory.test_return_reverses_each_certificate_at_its_own_rate`

---

<a id="e-acc-price-tax-407"></a>

### E-ACC-PRICE-TAX-407 · Residual queue priority

`automation` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, through TaxWithholdingController.on_validate)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

At least one queue has entries and capacity is positive. Default capacity to infinity and use category rate only when no rate was supplied. Process under entries first. Pass the remaining capacity to over processing. Otherwise emit no entries.

**Conditions**

- At least one queue has entries and capacity is positive.

**Steps**

1. Default capacity to infinity and use category rate only when no rate was supplied.
2. Process under entries first.
3. Pass the remaining capacity to over processing.
4. Otherwise emit no entries.

**Evidence** [tax_withholding_entry.py L993–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L993-L1023) `TaxWithholdingController._merge_entries`

**Tests cited** `TestTaxWithholdingCategory.test_lower_deduction_certificate_application`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`

---

<a id="e-acc-price-tax-408"></a>

### E-ACC-PRICE-TAX-408 · Residual row identity

`defaulting` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, through TaxWithholdingController.on_validate)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

A queue front is being processed with an optional set of default values. Start with supplied defaults when truthy. Overlay taxable type, name and date from the source, then category, selected rate, party type and party, document company and category tax identifier. Unspecified fields are not generally copied from the source.

**Conditions**

- A queue front is being processed with an optional set of default values.

**Steps**

1. Start with supplied defaults when truthy.
2. Overlay taxable type, name and date from the source, then category, selected rate, party type and party, document company and category tax identifier.
3. Unspecified fields are not generally copied from the source.

**Edge cases**

- The new row gets no `conversion_rate` and no withholding group from this helper; only the over-withheld pass adds a conversion rate afterwards.

**Evidence** [tax_withholding_entry.py L1118–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1118-L1136) `TaxWithholdingController._create_base_entry`; [tax_withholding_entry.py L1100–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1100-L1100) `TaxWithholdingController._process_over_withheld_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tax_id_is_set_in_all_generated_entries_from_party_doctype`

---

<a id="e-acc-price-tax-409"></a>

### E-ACC-PRICE-TAX-409 · Residual under treatment

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice and Journal Entry)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

A front under entry exists and capacity is positive. Stop when the chosen amount times direction is nonpositive. Use negative direction for negative taxable amounts and positive otherwise. Process the smaller signed taxable amount and capacity. Round taxable value at controller precision, compute tax from the unrounded part and use this document as withholding reference dated at posting. Always append. Subtract the part from taxable balance and capacity, removing the front if its direction-adjusted rounded remainder is nonpositive.

**Conditions**

- A front under entry exists and capacity is positive. Stop when the chosen amount times direction is nonpositive.

**Steps**

1. Use negative direction for negative taxable amounts and positive otherwise.
2. Process the smaller signed taxable amount and capacity.
3. Round taxable value at controller precision, compute tax from the unrounded part and use this document as withholding reference dated at posting.
4. Always append.
5. Subtract the part from taxable balance and capacity, removing the front if its direction-adjusted rounded remainder is nonpositive.

**Edge cases**

- A negative part increases remaining capacity.
- A front row whose taxable amount is zero ends the loop, so rows queued behind it are not processed.
- Older under-withheld rows of the period are withheld here at the rate of this pass, which puts the earlier shortfall on the current voucher.
- A negative older row, for example from a return, produces negative withholding on the current voucher.

**Formula**

Part = min(front taxable, capacity). Remaining capacity = capacity − part.

**Evidence** [tax_withholding_entry.py L1025–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1025-L1067) `TaxWithholdingController._process_under_withheld_entries`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds`, `TestTaxWithholdingCategory.test_tds_deduction_in_purchase_return`, `TestTaxWithholdingCategory.test_tds_for_return_invoices`

---

<a id="e-acc-price-tax-410"></a>

### E-ACC-PRICE-TAX-410 · Residual over treatment

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, through TaxWithholdingController.on_validate)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

A front over entry exists with positive capacity. Stop for a nonpositive direction-adjusted part. Use negative direction for negative taxable amounts, positive otherwise. Take the smaller signed taxable amount and capacity, round taxable at controller precision and recompute withholding from the unrounded part. Keep source withholding references, blank all taxable references and use controller conversion. Include only when either name matches this document. Subtract the part from front taxable and capacity even if omitted, removing the front when signed-direction remainder rounds nonpositive.

**Conditions**

- A front over entry exists with positive capacity. Stop for a nonpositive direction-adjusted part.

**Steps**

1. Use negative direction for negative taxable amounts, positive otherwise.
2. Take the smaller signed taxable amount and capacity, round taxable at controller precision and recompute withholding from the unrounded part.
3. Keep source withholding references, blank all taxable references and use controller conversion.
4. Include only when either name matches this document.
5. Subtract the part from front taxable and capacity even if omitted, removing the front when signed-direction remainder rounds nonpositive.

**Edge cases**

- For a payment entry the kept row has no taxable document, so its derived status is Over Withheld until an invoice is matched with it.
- Over-withheld rows of other documents are left out of the result, yet their amounts still consume the remaining certificate capacity passed to this pass.
- A front row whose taxable amount is zero ends the loop.

**Formula**

Part = min(front taxable, capacity). Remaining capacity = capacity − part.

**Evidence** [tax_withholding_entry.py L1069–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1069-L1116) `TaxWithholdingController._process_over_withheld_entries`; [tax_withholding_entry.py L1138–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1138-L1139) `TaxWithholdingController._should_include_entry`; [tax_withholding_entry.py L1013–1021](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1013-L1021) `TaxWithholdingController._merge_entries`; [tax_withholding_entry.py L66–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L66-L70) `TaxWithholdingEntry.get_status`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`

---

<a id="e-acc-price-tax-411"></a>

### E-ACC-PRICE-TAX-411 · Withholding precision

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, through TaxWithholdingController.on_validate)` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

The caller supplies taxable money and percentage. Whole-unit rounding defaults off. Compute the signed percentage of taxable amount. Round once with `flt` at zero places when requested and at controller precision otherwise.

**Conditions**

- The caller supplies taxable money and percentage. Whole-unit rounding defaults off.

**Settings**

- The `round_off_tax_amount` flag selects whole units.

**Formula**

Withheld = `flt`(taxable amount × tax rate ÷ 100, chosen precision).

**Evidence** [tax_withholding_entry.py L1141–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1141-L1146) `TaxWithholdingController.compute_withheld_amount`

**Tests cited** `TestTaxWithholdingCategory.test_tds_rounding_with_decimal_amounts`

---

<a id="e-acc-price-tax-412"></a>

### E-ACC-PRICE-TAX-412 · Current voucher withholding totals

`calculation` · trigger `called-by:TaxWithholdingController.update_tax_rows and JournalTaxWithholding.update_tax_rows` · applies to Tax Withholding Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Only entries whose withholding name equals this document name qualify. Build separate sums by withholding category and by the resolved category account. Include signed money from all qualifying entries without a type or status filter. Categories sharing an account combine. Entries withheld elsewhere contribute nothing.

**Conditions**

- Only entries whose withholding name equals this document name qualify.

**Steps**

1. Build separate sums by withholding category and by the resolved category account.
2. Include signed money from all qualifying entries without a type or status filter.
3. Categories sharing an account combine.
4. Entries withheld elsewhere contribute nothing.

**Edge cases**

- The account total looks the category up in the category details of the current document; a withheld entry for a category that is not there fails with an unhandled error.

**Formula**

Amount per key = sum of qualifying `withholding_amount`.

**Evidence** [tax_withholding_entry.py L904–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L904-L912) `TaxWithholdingController._get_category_withholding_map`; [tax_withholding_entry.py L914–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L914-L923) `TaxWithholdingController._calculate_account_wise_amount`; [tax_withholding_entry.py L1382–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1382-L1385) `JournalTaxWithholding.update_tax_rows`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds_with_account_change`, `TestTaxWithholdingCategory.test_multi_category_single_supplier`, `TestTaxWithholdingCategory.test_tds_with_multi_currency_invoice`

---

<a id="e-acc-price-tax-413"></a>

### E-ACC-PRICE-TAX-413 · Clear stale withholding

`state` · trigger `validate` · applies to Purchase Invoice, Sales Invoice, Payment Entry, Tax Withholding Entry · confidence medium

Standard validation runs before applicability. Clearing the table requires a false application flag, opening set to Yes or no categories. On every marked tax row zero tax amount and base after-discount tax and null the fixed base override. Leave other rows unchanged. If ineligible clear withholding entries and skip calculation. Otherwise continue.

**Conditions**

- Standard validation runs before applicability. Clearing the table requires a false application flag, opening set to Yes or no categories.

**Steps**

1. On every marked tax row zero tax amount and base after-discount tax and null the fixed base override.
2. Leave other rows unchanged.
3. If ineligible clear withholding entries and skip calculation.
4. Otherwise continue.

**Settings**

- Document `apply_tds` enables calculation except for `is_opening` equal to Yes or missing categories.

**Edge cases**

- When the voucher is not eligible, the marked rows are only zeroed: they are not removed and this code does not recalculate the voucher totals, which were computed earlier in validation and may still include the former withholding.
- Rows entered manually in the withholding table are also discarded when the voucher is not eligible, even with `override_tax_withholding_entries` set.
- For a payment entry the eligibility also needs its header `tax_withholding_category`, and for an invoice at least one item with both `apply_tds` and a category.

**Open questions**

- Whether a later step of the same save recalculates totals after an ineligible voucher had its withholding rows zeroed was not established.

**Evidence** [tax_withholding_entry.py L1168–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1168-L1176) `TaxWithholdingController._is_tax_withholding_applicable`; [tax_withholding_entry.py L1178–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1178-L1183) `TaxWithholdingController._clear_existing_tax_amounts`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`; [tax_withholding_entry.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L370-L374) `TaxWithholdingController._get_category_names`; [tax_withholding_entry.py L1225–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1225-L1229) `PaymentTaxWithholding._get_category_names`; [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [purchase_invoice.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L355-L356) `PurchaseInvoice.validate`; [tax_withholding_entry.py L383–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L383-L384) `TaxWithholdingController.calculate`

**Tests cited** `TestTaxWithholdingCategory.test_tax_withholding_category_checks`

---

<a id="e-acc-price-tax-414"></a>

### E-ACC-PRICE-TAX-414 · Withholding charge conversion

`calculation` · trigger `called-by:TaxWithholdingController.update_tax_rows` · applies to Purchase Invoice, Sales Invoice, Payment Entry, Tax Withholding Entry · confidence high

Only account totals with nonzero converted amounts produce updates. Index marked taxes by account with last row winning. Divide the base account sum by the tax-row conversion rate and round at parent tax amount precision. Update an existing row’s amount and prevent recomputation, otherwise create a row. Set Add for Customer and Deduct otherwise, preserve original base money in `_fixed_base_tax_amount` and rebuild item detail. Finally remove zero rows and recalculate totals.

**Conditions**

- Only account totals with nonzero converted amounts produce updates.

**Steps**

1. Index marked taxes by account with last row winning.
2. Divide the base account sum by the tax-row conversion rate and round at parent tax amount precision.
3. Update an existing row’s amount and prevent recomputation, otherwise create a row.
4. Set Add for Customer and Deduct otherwise, preserve original base money in `_fixed_base_tax_amount` and rebuild item detail.
5. Finally remove zero rows and recalculate totals.

**Edge cases**

- Before regeneration every marked tax row has its amount set to zero, so a marked row whose account gets no amount, or an amount that rounds to zero, stays at zero and is removed. Removal and recalculation of totals run even when no account has an amount.
- Updating an existing row changes its amount, its add or deduct direction, the fixed base amount and the recompute flag, but not its charge type, category or cost center. A row the user added for the same account without the withholding mark is not reused.
- For a payment entry the rows are kept in company currency because its tax row conversion rate is 1.

**Formula**

Tax row amount = `flt`(account base sum ÷ conversion rate, tax amount precision).

**Evidence** [tax_withholding_entry.py L781–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L781-L816) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L1178–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1178-L1183) `TaxWithholdingController._clear_existing_tax_amounts`; [tax_withholding_entry.py L1252–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1252-L1254) `PaymentTaxWithholding.get_tax_row_conversion_rate`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tds_with_account_change`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_multi_category_single_supplier`, `TestTaxWithholdingCategory.test_tds_with_multi_currency_invoice`

---

<a id="e-acc-price-tax-415"></a>

### E-ACC-PRICE-TAX-415 · New tax row defaults

`defaulting` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry)` · applies to Purchase Invoice, Sales Invoice, Payment Entry, Tax Withholding Entry · confidence high

No marked row exists for a qualifying account. Append a marked Actual charge in Total category with account as both head and description. Set computed tax amount and prevent recomputation. Prefer the document cost center to the company default.

**Conditions**

- No marked row exists for a qualifying account.

**Steps**

1. Append a marked Actual charge in Total category with account as both head and description.
2. Set computed tax amount and prevent recomputation.
3. Prefer the document cost center to the company default.

**Evidence** [tax_withholding_entry.py L818–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L818-L832) `TaxWithholdingController._create_tax_row`

**Tests cited** `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`

---

<a id="e-acc-price-tax-416"></a>

### E-ACC-PRICE-TAX-416 · Zero tax cleanup

`state` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry)` · applies to Purchase Invoice, Sales Invoice, Payment Entry, Tax Withholding Entry · confidence high

Parent tax updates have finished. Remove only marked rows with falsy tax amount. Leave ordinary zero rows alone. Recalculate invoice taxes and totals or apply taxes on the payment document.

**Conditions**

- Parent tax updates have finished.

**Steps**

1. Remove only marked rows with falsy tax amount.
2. Leave ordinary zero rows alone.
3. Recalculate invoice taxes and totals or apply taxes on the payment document.

**Evidence** [tax_withholding_entry.py L815–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L815-L816) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L925–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L925-L928) `TaxWithholdingController._remove_zero_tax_rows`; [tax_withholding_entry.py L1185–1186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1185-L1186) `TaxWithholdingController.calculate_taxes_and_totals`; [tax_withholding_entry.py L1256–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1256-L1257) `PaymentTaxWithholding.calculate_taxes_and_totals`

**Tests cited** `TestTaxWithholdingCategory.test_tax_withholding_category_checks`, `TestTaxWithholdingCategory.test_ldc_at_0_rate`

---

<a id="e-acc-price-tax-417"></a>

### E-ACC-PRICE-TAX-417 · Invoice party and categories

`defaulting` · trigger `validate (Sales Invoice, Purchase Invoice)` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

The invoice controller is initialized. A line needs both `apply_tds` and a category to contribute a name. Use Supplier and supplier link for purchases, Customer and customer link for sales. Deduplicate eligible category names in a set. Both document and tax-row conversion use the document conversion rate or one.

**Conditions**

- The invoice controller is initialized. A line needs both `apply_tds` and a category to contribute a name.

**Steps**

1. Use Supplier and supplier link for purchases, Customer and customer link for sales.
2. Deduplicate eligible category names in a set.
3. Both document and tax-row conversion use the document conversion rate or one.

**Porting notes**

- Set iteration does not guarantee a category order.

**Evidence** [tax_withholding_entry.py L369–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L369-L376) `TaxWithholdingController._get_category_names`; [tax_withholding_entry.py L1188–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1188-L1189) `TaxWithholdingController.get_conversion_rate`; [tax_withholding_entry.py L1191–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1191-L1192) `TaxWithholdingController.get_tax_row_conversion_rate`; [tax_withholding_entry.py L1199–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1199-L1205) `PurchaseTaxWithholding.__init__`; [tax_withholding_entry.py L1211–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1211-L1214) `SalesTaxWithholding.__init__`

**Tests cited** `TestTaxWithholdingCategory.test_tds_calculation_on_net_total`, `TestTaxWithholdingCategory.test_tds_calculation_on_net_total_partial_tds`, `TestTaxWithholdingCategory.test_multi_category_single_supplier`, `TestTaxWithholdingCategory.test_tds_with_multi_currency_invoice`

---

<a id="e-acc-price-tax-418"></a>

### E-ACC-PRICE-TAX-418 · Gross basis tax accumulator

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice)` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

Invoice base net total is truthy. Only lines enabled for withholding with a category and non-withholding tax details contribute. Start every item tax accumulator at zero. Traverse item-wise tax details and add each eligible detail amount, rounding after each addition at the parent taxes table’s tax amount precision. Do not include withholding tax itself.

**Conditions**

- Invoice base net total is truthy. Only lines enabled for withholding with a category and non-withholding tax details contribute.

**Steps**

1. Start every item tax accumulator at zero.
2. Traverse item-wise tax details and add each eligible detail amount, rounding after each addition at the parent taxes table’s tax amount precision.
3. Do not include withholding tax itself.

**Edge cases**

- The only tax rows left out are those marked as withholding: the category of a tax row and its add or deduct direction are not tested. The amounts added are the signed company-currency item amounts, so a deducted tax lowers the gross base.

**Formula**

Running item tax = `flt`(previous amount + detail amount, tax amount precision).

**Evidence** [tax_withholding_entry.py L596–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L596-L600) `TaxWithholdingController._update_taxable_amounts`; [tax_withholding_entry.py L602–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L602-L608) `TaxWithholdingController._update_amount_for_item`; [tax_withholding_entry.py L623–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L623-L637) `TaxWithholdingController._update_item_wise_tax_amount`; [taxes_and_totals.py L833–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L833-L845) `calculate_taxes_and_totals.set_item_wise_tax`; [taxes_and_totals.py L861–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L861-L868) `calculate_taxes_and_totals.set_item_wise_tax`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`

---

<a id="e-acc-price-tax-419"></a>

### E-ACC-PRICE-TAX-419 · Invoice category taxable base

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice)` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

Base net total is nonzero and the item has withholding enabled and a category. Use item base net amount alone unless deduction basis is Gross Total, which adds accumulated item taxes. Round at item base net rate precision, store the per-item result and add the same rounded value to its category. A zero base net total skips the entire pass.

**Conditions**

- Base net total is nonzero and the item has withholding enabled and a category.

**Steps**

1. Use item base net amount alone unless deduction basis is Gross Total, which adds accumulated item taxes.
2. Round at item base net rate precision, store the per-item result and add the same rounded value to its category.
3. A zero base net total skips the entire pass.

**Settings**

- Category `tax_deduction_basis` chooses gross or net.

**Formula**

Taxable = `flt`(`base_net_amount` + applicable gross taxes, `base_net_rate` precision).

**Evidence** [tax_withholding_entry.py L596–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L596-L600) `TaxWithholdingController._update_taxable_amounts`; [tax_withholding_entry.py L602–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L602-L621) `TaxWithholdingController._update_amount_for_item`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_tds_calculation_on_net_total`, `TestTaxWithholdingCategory.test_tds_calculation_on_net_total_partial_tds`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`, `TestTaxWithholdingCategory.test_cumulative_threshold_with_party_ledger_amount_on_net_total`

---

<a id="e-acc-price-tax-420"></a>

### E-ACC-PRICE-TAX-420 · Prepare tax detail allocation

`state` · trigger `validate (Sales Invoice, Purchase Invoice, Payment Entry)` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

At least one category maps to this charge account. Updating requires `for_update`. Initialize missing item tax details. For an update discard details linked to the same tax row, preserving other taxes. Sum each enabled categorized item’s saved taxable base, default zero, by category. Without a matching category skip preparation.

**Conditions**

- At least one category maps to this charge account. Updating requires `for_update`.

**Steps**

1. Initialize missing item tax details.
2. For an update discard details linked to the same tax row, preserving other taxes.
3. Sum each enabled categorized item’s saved taxable base, default zero, by category.
4. Without a matching category skip preparation.

**Evidence** [tax_withholding_entry.py L834–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L834-L858) `TaxWithholdingController._set_item_wise_tax_for_tds`

**Tests cited** `TestTaxWithholdingCategory.test_multi_category_single_supplier`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`

---

<a id="e-acc-price-tax-421"></a>

### E-ACC-PRICE-TAX-421 · Spread unused allowance

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice)` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

Item withholding is enabled with a category matching this account and both category and item taxable balances are nonzero. When unused threshold and total item base are both truthy, distribute allowance by the item’s share of total category item base. Clamp the reduced item basis at zero. Without either input use the unchanged item base.

**Conditions**

- Item withholding is enabled with a category matching this account and both category and item taxable balances are nonzero.

**Steps**

1. When unused threshold and total item base are both truthy, distribute allowance by the item’s share of total category item base.
2. Clamp the reduced item basis at zero.
3. Without either input use the unchanged item base.

**Edge cases**

- The category taxable amount used here is the working balance left after the threshold exemption was taken from it; it is zero for a below-threshold category or a fully exempt one, and then no item detail is written for that category, even if tax from earlier documents is withheld on this one.
- For a negative item base with a nonzero unused allowance, the floor at zero makes the effective base zero.

**Formula**

Effective base = max(0, item base − item base ÷ category item total × unused threshold).

**Evidence** [tax_withholding_entry.py L860–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L860-L884) `TaxWithholdingController._set_item_wise_tax_for_tds`; [tax_withholding_entry.py L405–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L405-L414) `TaxWithholdingController._create_entries_for_category`; [tax_withholding_entry.py L448–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L448-L449) `TaxWithholdingController._create_threshold_exemption_entry`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_with_tax_on_excess_amount`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`

---

<a id="e-acc-price-tax-422"></a>

### E-ACC-PRICE-TAX-422 · Signed item tax allocation

`calculation` · trigger `validate (Sales Invoice, Purchase Invoice)` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

An enabled item has a matching account category and both taxable bases are truthy. Allocate total category withholding in proportion to effective item base over the working category taxable amount. Round at tax amount precision and use zero if no money exists. Negate only for Deduct. Append item, charge, standard category rate, signed amount and original item taxable base. No residual balancing appears here.

**Conditions**

- An enabled item has a matching account category and both taxable bases are truthy.

**Steps**

1. Allocate total category withholding in proportion to effective item base over the working category taxable amount.
2. Round at tax amount precision and use zero if no money exists.
3. Negate only for Deduct.
4. Append item, charge, standard category rate, signed amount and original item taxable base.
5. No residual balancing appears here.

**Edge cases**

- The category withholding includes every amount withheld on this document, including tax caught up for earlier documents, and it is all spread over the current item lines. The recorded rate stays the category rate even when a certificate rate produced the money. Each item amount is rounded on its own, so the item amounts need not add up exactly to the tax row.

**Formula**

Item money = direction × `flt`(category withholding × effective base ÷ category taxable amount, tax amount precision).

**Evidence** [tax_withholding_entry.py L860–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L860-L874) `TaxWithholdingController._set_item_wise_tax_for_tds`; [tax_withholding_entry.py L885–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L885-L902) `TaxWithholdingController._set_item_wise_tax_for_tds`; [tax_withholding_entry.py L907–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L907-L912) `TaxWithholdingController._get_category_withholding_map`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_multi_category_single_supplier`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`

---

<a id="e-acc-price-tax-423"></a>

### E-ACC-PRICE-TAX-423 · Advance payment policy

`defaulting` · trigger `validate, on_submit, on_cancel (Payment Entry)` · applies to Payment Entry, Tax Withholding Entry · confidence high

The payment passes standard applicability and has a category. Use the payment’s party type and party and return its header category alone, or no names when absent. Always treat the threshold as crossed and unused threshold as zero for payment processing.

**Conditions**

- The payment passes standard applicability and has a category.

**Evidence** [tax_withholding_entry.py L1217–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1217-L1223) `PaymentTaxWithholding.__init__`; [tax_withholding_entry.py L1225–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1225-L1229) `PaymentTaxWithholding._get_category_names`; [tax_withholding_entry.py L1277–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1277-L1279) `PaymentTaxWithholding._is_threshold_crossed_for_category`; [tax_withholding_entry.py L1281–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1281-L1283) `PaymentTaxWithholding._get_unused_threshold`

**Tests cited** `TestTaxWithholdingCategory.test_tcs_on_allocated_advance_payments`, `TestTaxWithholdingCategory.test_tds_deduction_for_po_via_payment_entry`, `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`

---

<a id="e-acc-price-tax-424"></a>

### E-ACC-PRICE-TAX-424 · Payment advance base

`calculation` · trigger `validate (Payment Entry)` · applies to Payment Entry, Tax Withholding Entry · confidence high

For a payment entry the taxable amount is the unallocated amount plus the allocated amounts of references whose type is an advance payment document type, in party currency, converted with the exchange rate of the party side and rounded at controller precision. The advance types are those registered by installed applications: ERPNext registers Sales Order and Purchase Order, and HRMS adds Leave Encashment, Gratuity and Employee Advance. The rate is the source exchange rate for Receive and the target exchange rate for any other payment type, each replaced by 1 when empty. The result is assigned to the single category, and tax rows are kept in company currency with a factor of 1.

**Conditions**

- A payment has a resolved category. Add allocations only for configured advance reference types.

**Steps**

1. Start with unallocated party-currency money and add numeric allocations to receivable or payable advance types, registered here as Sales Order and Purchase Order.
2. Multiply by source exchange rate for Receive and target rate otherwise, each defaulting to one.
3. Round at controller precision and assign the first category.
4. Tax rows use company currency with factor one.

**Formula**

Base = `flt`((unallocated + eligible allocations) × exchange rate, controller precision).

**Evidence** [tax_withholding_entry.py L1231–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1231-L1244) `PaymentTaxWithholding._update_taxable_amounts`; [tax_withholding_entry.py L1246–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1246-L1250) `PaymentTaxWithholding.get_conversion_rate`; [tax_withholding_entry.py L1252–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1252-L1254) `PaymentTaxWithholding.get_tax_row_conversion_rate`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_tcs_on_allocated_advance_payments`, `TestTaxWithholdingCategory.test_tds_deduction_for_po_via_payment_entry`, `TestTaxWithholdingCategory.test_tds_with_multi_currency_invoice`

---

<a id="e-acc-price-tax-425"></a>

### E-ACC-PRICE-TAX-425 · Payment open queue

`state` · trigger `validate (Payment Entry)` · applies to Payment Entry, Tax Withholding Entry · confidence high

The payment has taxable money to process. Create one default entry with full category taxable amount. Blank taxable type, name and date. Put it alone in the over queue, leaving the under queue empty without loading prior entries.

**Conditions**

- The payment has taxable money to process.

**Steps**

1. Create one default entry with full category taxable amount.
2. Blank taxable type, name and date.
3. Put it alone in the over queue, leaving the under queue empty without loading prior entries.

**Edge cases**

- Because the under-withheld queue is empty, a payment never collects earlier shortfalls; its generated rows have no taxable document and are stored as Over Withheld until an invoice settles them.
- The general threshold history is not consulted, so no below-threshold or exemption row is produced.

**Evidence** [tax_withholding_entry.py L1259–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1259-L1275) `PaymentTaxWithholding._get_open_entries_for_category`; [tax_withholding_entry.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1277-L1283) `PaymentTaxWithholding._is_threshold_crossed_for_category`; [tax_withholding_entry.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L69-L70) `TaxWithholdingEntry.get_status`

**Tests cited** `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`, `TestTaxWithholdingCategory.test_payment_entry_with_ldc_and_invoice_adjustment`

---

<a id="e-acc-price-tax-426"></a>

### E-ACC-PRICE-TAX-426 · Journal party discovery

`defaulting` · trigger `validate, on_submit, on_cancel (Journal Entry, each time the controller is built)` · applies to Journal Entry, Tax Withholding Entry · confidence medium

Scan every account row. A party candidate must be a named Customer or Supplier. Initialize empty party and direction state and clear inherited precision. Capture the first qualifying party, type, account and row. Flag multiple parties when a later qualifying name differs, regardless of type. Independently collect every marked tax row. Set directions only for a resolved party.

**Conditions**

- Scan every account row. A party candidate must be a named Customer or Supplier.

**Steps**

1. Initialize empty party and direction state and clear inherited precision.
2. Capture the first qualifying party, type, account and row.
3. Flag multiple parties when a later qualifying name differs, regardless of type.
4. Independently collect every marked tax row.
5. Set directions only for a resolved party.

**Open questions**

- If no Customer or Supplier row qualifies after [E-ACC-PRICE-TAX-499](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-499), which error reaches the user first when the calculation lacks party and direction data?

**Evidence** [tax_withholding_entry.py L1289–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1289-L1302) `JournalTaxWithholding.__init__`; [tax_withholding_entry.py L1304–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1304-L1320) `JournalTaxWithholding._setup_party_info`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-427"></a>

### E-ACC-PRICE-TAX-427 · Journal direction and context

`defaulting` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

A party has been selected for direction setup. Supplier uses credit as primary and debit as reverse. Customer uses debit as primary and credit as reverse. Use the primary field’s row precision and the party row exchange rate defaulting to one if absent. Use the header category alone when present, and no linked advances.

**Conditions**

- A party has been selected for direction setup.

**Steps**

1. Supplier uses credit as primary and debit as reverse.
2. Customer uses debit as primary and credit as reverse.
3. Use the primary field’s row precision and the party row exchange rate defaulting to one if absent.
4. Use the header category alone when present, and no linked advances.

**Edge cases**

- Because a journal reports no linked advances, earlier over-withheld rows whose withholding document is a Payment Entry or Journal Entry are skipped and are never netted by a journal.

**Evidence** [tax_withholding_entry.py L1322–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1322-L1334) `JournalTaxWithholding._setup_direction_fields`; [tax_withholding_entry.py L1336–1340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1336-L1340) `JournalTaxWithholding._get_category_names`; [tax_withholding_entry.py L1366–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1366-L1367) `JournalTaxWithholding.get_conversion_rate`; [tax_withholding_entry.py L1528–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1528-L1530) `JournalTaxWithholding._get_linked_payments`; [tax_withholding_entry.py L489–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L489-L506) `TaxWithholdingController._categorize_historical_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-428"></a>

### E-ACC-PRICE-TAX-428 · Journal eligibility

`validation` · trigger `validate` · applies to Journal Entry, Tax Withholding Entry · confidence high

The application flag is true, voucher type is Debit Note or Credit Note and the header category exists. Apply journal withholding only when all conditions hold. Otherwise empty the withholding entry table and return false. This predicate does not explicitly clear tax account rows.

**Conditions**

- The application flag is true, voucher type is Debit Note or Credit Note and the header category exists.

**Steps**

1. Apply journal withholding only when all conditions hold.
2. Otherwise empty the withholding entry table and return false.
3. This predicate does not explicitly clear tax account rows.

**Settings**

- Journal Entry `apply_tds` enables note withholding.

**Edge cases**

- Unlike the invoice controller, this test does not look at `is_opening`.
- Because the calculation is skipped entirely, the tax row update never runs for an ineligible journal: withholding account rows added earlier and the reduction already made on the party row stay as they are.

**Evidence** [tax_withholding_entry.py L1398–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1398-L1399) `JournalTaxWithholding._should_apply_tds`; [tax_withholding_entry.py L1517–1526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1517-L1526) `JournalTaxWithholding._is_tax_withholding_applicable`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`; [tax_withholding_entry.py L1172–1172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1172-L1172) `TaxWithholdingController._is_tax_withholding_applicable`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`, `TestTaxWithholdingCategory.test_journal_entry_negative_amount_debit_note`

---

<a id="e-acc-price-tax-429"></a>

### E-ACC-PRICE-TAX-429 · Journal signed base

`calculation` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

Category details exist. Exclude Tax and Chargeable accounts, the captured party account and all marked withholding rows. Read company account classifications. Sum each remaining account’s reverse side less primary side and round the aggregate to journal controller precision. Assign the result to the first category. A missing category skips assignment.

**Conditions**

- Category details exist. Exclude Tax and Chargeable accounts, the captured party account and all marked withholding rows.

**Steps**

1. Read company account classifications.
2. Sum each remaining account’s reverse side less primary side and round the aggregate to journal controller precision.
3. Assign the result to the first category.
4. A missing category skips assignment.

**Edge cases**

- The amounts summed are the company-currency `debit` and `credit`. The result may be negative or zero; a zero basis produces no withholding rows.

**Formula**

Base = `flt`(sum of reverse − primary, party field precision).

**Evidence** [tax_withholding_entry.py L1342–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1342-L1348) `JournalTaxWithholding._update_taxable_amounts`; [tax_withholding_entry.py L1350–1364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1350-L1364) `JournalTaxWithholding._calculate_net_total`; [tax_withholding_entry.py L1327–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1327-L1334) `JournalTaxWithholding._setup_direction_fields`; [tax_withholding_entry.py L401–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L401-L402) `TaxWithholdingController._create_entries_for_category`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`, `TestTaxWithholdingCategory.test_journal_entry_negative_amount_debit_note`

---

<a id="e-acc-price-tax-430"></a>

### E-ACC-PRICE-TAX-430 · Journal row update sequence

`state` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

The journal tax update requires `apply_tds` and a `voucher_type` of `Credit Note` or `Debit Note` to continue past cleanup. If ineligible remove all marked rows and exit. Reject multiple parties before fetching account totals. An empty map returns before resetting old rows. Otherwise undo existing tax, then for each nonzero total upsert the tax line and adjust the party. Recalculate totals even when a nonempty map contains only zeros. Different party names prevent withholding and require a single party per entry.

**Conditions**

- The journal tax update requires `apply_tds` and a `voucher_type` of `Credit Note` or `Debit Note` to continue past cleanup.

**Steps**

1. If ineligible remove all marked rows and exit.
2. Reject multiple parties before fetching account totals.
3. An empty map returns before resetting old rows.
4. Otherwise undo existing tax, then for each nonzero total upsert the tax line and adjust the party.
5. Recalculate totals even when a nonempty map contains only zeros.

**Refused when**

- Different party names prevent withholding and require a single party per entry.

**Edge cases**

- The account totals count only rows withheld on this journal. When a recalculation produces only below-threshold rows, the map is empty and the update returns before undoing anything, so tax rows and the party reduction from an earlier calculation remain.
- Through validation the cleanup branch for an ineligible journal is not reached, because the whole calculation is skipped first ([E-ACC-PRICE-TAX-428](/kb/rules/e-acc-price-tax-4/#e-acc-price-tax-428)).
- When totals are present but all zero, earlier tax rows are zeroed and left in place; a later validation refuses rows with neither debit nor credit.

**Evidence** [tax_withholding_entry.py L1374–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1374-L1396) `JournalTaxWithholding.update_tax_rows`; [tax_withholding_entry.py L1398–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1398-L1399) `JournalTaxWithholding._should_apply_tds`; [tax_withholding_entry.py L917–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L917-L921) `TaxWithholdingController._calculate_account_wise_amount`; [journal_entry.py L975–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L975-L979) `JournalEntry.validate_debit_credit_amount`; [tax_withholding_entry.py L1411–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1411-L1418) `JournalTaxWithholding._reset_existing_tds`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-431"></a>

### E-ACC-PRICE-TAX-431 · Undo prior journal tax

`state` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

For each previously marked journal row, subtract its debit from its credit and round at controller precision. When the difference is nonzero, undo that signed adjustment on the party row and clear both debit and credit in company and account currencies. A row with zero rounded difference stays unchanged.

**Conditions**

- A marked journal row has a nonzero difference between credit and debit after rounding.

**Steps**

1. For each previously marked journal row, subtract its debit from its credit and round at controller precision.
2. When the difference is nonzero, undo that signed adjustment on the party row and clear both debit and credit in company and account currencies.
3. A row with zero rounded difference stays unchanged.

**Evidence** [tax_withholding_entry.py L1401–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1401-L1418) `JournalTaxWithholding._reset_existing_tds`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-432"></a>

### E-ACC-PRICE-TAX-432 · Party adjustment signs

`calculation` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

A selected party row is adjusted. Reverse operation flips direction. A falsy primary amount selects the opposite field. Round input, then divide that rounded money by party exchange rate default one when absent and round again. Negate both when using the opposite field. Multiply by positive one for Customer and negative one for Supplier, reversing that multiplier for undo. Add to the active field and its account-currency counterpart, rounding both updated amounts to controller precision.

**Conditions**

- A selected party row is adjusted. Reverse operation flips direction. A falsy primary amount selects the opposite field.

**Steps**

1. Round input, then divide that rounded money by party exchange rate default one when absent and round again.
2. Negate both when using the opposite field.
3. Multiply by positive one for Customer and negative one for Supplier, reversing that multiplier for undo.
4. Add to the active field and its account-currency counterpart, rounding both updated amounts to controller precision.

**Edge cases**

- An explicitly zero exchange rate has no division safeguard here.

**Formula**

Party delta = rounded amount × party direction × active-side sign × reversal sign.

**Evidence** [tax_withholding_entry.py L1420–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1420-L1454) `JournalTaxWithholding._update_party_amount`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`, `TestTaxWithholdingCategory.test_journal_entry_negative_amount_debit_note`

---

<a id="e-acc-price-tax-433"></a>

### E-ACC-PRICE-TAX-433 · Journal withholding account line

`defaulting` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

The account has nonzero computed withholding. Resolve account currency and its posting-date exchange rate to company default currency. Take the first marked account match. If absent append a marked row with currencies, exchange rate, document or default company cost center and all debit and credit fields zero. Existing row metadata is not replaced here.

**Conditions**

- The account has nonzero computed withholding.

**Steps**

1. Resolve account currency and its posting-date exchange rate to company default currency.
2. Take the first marked account match.
3. If absent append a marked row with currencies, exchange rate, document or default company cost center and all debit and credit fields zero.
4. Existing row metadata is not replaced here.

**Edge cases**

- The rate is looked up again on every calculation, but an existing marked row keeps its stored `exchange_rate`. The account-currency amount is derived with the new rate and the company amount is then recomputed from it with the stored rate, so the two can differ from the computed tax when the rates differ.

**Evidence** [tax_withholding_entry.py L1456–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1456-L1488) `JournalTaxWithholding._create_or_update_tds_row`; [tax_withholding_entry.py L1490–1498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1490-L1498) `JournalTaxWithholding._create_or_update_tds_row`; [journal_entry.py L1037–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1037-L1038) `JournalEntry.set_amounts_in_company_currency`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-434"></a>

### E-ACC-PRICE-TAX-434 · Journal tax credit

`posting` · trigger `validate (row prepared), on_submit (row posted)` · applies to Journal Entry, Tax Withholding Entry · confidence high

A tax line was resolved for a nonzero account total and journal submission posts the prepared accounts. Set company credit to tax rounded at controller precision and account credit to that amount divided by the account-to-company exchange rate and rounded again. Zero both debit fields even for negative tax. Remove other marked rows. Journal posting uses the configured merge choice and cancellation passes the cancel flag before withholding cleanup.

**Conditions**

- A tax line was resolved for a nonzero account total and journal submission posts the prepared accounts.

**Steps**

1. Set company credit to tax rounded at controller precision and account credit to that amount divided by the account-to-company exchange rate and rounded again.
2. Zero both debit fields even for negative tax.
3. Remove other marked rows.
4. Journal posting uses the configured merge choice and cancellation passes the cancel flag before withholding cleanup.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls journal merging.

**Refused when**

- Submission is refused when total debit and total credit differ.

**Edge cases**

- After the update the company amounts are recomputed as account amount times row rate. With a foreign-currency tax account, rounding can leave the tax row different from the amount taken off the party row, and submission refuses a journal whose debits and credits differ.

**Formula**

Account credit = rounded value of the rounded company tax divided by the withholding exchange rate. Both rounding operations use controller precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customer receivable increases or supplier payable credit decreases | Withholding account | The journal uses the signed tax in company currency and divides it by the withholding exchange rate in account currency. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L1460–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1460-L1465) `JournalTaxWithholding._create_or_update_tds_row`; [tax_withholding_entry.py L1490–1500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1490-L1500) `JournalTaxWithholding._create_or_update_tds_row`; [journal_entry.py L217–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L224) `JournalEntry.on_submit`; [journal_entry.py L333–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L334) `JournalEntry.on_cancel`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [tax_withholding_entry.py L1322–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1322-L1334) `JournalTaxWithholding._setup_direction_fields`; [tax_withholding_entry.py L1420–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1420-L1454) `JournalTaxWithholding._update_party_amount`; [tax_withholding_entry.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1512-L1515) `JournalTaxWithholding._recalculate_totals`; [journal_entry.py L981–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L981-L988) `JournalEntry.validate_total_debit_and_credit`; [journal_entry.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L212-L215) `JournalEntry.before_submit`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`, `TestTaxWithholdingCategory.test_journal_entry_negative_amount_debit_note`

---

<a id="e-acc-price-tax-435"></a>

### E-ACC-PRICE-TAX-435 · Single journal tax row

`state` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

A cleanup request supplies the row to preserve or null. Remove every marked account row other than the current one. With no current row remove them all. Ordinary rows survive.

**Conditions**

- A cleanup request supplies the row to preserve or null.

**Steps**

1. Remove every marked account row other than the current one.
2. With no current row remove them all.
3. Ordinary rows survive.

**Edge cases**

- When processing multiple accounts each cleanup can discard the previous account’s row.

**Evidence** [tax_withholding_entry.py L1502–1510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1502-L1510) `JournalTaxWithholding._cleanup_duplicate_tds_rows`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`

---

<a id="e-acc-price-tax-436"></a>

### E-ACC-PRICE-TAX-436 · Refresh journal balances

`state` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

After changing the account rows, the journal withholding update recomputes the company-currency amounts, then the total debit, total credit and difference, then the against-account descriptions. The controller also defines `calculate_taxes_and_totals` with the same three steps, but the journal replaces the tax row update that would call it.

**Conditions**

- The tax row update reached its end without an early return.

**Refused when**

- An account row holding both a debit and a credit is refused while the totals are computed.

**Evidence** [tax_withholding_entry.py L1369–1372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1369-L1372) `JournalTaxWithholding.calculate_taxes_and_totals`; [tax_withholding_entry.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1512-L1515) `JournalTaxWithholding._recalculate_totals`; [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`; [tax_withholding_entry.py L1396–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1396-L1396) `JournalTaxWithholding.update_tax_rows`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`

---

<a id="e-acc-price-tax-437"></a>

### E-ACC-PRICE-TAX-437 · Template tax picker and fallback

`integration` · trigger `client` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The form loads with a taxes field. Offer company leaf cost centers. Search noncancelled, enabled leaf accounts in that company with company currency or blank, applying text containment and permission conditions. First restrict types to Tax and Chargeable plus Expense Account on sales or Income Account and Expenses Included In Valuation on purchases. If that page is empty retry without the type restriction. Return name and parent by descending index then name, with requested offset and limit.

**Conditions**

- The form loads with a taxes field.

**Steps**

1. Offer company leaf cost centers.
2. Search noncancelled, enabled leaf accounts in that company with company currency or blank, applying text containment and permission conditions.
3. First restrict types to Tax and Chargeable plus Expense Account on sales or Income Account and Expenses Included In Valuation on purchases.
4. If that page is empty retry without the type restriction.
5. Return name and parent by descending index then name, with requested offset and limit.

**Evidence** [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`; [accounts.js L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L8-L51) `<module>`; [queries.py L135–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L135-L177) `tax_account_query`

---

<a id="e-acc-price-tax-438"></a>

### E-ACC-PRICE-TAX-438 · Editable charge input

`validation` · trigger `client` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A tax row renders, opens or changes charge type. For Actual make amount editable and required, disabling and releasing rate. Reverse both choices for other types. Apply the change to the open row or current grid row. Form validation clears both column-level requirements if taxes exist.

**Conditions**

- A tax row renders, opens or changes charge type.

**Steps**

1. For Actual make amount editable and required, disabling and releasing rate.
2. Reverse both choices for other types.
3. Apply the change to the open row or current grid row.
4. Form validation clears both column-level requirements if taxes exist.

**Evidence** [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`; [accounts.js L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L8-L22) `<module>`; [accounts.js L52–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L52-L79) `<module>`; [accounts.js L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L167-L176) `<module>`

---

<a id="e-acc-price-tax-439"></a>

### E-ACC-PRICE-TAX-439 · Account selection defaults

`defaulting` · trigger `client` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

Account changes outside submitted status and a nonempty account is selected. Require a charge type first. Request the cached account name and tax rate with select access for select-only users and read access otherwise. Populate description and for non-Actual charges use the returned rate or zero. Skip submitted rows.

**Conditions**

- Account changes outside submitted status and a nonempty account is selected.

**Steps**

1. Require a charge type first.
2. Request the cached account name and tax rate with select access for select-only users and read access otherwise.
3. Populate description and for non-Actual charges use the returned rate or zero.
4. Skip submitted rows.

**Refused when**

- Selecting an account before the charge type triggers a warning and clears the link.
- Insufficient account permission denies the lookup.

**Evidence** [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`; [accounts.js L130–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L130-L157) `<module>`; [accounts_controller.py L3881–3887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3881-L3887) `get_tax_rate`

---

<a id="e-acc-price-tax-440"></a>

### E-ACC-PRICE-TAX-440 · Immediate charge checks

`validation` · trigger `client` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

Reference, rate, amount, charge type or inclusive flag changes. If description is missing, remove the last spaced-hyphen segment from the account name to derive it. For a warning invalidate the form, refresh taxes and throw. The prior-row branch requires a populated reference, making its inner missing-reference warning unreachable.

**Conditions**

- Reference, rate, amount, charge type or inclusive flag changes.

**Steps**

1. If description is missing, remove the last spaced-hyphen segment from the account name to derive it.
2. For a warning invalidate the form, refresh taxes and throw.
3. The prior-row branch requires a populated reference, making its inner missing-reference warning unreachable.

**Refused when**

- Without a type and with any reference, rate or amount, request a type and clear the reference and both numbers.
- Actual, net-total and paid-amount modes reject and clear a reference, explaining the prior-row restriction.
- A previous-row mode with reference in the first row fails and clears the type.
- If reached, the missing-reference branch requests a valid reference and clears it.
- An index at least the current row fails and clears the reference with an earlier-row requirement.

**Evidence** [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`; [accounts.js L81–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L81-L127) `<module>`; [accounts.js L158–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L158-L181) `<module>`

---

<a id="e-acc-price-tax-441"></a>

### E-ACC-PRICE-TAX-441 · Inclusive checkbox recovery

`validation` · trigger `client` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The inclusion checkbox changes and evaluates as nonzero for inclusion tests. Check charge validity first, then inclusion. On any failure clear and refresh the checkbox and propagate the error. With a form, previous-total checks all rows through its reference and bypasses the later valuation branch.

**Conditions**

- The inclusion checkbox changes and evaluates as nonzero for inclusion tests.

**Steps**

1. Check charge validity first, then inclusion.
2. On any failure clear and refresh the checkbox and propagate the error.
3. With a form, previous-total checks all rows through its reference and bypasses the later valuation branch.

**Refused when**

- An Actual charge cannot be marked inclusive and the row is identified.
- A previous amount based on an exclusive row fails with that row identified.
- A previous total with any exclusive predecessor through the reference fails with the required range.
- A Valuation charge reaching the final branch fails as incompatible with inclusion.

**Evidence** [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`; [accounts.js L177–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L177-L230) `<module>`

---

<a id="e-acc-price-tax-442"></a>

### E-ACC-PRICE-TAX-442 · Template row export

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_taxes_and_charges` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A template name is provided. Public access requires select permission. Return no rows for an empty name. The public route checks permission, then the internal loader accepts only the two tax template types. Preserve row order but remove type, identity, owner, creation and modification data, status, index and all three parent pointers. Internal calls bypass the public permission check.

**Conditions**

- A template name is provided. Public access requires select permission.

**Steps**

1. Return no rows for an empty name.
2. The public route checks permission, then the internal loader accepts only the two tax template types.
3. Preserve row order but remove type, identity, owner, creation and modification data, status, index and all three parent pointers.
4. Internal calls bypass the public permission check.

**Refused when**

- Refuse a named template without select permission.
- Reject a non-template type as an invalid tax master.

**Evidence** [sales_taxes_and_charges_template.py L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L32-L37) `<module>`; [purchase_taxes_and_charges_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L27-L32) `<module>`; [accounts_controller.py L3892–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3892-L3902) `<module>`; [accounts_controller.py L3932–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3932-L3959) `<module>`; [__init__.py L86–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L86-L98) `<module>`

**Tests cited** `TestSalesTaxesandChargesTemplate.test_get_taxes_and_charges_checks_the_template`, `TestSalesTaxesandChargesTemplate.test_get_taxes_and_charges_allows_subcontracting_and_manufacturing_roles`, `TestSalesTaxesandChargesTemplate.test_internal_callers_skip_the_template_check`

---

<a id="e-acc-price-tax-443"></a>

### E-ACC-PRICE-TAX-443 · Default template lookup

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.get_default_taxes_and_charges` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

With a company, the requested master must be a sales or purchase tax template. Public access requires permission on a returned name. Without company return an empty mapping. If the existing template already belongs to that company return no replacement. Otherwise fetch the company default by flag and company, returning name and internal row export. The public wrapper checks select access to a resolved default. The internal route omits this check.

**Conditions**

- With a company, the requested master must be a sales or purchase tax template. Public access requires permission on a returned name.

**Steps**

1. Without company return an empty mapping.
2. If the existing template already belongs to that company return no replacement.
3. Otherwise fetch the company default by flag and company, returning name and internal row export.
4. The public wrapper checks select access to a resolved default.
5. The internal route omits this check.

**Refused when**

- Reject a type outside the two template types.
- A resolved default without select permission causes a permission failure.

**Evidence** [sales_taxes_and_charges_template.py L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L32-L37) `<module>`; [purchase_taxes_and_charges_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L27-L32) `<module>`; [accounts_controller.py L3892–3929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3892-L3929) `<module>`; [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`

**Tests cited** `TestSalesTaxesandChargesTemplate.test_get_default_taxes_and_charges_checks_the_default_template`, `TestSalesTaxesandChargesTemplate.test_get_default_taxes_and_charges_checks_another_companys_default`, `TestSalesTaxesandChargesTemplate.test_internal_callers_skip_the_template_check`

---

<a id="e-acc-price-tax-444"></a>

### E-ACC-PRICE-TAX-444 · Initialize transaction taxes

`defaulting` · trigger `called-by:set_taxes` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A taxes field exists, the table is empty and the document is new or the POS profile changed on a POS Sales Invoice. Get the template type from link metadata. If the company is set and no template is selected, fetch the default for that company. Append rows from the selected template if present. Existing rows bypass initialization.

**Conditions**

- A taxes field exists, the table is empty and the document is new or the POS profile changed on a POS Sales Invoice.

**Steps**

1. Get the template type from link metadata.
2. If the company is set and no template is selected, fetch the default for that company.
3. Append rows from the selected template if present.
4. Existing rows bypass initialization.

**Evidence** [sales_taxes_and_charges_template.py L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L32-L37) `<module>`; [purchase_taxes_and_charges_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L27-L32) `<module>`; [accounts_controller.py L1580–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1580-L1601) `<module>`; [accounts_controller.py L1625–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1625-L1629) `AccountsController.append_taxes_from_master`

---

<a id="e-acc-price-tax-445"></a>

### E-ACC-PRICE-TAX-445 · Optional automatic tax rows

`defaulting` · trigger `called-by:set_taxes_and_charges` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The document is not a Material Request, is not POS, has no existing taxes and lacks the `dont_auto_add_taxes` flag. When enabled and link metadata supplies a type, append the selected template first. Independently when item taxes are enabled, decode each populated item rate map and add missing account heads only. Use On Net Total with rate zero, account as description, Total category, Add and the item-template origin marker.

**Conditions**

- The document is not a Material Request, is not POS, has no existing taxes and lacks the `dont_auto_add_taxes` flag.

**Steps**

1. When enabled and link metadata supplies a type, append the selected template first.
2. Independently when item taxes are enabled, decode each populated item rate map and add missing account heads only.
3. Use On Net Total with rate zero, account as description, Total category, Add and the item-template origin marker.

**Settings**

- Accounts Settings `add_taxes_from_taxes_and_charges_template` enables header copying.
- Accounts Settings `add_taxes_from_item_tax_template` enables missing-head creation.

**Evidence** [sales_taxes_and_charges_template.py L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L32-L37) `<module>`; [purchase_taxes_and_charges_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L27-L32) `<module>`; [accounts_controller.py L1603–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1603-L1663) `<module>`

---

<a id="e-acc-price-tax-446"></a>

### E-ACC-PRICE-TAX-446 · Disabled transaction template

`validation` · trigger `called-by:validate_enabled_taxes_and_charges` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The document has a selected tax template. Resolve the type from link metadata and check the cached disabled flag. Without a selected template this test does nothing. A disabled selection stops validation and identifies the template and type.

**Conditions**

- The document has a selected tax template.

**Refused when**

- A disabled selection stops validation and identifies the template and type.

**Evidence** [sales_taxes_and_charges_template.py L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L32-L37) `<module>`; [purchase_taxes_and_charges_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L27-L32) `<module>`; [accounts_controller.py L1669–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1669-L1674) `AccountsController.validate_enabled_taxes_and_charges`; [accounts_controller.py L349–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L349-L351) `AccountsController.validate`

---

<a id="e-acc-price-tax-447"></a>

### E-ACC-PRICE-TAX-447 · Address category precedence

`defaulting` · trigger `api:erpnext.accounts.party.get_address_tax_category (called while party details are filled and from the client party script)` · applies to Tax Rule · confidence high

The party's tax category is looked up only when a party is given and no tax category was passed in. For a Customer or Supplier the caller needs select access to the party before its category is read, and when that yields nothing the category of a supplied POS Profile is used. Then the tax category of one address replaces the current value when that address has one: the shipping address if the setting says so, the billing address otherwise. This address value also overrides a category the caller passed in. The result is returned as text, empty when nothing was found.

**Conditions**

- The party lookup needs a party and no passed tax category.
- The address override needs the address selected by the setting to be given and to have a nonempty tax category.

**Settings**

- Accounts Settings `determine_address_tax_category_from` selects Shipping Address or billing.

**Refused when**

- Insufficient party select access blocks the party lookup.

**Edge cases**

- A tax rule later has to match this `tax_category` value exactly ([E-ACC-PRICE-TAX-218](/kb/rules/e-acc-price-tax-2/#e-acc-price-tax-218)).

**Evidence** [party.py L835–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L835-L857) `get_address_tax_category`; [party.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L860-L869) `get_party_tax_category`; [tax_rule.py L237–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L237-L238) `get_tax_template`

---

<a id="e-acc-price-tax-448"></a>

### E-ACC-PRICE-TAX-448 · Transaction tax rule inputs

`integration` · trigger `api:erpnext.accounts.party.set_taxes (also called while party details are filled and by the Lead conversion code)` · applies to Tax Rule · confidence high

Party, type, date and company are passed. Optional filters are added only for truthy inputs. Use normalized party field and company, optional category and groups, resolving missing supplier group from an identified supplier. Merge internal explicit address details if either address is provided and defaults otherwise. Customer, Lead, Prospect and CRM Deal use Sales, with noncustomers replaced by a null customer. Other types use Purchase. Add an integer shopping-cart flag only when truthy and request the ranked template.

**Conditions**

- Party, type, date and company are passed. Optional filters are added only for truthy inputs.

**Steps**

1. Use normalized party field and company, optional category and groups, resolving missing supplier group from an identified supplier.
2. Merge internal explicit address details if either address is provided and defaults otherwise.
3. Customer, Lead, Prospect and CRM Deal use Sales, with noncustomers replaced by a null customer.
4. Other types use Purchase.
5. Add an integer shopping-cart flag only when truthy and request the ranked template.

**Edge cases**

- When at least one address is passed, only the passed addresses contribute locality values; the missing one is not filled from the party defaults, so rules restricted by that other locality are not filtered out. The lookup never passes an item or item group, so rules restricted to them are not filtered out either.

**Evidence** [tax_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L165-L166) `get_tax_rule_party_details`; [tax_rule.py L207–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L207-L220) `get_tax_template`; [party.py L872–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L872-L923) `set_taxes`; [tax_rule.py L232–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L232-L246) `get_tax_template`; [tax_rule.py L185–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L185-L193) `get_address_details`

**Tests cited** `TestTaxRule.test_for_parent_customer_group`, `TestTaxRule.test_for_parent_supplier_group`, `TestTaxRule.test_use_for_shopping_cart_filter`, `TestTaxRule.test_set_taxes_does_not_check_party_details_permission`

---

<a id="e-acc-price-tax-449"></a>

### E-ACC-PRICE-TAX-449 · Item-first template lookup

`integration` · trigger `api:erpnext.stock.get_item_details.get_item_tax_template` · applies to Item Tax Template · confidence high

The caller supplies an item document or a nonempty string code. Load a missing item by cached code. Try item tax rows, then the nearest group and its parents until the first match. Return no template if all fail. With a truthy output object, child type and match, include linked fetch values.

**Conditions**

- The caller supplies an item document or a nonempty string code.

**Steps**

1. Load a missing item by cached code.
2. Try item tax rows, then the nearest group and its parents until the first match.
3. Return no template if all fail.
4. With a truthy output object, child type and match, include linked fetch values.

**Refused when**

- Without an item, reject a missing or non-string code and request an item identity.

**Evidence** [item_tax_template.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L23-L26) `<module>`; [get_item_details.py L961–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L961-L963) `get_item_tax_template`; [get_item_details.py L981–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L981-L1008) `<module>`

**Tests cited** `TestItemTaxTemplate.test_superseded_template_is_replaced_with_item_row_before_item_group_row`, `TestItemTaxTemplate.test_item_code_must_be_a_string_to_get_template`

---

<a id="e-acc-price-tax-450"></a>

### E-ACC-PRICE-TAX-450 · Eligible item tax windows

`validation` · trigger `called-by:get_applicable_item_taxes` · applies to Item Tax Template · confidence high

The template is enabled, belongs to the transaction company and starts no later than the effective date. Use bill date, posting date, transaction date then today. Treat an undated start as the minimum date. Ignore the whole rate band when the maximum converts to zero. Otherwise require the numeric company net rate between numeric minimum and maximum inclusively.

**Conditions**

- The template is enabled, belongs to the transaction company and starts no later than the effective date.

**Steps**

1. Use bill date, posting date, transaction date then today.
2. Treat an undated start as the minimum date.
3. Ignore the whole rate band when the maximum converts to zero.
4. Otherwise require the numeric company net rate between numeric minimum and maximum inclusively.

**Evidence** [item_tax_template.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L23-L26) `<module>`; [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1084–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1103) `<module>`; [data.py L119–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L129) `getdate`

**Tests cited** `TestItemTaxTemplate.test_dated_and_rate_band_rows_together`, `TestItemTaxTemplate.test_rate_band_without_valid_from_on_backdated_transaction`, `TestItemTaxTemplate.test_undated_row_is_kept_for_its_tax_category`

---

<a id="e-acc-price-tax-451"></a>

### E-ACC-PRICE-TAX-451 · Item category recency

`integration` · trigger `called-by:_get_item_tax_template` · applies to Item Tax Template · confidence high

Only eligible rows participate. Validation mode returns the matching category list. Sort descending by start and then positive maximum-rate indicator. Keep every tie for highest pair per parent type, parent and string category. In normal mode retain a current category match, or any retained current template if no category matches. Otherwise take the first category match or return none.

**Conditions**

- Only eligible rows participate. Validation mode returns the matching category list.

**Steps**

1. Sort descending by start and then positive maximum-rate indicator.
2. Keep every tie for highest pair per parent type, parent and string category.
3. In normal mode retain a current category match, or any retained current template if no category matches.
4. Otherwise take the first category match or return none.

**Evidence** [item_tax_template.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L23-L26) `<module>`; [get_item_details.py L1029–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1029-L1047) `_get_item_tax_template`; [get_item_details.py L1068–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1085) `<module>`

**Tests cited** `TestItemTaxTemplate.test_dated_and_rate_band_rows_together`, `TestItemTaxTemplate.test_undated_row_is_kept_for_its_tax_category`, `TestItemTaxTemplate.test_template_of_old_tax_category_is_replaced`, `TestItemTaxTemplate.test_superseded_template_is_replaced_on_transaction`

---

<a id="e-acc-price-tax-452"></a>

### E-ACC-PRICE-TAX-452 · Refresh superseded template

`state` · trigger `validate` · applies to Item Tax Template · confidence high

Validation is enabled, this is not a linked return, and an item has code, template and some item or ancestor tax configuration. Combine item and all group rows, using net rate or rate and base net rate or base rate with category, dates and company. Only if a nonempty eligible category list excludes the current template replace it through item-first lookup and notify the user. With an already applied grand-total discount request one extra calculation pass suppressing template validation.

**Conditions**

- Validation is enabled, this is not a linked return, and an item has code, template and some item or ancestor tax configuration.

**Steps**

1. Combine item and all group rows, using net rate or rate and base net rate or base rate with category, dates and company.
2. Only if a nonempty eligible category list excludes the current template replace it through item-first lookup and notify the user.
3. With an already applied grand-total discount request one extra calculation pass suppressing template validation.

**Evidence** [item_tax_template.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L23-L26) `<module>`; [taxes_and_totals.py L53–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L53-L65) `calculate_taxes_and_totals.calculate`; [taxes_and_totals.py L102–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L102-L153) `calculate_taxes_and_totals.validate_item_tax_template`

**Tests cited** `TestItemTaxTemplate.test_superseded_template_is_replaced_on_transaction`, `TestItemTaxTemplate.test_superseded_template_is_replaced_with_item_row_before_item_group_row`

---

<a id="e-acc-price-tax-453"></a>

### E-ACC-PRICE-TAX-453 · Changed template usability

`validation` · trigger `validate` · applies to Item Tax Template · confidence high

Validation is active, this is not a linked return, action is save or submit and the consolidated flag is off. Compare nonempty template selections with saved values keyed by item row name. Check each distinct changed template only. Unchanged draft selections can survive later disablement.

**Conditions**

- Validation is active, this is not a linked return, action is save or submit and the consolidated flag is off.

**Steps**

1. Compare nonempty template selections with saved values keyed by item row name.
2. Check each distinct changed template only.
3. Unchanged draft selections can survive later disablement.

**Refused when**

- Reject a changed disabled template by name.
- Reject a changed template belonging to another company and identify the expected company.

**Evidence** [item_tax_template.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L23-L26) `<module>`; [taxes_and_totals.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L102-L107) `calculate_taxes_and_totals.validate_item_tax_template`; [taxes_and_totals.py L153–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L153-L186) `<module>`

**Tests cited** `TestItemTaxTemplate.test_disabled_template_on_transaction_throws`, `TestItemTaxTemplate.test_draft_submits_after_its_template_is_disabled`, `TestItemTaxTemplate.test_template_of_other_company_on_transaction_throws`

---

<a id="e-acc-price-tax-454"></a>

### E-ACC-PRICE-TAX-454 · Intercompany template removal

`state` · trigger `called-by:clear_item_tax_template_of_other_company` · applies to Item Tax Template · confidence high

The mapped item has a template with cached company different from the target company. Clear the seller’s template on the target item. A missing or same-company selection stays unchanged.

**Conditions**

- The mapped item has a template with cached company different from the target company.

**Evidence** [item_tax_template.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L23-L26) `<module>`; [sales_invoice.py L3406–3406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3406-L3406) `make_inter_company_transaction.update_item`; [sales_invoice.py L3490–3495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3490-L3495) `clear_item_tax_template_of_other_company`

**Tests cited** `TestItemTaxTemplate.test_inter_company_purchase_invoice_drops_seller_template`

---

<a id="e-acc-price-tax-455"></a>

### E-ACC-PRICE-TAX-455 · Account rate overrides

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_tax_map` · applies to Item Tax Template · confidence high

Public retrieval with a named template requires select access. Internal transaction refresh uses the underlying loader directly. Seed rates from document taxes except rows created by item templates. Overlay template rows only for accounts of the document company. Preserve excluded taxes as `N/A` and ordinary zeros as rates. Return JSON by default or a map on request. A mapped numeric rate uses row rate precision, while an absent key falls back to the charge rate.

**Conditions**

- Public retrieval with a named template requires select access. Internal transaction refresh uses the underlying loader directly.

**Steps**

1. Seed rates from document taxes except rows created by item templates.
2. Overlay template rows only for accounts of the document company.
3. Preserve excluded taxes as `N/A` and ordinary zeros as rates.
4. Return JSON by default or a map on request.
5. A mapped numeric rate uses row rate precision, while an absent key falls back to the charge rate.

**Refused when**

- Deny a named template without select access on the public route.

**Evidence** [item_tax_template.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L29-L31) `ItemTaxTemplate.validate`; [item_tax_template.py L33–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L33-L37) `ItemTaxTemplate.set_zero_rate_for_not_applicable_tax`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`; [get_item_details.py L1106–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1106-L1129) `<module>`; [taxes_and_totals.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L188-L194) `calculate_taxes_and_totals.update_item_tax_map`; [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`

**Tests cited** `TestItemTaxTemplate.test_actual_charge_breakup_with_not_applicable_item`, `TestItemTaxTemplate.test_item_tax_map_needs_template_permission`

---

<a id="e-acc-price-tax-456"></a>

### E-ACC-PRICE-TAX-456 · Initialize charge accumulators

`state` · trigger `called-by:initialize_taxes` · applies to Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

A tax table is being recalculated. Reference and inclusion checks run only before discount application. Reset item details and zero row net, total, after-discount tax, current-item tax, running amounts and fractions. Preserve tax amount for Actual and for the applied grand-total discount pass. Otherwise zero it too. Round numeric row fields using their precision.

**Conditions**

- A tax table is being recalculated. Reference and inclusion checks run only before discount application.

**Steps**

1. Reset item details and zero row net, total, after-discount tax, current-item tax, running amounts and fractions.
2. Preserve tax amount for Actual and for the applied grand-total discount pass.
3. Otherwise zero it too.
4. Round numeric row fields using their precision.

**Evidence** [sales_taxes_and_charges.py L23–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L23-L35) `<module>`; [purchase_taxes_and_charges.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L26-L34) `<module>`; [taxes_and_totals.py L367–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L367-L391) `calculate_taxes_and_totals.initialize_taxes`

---

<a id="e-acc-price-tax-457"></a>

### E-ACC-PRICE-TAX-457 · Actual charge allocation

`calculation` · trigger `called-by:calculate_taxes` · applies to Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

The charge is Actual. Items with an excluded tax rate do not enter the denominator. Round the fixed amount to tax amount precision and apportion it by eligible net values. If their sum is zero use the last eligible item. With row rounding enabled round tax and net to respective field precisions. Subtract each share from remaining tax and give all remainder to the last eligible row or the final row when none qualify.

**Conditions**

- The charge is Actual. Items with an excluded tax rate do not enter the denominator.

**Steps**

1. Round the fixed amount to tax amount precision and apportion it by eligible net values.
2. If their sum is zero use the last eligible item.
3. With row rounding enabled round tax and net to respective field precisions.
4. Subtract each share from remaining tax and give all remainder to the last eligible row or the final row when none qualify.

**Settings**

- The runtime `round_row_wise_tax` flag rounds each share before residual correction.

**Formula**

Share with nonzero eligible total = item net amount × rounded charge ÷ eligible net total.

**Evidence** [sales_taxes_and_charges.py L23–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L23-L35) `<module>`; [purchase_taxes_and_charges.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L26-L34) `<module>`; [taxes_and_totals.py L567–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L567-L592) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L657–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L657-L676) `calculate_taxes_and_totals.set_actual_tax_distribution`; [taxes_and_totals.py L755–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L772) `calculate_taxes_and_totals.get_current_tax_and_net_amount`

**Tests cited** `TestItemTaxTemplate.test_actual_charge_breakup_with_not_applicable_item`, `TestItemTaxTemplate.test_actual_charge_goes_to_last_item_when_no_item_is_applicable`

---

<a id="e-acc-price-tax-458"></a>

### E-ACC-PRICE-TAX-458 · Variable item charges

`calculation` · trigger `called-by:get_current_tax_and_net_amount` · applies to Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

The effective tax rate is not the exclusion marker. Excluded items return zero net and tax. For net-total charges use item net, preferring available unrounded net for inclusive charges, and report net only for a mapped account. Prior-amount and prior-total use the referenced row’s current item tax or running gross respectively with one-based indexing. Quantity uses transaction quantity with no monetary net. Other modes use the last configured base resolver or numeric item net. Record item detail unless recomputation is disabled.

**Conditions**

- The effective tax rate is not the exclusion marker. Excluded items return zero net and tax.

**Steps**

1. For net-total charges use item net, preferring available unrounded net for inclusive charges, and report net only for a mapped account.
2. Prior-amount and prior-total use the referenced row’s current item tax or running gross respectively with one-based indexing.
3. Quantity uses transaction quantity with no monetary net.
4. Other modes use the last configured base resolver or numeric item net.
5. Record item detail unless recomputation is disabled.

**Settings**

- The `erpnext_taxable_base_resolvers` hook selects a custom basis by charge type.

**Formula**

Quantity tax = rate × quantity. Other variable charges = rate × applicable base ÷ 100.

**Evidence** [sales_taxes_and_charges.py L23–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L23-L35) `<module>`; [purchase_taxes_and_charges.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L26-L34) `<module>`; [taxes_and_totals.py L755–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L755-L762) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L774–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L774-L800) `calculate_taxes_and_totals.get_current_tax_and_net_amount`; [taxes_and_totals.py L821–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L821-L829) `calculate_taxes_and_totals.get_item_taxable_base`

**Tests cited** `TestItemTaxTemplate.test_superseded_template_is_replaced_on_transaction`

---

<a id="e-acc-price-tax-459"></a>

### E-ACC-PRICE-TAX-459 · Running tax totals

`calculation` · trigger `called-by:calculate_taxes` · applies to Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

Charges are processed in table order for each item. Original amounts accumulate only for non-Actual charges outside an applied grand-total discount pass. Accumulate unadjusted item tax for after-discount values and prior amount references. With a category, Valuation contributes zero and Deduct negates contributions for Purchase Order, Purchase Invoice, Purchase Receipt and Supplier Quotation. Build each item’s running gross from net then preceding gross. The row total uses document net or preceding total plus signed after-discount tax rounded to total precision.

**Conditions**

- Charges are processed in table order for each item. Original amounts accumulate only for non-Actual charges outside an applied grand-total discount pass.

**Steps**

1. Accumulate unadjusted item tax for after-discount values and prior amount references.
2. With a category, Valuation contributes zero and Deduct negates contributions for Purchase Order, Purchase Invoice, Purchase Receipt and Supplier Quotation.
3. Build each item’s running gross from net then preceding gross.
4. The row total uses document net or preceding total plus signed after-discount tax rounded to total precision.

**Formula**

Row total = round(previous total or initial net + signed contribution, total precision).

**Evidence** [sales_taxes_and_charges.py L23–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L23-L35) `<module>`; [purchase_taxes_and_charges.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L26-L34) `<module>`; [taxes_and_totals.py L594–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L594-L619) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L732–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L753) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`

---

<a id="e-acc-price-tax-460"></a>

### E-ACC-PRICE-TAX-460 · Discount distribution discrepancy

`calculation` · trigger `called-by:calculate_taxes` · applies to Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

The basis is Grand Total and a discount was applied or a discount amount or percentage exists. Rebuild cumulative totals. Before application save the final total as the distribution base. After application round each after-discount charge at the first row’s tax amount precision and compute the grand total discrepancy at document grand total precision.

**Conditions**

- The basis is Grand Total and a discount was applied or a discount amount or percentage exists.

**Steps**

1. Rebuild cumulative totals.
2. Before application save the final total as the distribution base.
3. After application round each after-discount charge at the first row’s tax amount precision and compute the grand total discrepancy at document grand total precision.

**Formula**

Difference = rounded(distribution base − document discount − final row total).

**Evidence** [sales_taxes_and_charges.py L23–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L23-L35) `<module>`; [purchase_taxes_and_charges.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L26-L34) `<module>`; [taxes_and_totals.py L621–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L621-L641) `calculate_taxes_and_totals.calculate_taxes`

---

<a id="e-acc-price-tax-461"></a>

### E-ACC-PRICE-TAX-461 · Base amounts and withholding preservation

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes (every tax calculation)` · applies to Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

Whole-unit rounding applies to flagged accounts. A non-null fixed base overrides both base tax values. For flagged heads first round both tax amounts to whole units. Then round both at tax amount precision and net at net amount precision. Convert each by rounding at its own precision then multiplying by conversion rate and rounding at corresponding base precision. Round flagged base taxes to whole units. Replace both base taxes with any fixed amount rounded at base tax precision. Rebuild cumulative total and convert it before final item detail correction.

**Conditions**

- Whole-unit rounding applies to flagged accounts. A non-null fixed base overrides both base tax values.

**Steps**

1. For flagged heads first round both tax amounts to whole units.
2. Then round both at tax amount precision and net at net amount precision.
3. Convert each by rounding at its own precision then multiplying by conversion rate and rounding at corresponding base precision.
4. Round flagged base taxes to whole units.
5. Replace both base taxes with any fixed amount rounded at base tax precision.
6. Rebuild cumulative total and convert it before final item detail correction.

**Settings**

- The `round_off_applicable_accounts` runtime list identifies whole-unit heads.

**Porting notes**

- Whole-unit rounding of flagged heads uses the built-in rounding of the language, which rounds a half to the even neighbour, unlike the configurable rounding method of the other steps.

**Formula**

Base value = round(round(value, field precision) × conversion rate, base field precision).

**Evidence** [tax_withholding_entry.py L808–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L808-L809) `TaxWithholdingController.update_tax_rows`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [taxes_and_totals.py L643–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L643-L655) `calculate_taxes_and_totals.calculate_taxes`; [taxes_and_totals.py L871–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L871-L894) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_tds_with_multi_currency_invoice`, `TestTaxWithholdingCategory.test_tds_rounding_with_decimal_amounts`

---

<a id="e-acc-price-tax-462"></a>

### E-ACC-PRICE-TAX-462 · Shipping in totals

`integration` · trigger `called-by:calculate_shipping_charges` · applies to Shipping Rule · confidence high

The document has items, is not POS and has a populated shipping rule field. Apply the shipping rule after discounted totals and any template retry. Recalculate discounted totals after applying it. Without an applicable rule no shipping pass runs.

**Conditions**

- The document has items, is not POS and has a populated shipping rule field.

**Steps**

1. Apply the shipping rule after discounted totals and any template retry.
2. Recalculate discounted totals after applying it.
3. Without an applicable rule no shipping pass runs.

**Evidence** [shipping_rule.py L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L102-L110) `ShippingRule.apply`; [taxes_and_totals.py L53–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L53-L68) `calculate_taxes_and_totals.calculate`; [taxes_and_totals.py L548–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L548-L557) `calculate_taxes_and_totals.calculate_shipping_charges`

---

<a id="e-acc-price-tax-463"></a>

### E-ACC-PRICE-TAX-463 · Price recovery candidate ordering

`integration` · trigger `called-by:get_pricing_rule_for_item` · applies to Pricing Rule · confidence high

The request is for the same item and price list. Null unit and batch compare as blank. Accept blank or matching unit and blank or matching batch. Unless ignoring party, allow general records with neither party or an exact customer, otherwise an exact supplier when supplied. If dated, enforce inclusive validity using 2000-01-01 and 2500-12-31 for missing ends. Sort descending by the supplied party dimension, batch, validity start and unit. The first lookup removes the usual one-row limit.

**Conditions**

- The request is for the same item and price list. Null unit and batch compare as blank.

**Steps**

1. Accept blank or matching unit and blank or matching batch.
2. Unless ignoring party, allow general records with neither party or an exact customer, otherwise an exact supplier when supplied.
3. If dated, enforce inclusive validity using 2000-01-01 and 2500-12-31 for missing ends.
4. Sort descending by the supplied party dimension, batch, validity start and unit.
5. The first lookup removes the usual one-row limit.

**Porting notes**

- No further key orders complete ties.

**Evidence** [pricing_rule.py L538–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L538-L544) `get_pricing_rule_for_item`; [get_item_details.py L1479–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1479-L1496) `get_item_price`; [get_item_details.py L1535–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1535-L1585) `<module>`; [get_item_details.py L1632–1647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1632-L1647) `get_price_list_rate_for`

**Tests cited** `TestPricingRule.test_remove_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-464"></a>

### E-ACC-PRICE-TAX-464 · Packing and party precedence

`calculation` · trigger `called-by:get_pricing_rule_for_item` · applies to Pricing Rule · confidence high

Initial prices exist and requested quantity is truthy. The party retry requires a party, differing units and no selected party-specific price. Take the first price with no packing unit or with nonzero quantity exactly divisible by its packing unit. Prefer a fitting stock-unit party price on retry. Convert quantity using the row factor default one and round to child stock quantity precision or item price packing precision if the child field is unavailable.

**Conditions**

- Initial prices exist and requested quantity is truthy. The party retry requires a party, differing units and no selected party-specific price.

**Steps**

1. Take the first price with no packing unit or with nonzero quantity exactly divisible by its packing unit.
2. Prefer a fitting stock-unit party price on retry.
3. Convert quantity using the row factor default one and round to child stock quantity precision or item price packing precision if the child field is unavailable.

**Formula**

Stock quantity = `flt`(quantity × conversion factor, stock precision).

**Evidence** [pricing_rule.py L538–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L538-L544) `get_pricing_rule_for_item`; [get_item_details.py L1632–1639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1632-L1639) `get_price_list_rate_for`; [get_item_details.py L1661–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1661-L1699) `<module>`

**Tests cited** `TestPricingRule.test_remove_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-465"></a>

### E-ACC-PRICE-TAX-465 · Transfer row benefits

`calculation` · trigger `called-by:set_missing_item_details` · applies to Pricing Rule · confidence high

The item lookup returns pricing data and the result is not validation-only. For Price set rule references before checking any decoded nonempty alternate list for item code membership. Stop for nonmembers. Set both discounts and replace list rate when a rate flag or Rate mode applies. For a truthy list price compute percentage rate at row rate precision, then prefer list price less a truthy amount discount. A requested successive-rate override with supplied rate wins last. Nonprice results merge supplied gifts.

**Conditions**

- The item lookup returns pricing data and the result is not validation-only.

**Steps**

1. For Price set rule references before checking any decoded nonempty alternate list for item code membership.
2. Stop for nonmembers.
3. Set both discounts and replace list rate when a rate flag or Rate mode applies.
4. For a truthy list price compute percentage rate at row rate precision, then prefer list price less a truthy amount discount.
5. A requested successive-rate override with supplied rate wins last.
6. Nonprice results merge supplied gifts.

**Formula**

Percentage rate = round(list rate × (1 − percentage ÷ 100), rate precision).

**Evidence** [pricing_rule.py L591–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L591-L618) `get_pricing_rule_for_item`; [accounts_controller.py L1479–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1479-L1481) `AccountsController.set_missing_item_details`; [accounts_controller.py L1513–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1513-L1544) `AccountsController.apply_pricing_rule_on_items`

**Tests cited** `TestPricingRule.test_pricing_rule_for_discount`, `TestPricingRule.test_dont_enforce_free_item_qty`

---

<a id="e-acc-price-tax-466"></a>

### E-ACC-PRICE-TAX-466 · Item tracking and orphan gifts

`state` · trigger `called-by:set_missing_item_details` · applies to Pricing Rule · confidence high

Returned pricing names are decoded for tracking. Gift removal requires removed rules no longer used by any tracked row. Append one applied tracking row per name with item code and child identity. Remove still-used names from the deletion set. Delete free rows for remaining removed names unless the rule waives quantity enforcement.

**Conditions**

- Returned pricing names are decoded for tracking. Gift removal requires removed rules no longer used by any tracked row.

**Steps**

1. Append one applied tracking row per name with item code and child identity.
2. Remove still-used names from the deletion set.
3. Delete free rows for remaining removed names unless the rule waives quantity enforcement.

**Evidence** [pricing_rule.py L644–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L644-L644) `get_pricing_rule_for_item`; [accounts_controller.py L1479–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1479-L1481) `AccountsController.set_missing_item_details`; [accounts_controller.py L1497–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1497-L1508) `AccountsController.set_missing_item_details`; [accounts_controller.py L1564–1578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1564-L1578) `AccountsController.set_pricing_rule_details`

**Tests cited** `TestPricingRule.test_dont_enforce_free_item_qty`, `TestPricingRule.test_saved_pricing_rule_is_rechecked_on_save`

---

<a id="e-acc-price-tax-467"></a>

### E-ACC-PRICE-TAX-467 · Manual price warning

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

The document does not ignore pricing and an item references a validation-only rule. The calling controller has currency metadata and the action is `save` or `submit`. Evaluate that item alone using currency, numeric list rate, factor or one, unit, code, group and brand. Accept an unavailable expected rate or a numeric item rate at most the expected rate rounded at row precision. Otherwise warn with row, linked rule and item. This is advisory.

**Conditions**

- The document does not ignore pricing and an item references a validation-only rule.
- The calling controller has currency metadata and the action is `save` or `submit`.

**Steps**

1. Evaluate that item alone using currency, numeric list rate, factor or one, unit, code, group and brand.
2. Accept an unavailable expected rate or a numeric item rate at most the expected rate rounded at row precision.
3. Otherwise warn with row, linked rule and item.
4. This is advisory.

**Evidence** [pricing_rule.py L812–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L812-L828) `get_rate_by_pricing_rule`; [accounts_controller.py L1546–1562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1546-L1562) `AccountsController.validate_applied_pricing_rules`; [accounts_controller.py L4503–4515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4503-L4515) `is_pricing_rule_given`; [accounts_controller.py L355–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L358) `AccountsController.validate`

**Tests cited** `TestPricingRule.test_validate_applied_rule_only_checks_the_row`, `TestPricingRule.test_validate_applied_rate_rule_in_rule_uom`

---

<a id="e-acc-price-tax-468"></a>

### E-ACC-PRICE-TAX-468 · Final item pricing precision

`calculation` · trigger `called-by:calculate_item_rate` · applies to Pricing Rule · confidence high

Automatic rules exclude validation-only rules and are empty when ignored. A missing base clears margins and discounts and sets the margin-inclusive rate to zero. Use list rate for automatic rules and rebuild margins in order. Without them prefer a truthy blanket rate on Sales Order, Quotation or Purchase Order times conversion factor or one at list rate precision, otherwise list rate. Round a percentage-adjusted or amount-adjusted base at margin-inclusive rate precision. Convert positive percentage to money at discount precision. Use the computed result for automatic rules or a falsy typed rate without the keep-zero flag.

**Conditions**

- Automatic rules exclude validation-only rules and are empty when ignored. A missing base clears margins and discounts and sets the margin-inclusive rate to zero.

**Steps**

1. Use list rate for automatic rules and rebuild margins in order.
2. Without them prefer a truthy blanket rate on Sales Order, Quotation or Purchase Order times conversion factor or one at list rate precision, otherwise list rate.
3. Round a percentage-adjusted or amount-adjusted base at margin-inclusive rate precision.
4. Convert positive percentage to money at discount precision.
5. Use the computed result for automatic rules or a falsy typed rate without the keep-zero flag.

**Formula**

Final calculated rate = round(margin-inclusive rate − discount amount, rate precision).

**Evidence** [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`; [taxes_and_totals.py L212–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L212-L246) `calculate_taxes_and_totals.calculate_item_rate`; [taxes_and_totals.py L265–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L265-L273) `calculate_taxes_and_totals.get_rules_to_apply`; [taxes_and_totals.py L1431–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1431-L1454) `<module>`; [blanket_order_pricing.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L16-L16) `<module>`; [blanket_order_pricing.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L40-L46) `get_effective_base_rate`

**Tests cited** `TestPricingRule.test_pricing_rule_with_margin_and_discount`, `TestPricingRule.test_pricing_rule_with_margin_and_discount_amount`, `TestPricingRule.test_typed_rate_stays_when_no_pricing_rule_is_applied`, `TestPricingRule.test_rate_rule_keeps_manual_discount_on_save`

---

<a id="e-acc-price-tax-469"></a>

### E-ACC-PRICE-TAX-469 · Preserve typed price

`state` · trigger `called-by:calculate_item_rate` · applies to Pricing Rule · confidence high

No automatic rule applies and a typed or protected zero rate differs from calculated rate. For a typed rate above base, convert the difference to Amount margin at margin precision, make it the margin-inclusive rate and clear both discounts. Otherwise restore the base as margin-inclusive, set amount discount to base less typed rate at discount precision, clear percentage and remove margin. Equal rates need no correction.

**Conditions**

- No automatic rule applies and a typed or protected zero rate differs from calculated rate.

**Steps**

1. For a typed rate above base, convert the difference to Amount margin at margin precision, make it the margin-inclusive rate and clear both discounts.
2. Otherwise restore the base as margin-inclusive, set amount discount to base less typed rate at discount precision, clear percentage and remove margin.
3. Equal rates need no correction.

**Evidence** [pricing_rule.py L658–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L658-L667) `get_pricing_rule_for_item`; [taxes_and_totals.py L243–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L243-L263) `calculate_taxes_and_totals.calculate_item_rate`; [taxes_and_totals.py L1431–1439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1431-L1439) `<module>`

**Tests cited** `TestPricingRule.test_typed_rate_stays_when_no_pricing_rule_is_applied`

---

<a id="e-acc-price-tax-470"></a>

### E-ACC-PRICE-TAX-470 · Quotation gift identity

`defaulting` · trigger `validate` · applies to Quotation, Coupon Code · confidence high

A quotation has a coupon. Customer resolution needs a party name. Use the named Customer directly. For Lead, Prospect or CRM Deal find a Customer by the corresponding `lead_name`, `prospect_name` or `crm_deal` link. A missing party, failed lookup or unsupported type supplies no customer.

**Conditions**

- A quotation has a coupon. Customer resolution needs a party name.

**Steps**

1. Use the named Customer directly.
2. For Lead, Prospect or CRM Deal find a Customer by the corresponding `lead_name`, `prospect_name` or `crm_deal` link.
3. A missing party, failed lookup or unsupported type supplies no customer.

**Evidence** [utils.py L955–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L955-L957) `validate_coupon_code`; [quotation.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L155-L157) `Quotation.validate`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`

**Tests cited** `TestCouponCode.test_gift_card_customer`

---

<a id="e-acc-price-tax-471"></a>

### E-ACC-PRICE-TAX-471 · Invoice party balance

`posting` · trigger `on_submit` · applies to Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

For each of company and transaction currency, choose the rounded total only when both the corresponding rounding adjustment and rounded total are nonzero. Round the company result at `base_grand_total` precision. The purchase invoice credits the supplier and the sales invoice debits the customer, using company value for a company-currency party account and transaction value otherwise. Carry the invoice project, cost center, due date and invoice reference subject to the return exception. Internal transfers and zero transaction totals skip this party entry.

**Conditions**

- The chosen transaction total is nonzero and the invoice is not an internal transfer. A linked return applies to the original unless `update_outstanding_for_self` is set.

**Steps**

1. For each of company and transaction currency, choose the rounded total only when both the corresponding rounding adjustment and rounded total are nonzero.
2. Round the company result at `base_grand_total` precision.
3. The purchase invoice credits the supplier and the sales invoice debits the customer, using company value for a company-currency party account and transaction value otherwise.
4. Carry the invoice project, cost center, due date and invoice reference subject to the return exception.
5. Internal transfers and zero transaction totals skip this party entry.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customer receivable on sale | Supplier payable on purchase | Each invoice contributes its selected totals in company and transaction currencies to the appropriate party side. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L1199–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1199-L1205) `PurchaseTaxWithholding.__init__`; [tax_withholding_entry.py L1211–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1211-L1214) `SalesTaxWithholding.__init__`; [purchase_invoice.py L1103–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1103-L1124) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L1142–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1142-L1187) `<module>`; [sales_invoice.py L2015–2029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2015-L2029) `SalesInvoice.get_gl_entries`; [sales_invoice.py L2038–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2038-L2078) `SalesInvoice.make_customer_gl_entry`

**Tests cited** `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`, `TestTaxWithholdingCategory.test_tds_deduction_in_purchase_return`

---

<a id="e-acc-price-tax-472"></a>

### E-ACC-PRICE-TAX-472 · Purchase tax posting

`posting` · trigger `on_submit` · applies to Purchase Invoice, Purchase Taxes and Charges, Tax Withholding Entry · confidence high

The category is `Total` or `Valuation and Total` and the base amount after discount is nonzero. The purchase invoice posts each qualifying charge against the supplier using the row cost center. It debits the tax account for `Add` and credits it otherwise, so a positive supplier deduction produces a credit. Use amounts after discount, with base value on the company side and transaction value on the transaction side. The account side uses the base value for company currency and the transaction value otherwise. Other categories do not produce this total-based entry.

**Conditions**

- The category is `Total` or `Valuation and Total` and the base amount after discount is nonzero.

**Steps**

1. The purchase invoice posts each qualifying charge against the supplier using the row cost center.
2. It debits the tax account for `Add` and credits it otherwise, so a positive supplier deduction produces a credit.
3. Use amounts after discount, with base value on the company side and transaction value on the transaction side.
4. The account side uses the base value for company currency and the transaction value otherwise.
5. Other categories do not produce this total-based entry.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Additive purchase tax account | Deductive purchase tax account | Post each tax against the supplier at its post-discount company and transaction values. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L788–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L788-L794) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L808–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L808-L809) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L818–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L818-L832) `TaxWithholdingController._create_tax_row`; [tax_withholding_entry.py L1199–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1199-L1205) `PurchaseTaxWithholding.__init__`; [purchase_invoice.py L1103–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1103-L1124) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L1806–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1806-L1836) `PurchaseInvoice.make_tax_gl_entries`; [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`

**Tests cited** `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`

---

<a id="e-acc-price-tax-473"></a>

### E-ACC-PRICE-TAX-473 · Separate supplier withholding for reporting

`posting` · trigger `on_submit` · applies to Purchase Invoice, Purchase Taxes and Charges, Tax Withholding Entry · confidence high

The invoice enables `apply_tds` and the row has both `is_tax_withholding_account` and nonzero `tax_amount`. For each qualifying purchase tax, the invoice adds a supplier credit for the amounts after discount, then another supplier credit with both amounts negated against the withholding account. Only the second entry requests exclusion from merging. Both use base amounts for company currency and transaction amounts for foreign accounts. The pair changes the presentation but leaves the net payable unchanged. When withholding is disabled or a row fails either test, it produces no pair.

**Conditions**

- The invoice enables `apply_tds` and the row has both `is_tax_withholding_account` and nonzero `tax_amount`.

**Steps**

1. For each qualifying purchase tax, the invoice adds a supplier credit for the amounts after discount, then another supplier credit with both amounts negated against the withholding account.
2. Only the second entry requests exclusion from merging.
3. Both use base amounts for company currency and transaction amounts for foreign accounts.
4. The pair changes the presentation but leaves the net payable unchanged.
5. When withholding is disabled or a row fails either test, it produces no pair.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable against withholding | Supplier payable against expenses | The same post-discount withholding in company and transaction currencies appears on opposite sides. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L1199–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1199-L1205) `PurchaseTaxWithholding.__init__`; [purchase_invoice.py L1103–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1103-L1124) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L1158–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1158-L1187) `PurchaseInvoice.add_supplier_gl_entry`; [purchase_invoice.py L1926–1949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1926-L1949) `PurchaseInvoice.make_gl_entries_for_tax_withholding`

**Tests cited** `TestTaxWithholdingCategory.test_single_threshold_tds`, `TestTaxWithholdingCategory.test_tds_on_gross_total_with_actual_tax_not_applicable_item`

---

<a id="e-acc-price-tax-474"></a>

### E-ACC-PRICE-TAX-474 · Sales tax posting

`posting` · trigger `on_submit` · applies to Sales Invoice, Sales Taxes and Charges, Tax Withholding Entry · confidence high

The sales invoice skips tax rows whose `base_tax_amount_after_discount_amount` is zero. For other rows it credits the tax account against the customer using the row cost center. It uses original tax amounts only when discount accounting is enabled, the discount amount and additional discount account are populated, and the discount applies to the grand total. Otherwise it uses amounts after discount. Round both company and transaction credits at `tax_amount_after_discount_amount` precision. For a company-currency account round the base amount at `base_tax_amount_after_discount_amount` precision, otherwise use the transaction credit.

**Conditions**

- The row has nonzero `base_tax_amount_after_discount_amount`. Original amounts require `enable_discount_accounting`, a nonzero `discount_amount`, an `additional_discount_account` and `apply_discount_on` equal to `Grand Total`.

**Steps**

1. The sales invoice skips tax rows whose `base_tax_amount_after_discount_amount` is zero.
2. For other rows it credits the tax account against the customer using the row cost center.
3. It uses original tax amounts only when discount accounting is enabled, the discount amount and additional discount account are populated, and the discount applies to the grand total.
4. Otherwise it uses amounts after discount.
5. Round both company and transaction credits at `tax_amount_after_discount_amount` precision.
6. For a company-currency account round the base amount at `base_tax_amount_after_discount_amount` precision, otherwise use the transaction credit.

**Settings**

- Selling Settings `enable_discount_accounting` permits the original tax basis for the specified discount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customer receivable through invoice total | Sales tax account | The company and transaction tax amounts follow the discount accounting choice. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L788–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L788-L794) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L808–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L808-L809) `TaxWithholdingController.update_tax_rows`; [tax_withholding_entry.py L818–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L818-L832) `TaxWithholdingController._create_tax_row`; [tax_withholding_entry.py L1208–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1208-L1214) `SalesTaxWithholding.__init__`; [sales_invoice.py L2015–2029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2015-L2029) `SalesInvoice.get_gl_entries`; [sales_invoice.py L2080–2109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2080-L2109) `SalesInvoice.make_tax_gl_entries`; [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`

**Tests cited** `TestTaxWithholdingCategory.test_cumulative_threshold_tcs_on_gross_amount`

---

<a id="e-acc-price-tax-475"></a>

### E-ACC-PRICE-TAX-475 · Included payment charge balance

`calculation` · trigger `called-by:PaymentEntry.get_base_unallocated_amount and PaymentEntry.set_difference_amount` · applies to Payment Entry, Tax Withholding Entry · confidence high

Only rows with `included_in_paid_amount` participate. The payment totals the company values of included tax rows, starting at zero. It adds the base amount for `Add` and subtracts it for every other direction. Excluded rows leave this balance unchanged.

**Conditions**

- Only rows with `included_in_paid_amount` participate.

**Steps**

1. The payment totals the company values of included tax rows, starting at zero.
2. It adds the base amount for `Add` and subtracts it for every other direction.
3. Excluded rows leave this balance unchanged.

**Formula**

Included tax = sum of additive base taxes minus sum of remaining included base taxes.

**Evidence** [tax_withholding_entry.py L1252–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1252-L1254) `PaymentTaxWithholding.get_tax_row_conversion_rate`; [tax_withholding_entry.py L1256–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1256-L1257) `PaymentTaxWithholding.calculate_taxes_and_totals`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`

**Tests cited** `TestTaxWithholdingCategory.test_tcs_on_allocated_advance_payments`, `TestTaxWithholdingCategory.test_tds_deduction_for_po_via_payment_entry`

---

<a id="e-acc-price-tax-476"></a>

### E-ACC-PRICE-TAX-476 · Payment tax posting

`posting` · trigger `on_submit` · applies to Payment Entry, Tax Withholding Entry · confidence high

Every payment tax account must use the company currency. The direction depends on `payment_type` and `add_deduct_tax`. For `Pay` and `Internal Transfer`, the payment debits the tax account on `Add` and credits it otherwise, against the party or failing that `paid_from`. For `Receive` it credits additions and debits other taxes against the party or `paid_to`. The ordinary field receives `tax_amount`, the account field receives `base_tax_amount` and the transaction field receives the latter divided by `transaction_exchange_rate`. The entry uses the tax cost center and requests net posting. The payment processes the map with the configured merge choice.

**Conditions**

- Every payment tax account must use the company currency. The direction depends on `payment_type` and `add_deduct_tax`.

**Steps**

1. For `Pay` and `Internal Transfer`, the payment debits the tax account on `Add` and credits it otherwise, against the party or failing that `paid_from`.
2. For `Receive` it credits additions and debits other taxes against the party or `paid_to`.
3. The ordinary field receives `tax_amount`, the account field receives `base_tax_amount` and the transaction field receives the latter divided by `transaction_exchange_rate`.
4. The entry uses the tax cost center and requests net posting.
5. The payment processes the map with the configured merge choice.

**Settings**

- Accounts Settings `merge_similar_account_heads` selects whether to merge payment lines.

**Refused when**

- A tax account in another currency stops posting and identifies the account and required company currency.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Tax account for outgoing additions or incoming deductions | Tax account for outgoing deductions or incoming additions | Use the payment tax amount and its company value, converting the latter to transaction currency. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L1252–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1252-L1254) `PaymentTaxWithholding.get_tax_row_conversion_rate`; [tax_withholding_entry.py L1256–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1256-L1257) `PaymentTaxWithholding.calculate_taxes_and_totals`; [payment_entry.py L1512–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1512-L1525) `PaymentEntry.build_gl_map`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [payment_entry.py L1830–1866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1830-L1866) `PaymentEntry.add_tax_gl_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tcs_on_allocated_advance_payments`, `TestTaxWithholdingCategory.test_tds_deduction_for_po_via_payment_entry`, `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`

---

<a id="e-acc-price-tax-477"></a>

### E-ACC-PRICE-TAX-477 · Payment tax counterpart

`posting` · trigger `on_submit` · applies to Payment Entry, Tax Withholding Entry · confidence high

The row is outside the paid amount. Foreign payment accounts require the rate for the payment direction. For an excluded tax, the payment reverses the side of the tax posting on `paid_to` for `Receive` or `paid_from` for `Pay` and `Internal Transfer`. It uses the document cost center, requests net posting and enters `tax_amount` in the ordinary field. Start with `base_tax_amount` for account currency. If the payment account is foreign, substitute `tax_amount` divided by the target rate for receipts or source rate otherwise, rounded at `paid_amount` precision. Divide this resulting value by `transaction_exchange_rate` for transaction currency. Included taxes skip this counterpart.

**Conditions**

- The row is outside the paid amount. Foreign payment accounts require the rate for the payment direction.

**Steps**

1. For an excluded tax, the payment reverses the side of the tax posting on `paid_to` for `Receive` or `paid_from` for `Pay` and `Internal Transfer`.
2. It uses the document cost center, requests net posting and enters `tax_amount` in the ordinary field.
3. Start with `base_tax_amount` for account currency.
4. If the payment account is foreign, substitute `tax_amount` divided by the target rate for receipts or source rate otherwise, rounded at `paid_amount` precision.
5. Divide this resulting value by `transaction_exchange_rate` for transaction currency.
6. Included taxes skip this counterpart.

**Porting notes**

- The call supplies the tax account currency even when the payment account is foreign.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payment account when tax is credited | Payment account when tax is debited | Use the excluded tax amount with the payment account conversion described in this rule. | Full cancellation exchanges debit and credit in each currency under E-ACC-PRICE-TAX-481. |

**Evidence** [tax_withholding_entry.py L1252–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1252-L1254) `PaymentTaxWithholding.get_tax_row_conversion_rate`; [tax_withholding_entry.py L1256–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1256-L1257) `PaymentTaxWithholding.calculate_taxes_and_totals`; [payment_entry.py L1836–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1836-L1847) `PaymentEntry.add_tax_gl_entries`; [payment_entry.py L1868–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1868-L1893) `PaymentEntry.add_tax_gl_entries`; [payment_entry.py L1919–1923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1919-L1923) `PaymentEntry.get_party_account_for_taxes`

**Tests cited** `TestTaxWithholdingCategory.test_tcs_on_allocated_advance_payments`, `TestTaxWithholdingCategory.test_tds_deduction_for_po_via_payment_entry`, `TestTaxWithholdingCategory.test_tds_deductions_with_payment_entries`

---

<a id="e-acc-price-tax-478"></a>

### E-ACC-PRICE-TAX-478 · Journal currency recalculation

`calculation` · trigger `validate (Journal Entry, through JournalTaxWithholding.on_validate)` · applies to Journal Entry, Tax Withholding Entry · confidence high

Company amounts are recomputed unless this is a multi-currency `Exchange Gain Or Loss` voucher. Ledger mapping skips lines with neither debit nor credit except for that voucher type. After withholding changes the journal, round each account debit and credit at its own precision and convert each to company currency, rounding again at the corresponding company field precision. For posting, default transaction currency to company currency at rate 1. A multi-currency journal instead uses the first foreign account currency and its rate if present. For a matching transaction and account currency use the rounded account amount on each side, otherwise divide the rounded company amount by the transaction rate.

**Conditions**

- Company amounts are recomputed unless this is a multi-currency `Exchange Gain Or Loss` voucher. Ledger mapping skips lines with neither debit nor credit except for that voucher type.

**Steps**

1. After withholding changes the journal, round each account debit and credit at its own precision and convert each to company currency, rounding again at the corresponding company field precision.
2. For posting, default transaction currency to company currency at rate 1.
3. A multi-currency journal instead uses the first foreign account currency and its rate if present.
4. For a matching transaction and account currency use the rounded account amount on each side, otherwise divide the rounded company amount by the transaction rate.

**Formula**

Company amount = round(rounded account amount × `exchange_rate`, company side precision).

**Evidence** [tax_withholding_entry.py L1512–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1512-L1515) `JournalTaxWithholding._recalculate_totals`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`

**Tests cited** `TestTaxWithholdingCategory.test_tds_on_journal_entry_for_supplier`, `TestTaxWithholdingCategory.test_tcs_on_journal_entry_for_customer`, `TestTaxWithholdingCategory.test_journal_entry_negative_amount_debit_note`

---

<a id="e-acc-price-tax-479"></a>

### E-ACC-PRICE-TAX-479 · Normalize signed ledger sides

`calculation` · trigger `on_submit (ledger map processing)` · applies to Journal Entry, Payment Entry, Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

The ledger map is nonempty. Netting additionally requires `post_net_value` and two nonzero sides after sign correction. After optional merging, normalize company, account and transaction pairs independently. First turn equal negative sides into their positive magnitudes. If debit is still negative, subtract it from credit and clear debit. Then if credit is negative, subtract it from debit and clear credit. On rows requesting net posting with both sides nonzero, retain only the excess on the larger side and clear both for a tie. Otherwise keep the corrected pair.

**Conditions**

- The ledger map is nonempty. Netting additionally requires `post_net_value` and two nonzero sides after sign correction.

**Steps**

1. After optional merging, normalize company, account and transaction pairs independently.
2. First turn equal negative sides into their positive magnitudes.
3. If debit is still negative, subtract it from credit and clear debit.
4. Then if credit is negative, subtract it from debit and clear credit.
5. On rows requesting net posting with both sides nonzero, retain only the excess on the larger side and clear both for a tie.
6. Otherwise keep the corrected pair.

**Formula**

Net debit = max(debit − credit, 0) and net credit = max(credit − debit, 0) when netting applies.

**Evidence** [tax_withholding_entry.py L1490–1500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1490-L1500) `JournalTaxWithholding._create_or_update_tds_row`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L205) `process_gl_map`; [general_ledger.py L401–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L440) `toggle_debit_credit_if_negative`

**Tests cited** `TestTaxWithholdingCategory.test_journal_entry_negative_amount_debit_note`

---

<a id="e-acc-price-tax-480"></a>

### E-ACC-PRICE-TAX-480 · Select the reversal batch

`state` · trigger `on_cancel` · applies to Journal Entry, Payment Entry, Purchase Invoice, Sales Invoice, Tax Withholding Entry · confidence high

Invoice cancellation requests reversal by voucher identity. Payments and journals pass their ledger batch through the cancellation path. Without a supplied batch, the reversal routine selects uncancelled entries for that voucher under update locks. If there are entries, it requests payment ledger cancellation with the supplied adjustment, outstanding and partial cancellation choices, then checks accounting period, freeze and closing restrictions. Empty selection produces no reversal.

**Conditions**

- The voucher is cancelled. Invoice cancellation calls ledger processing when voucher entries exist. The reversal routine may receive a prepared map.

**Steps**

1. Invoice cancellation requests reversal by voucher identity.
2. Payments and journals pass their ledger batch through the cancellation path.
3. Without a supplied batch, the reversal routine selects uncancelled entries for that voucher under update locks.
4. If there are entries, it requests payment ledger cancellation with the supplied adjustment, outstanding and partial cancellation choices, then checks accounting period, freeze and closing restrictions.
5. Empty selection produces no reversal.

**Porting notes**

- The lock on voucher lookup is absent when a prepared map is supplied.

**Evidence** [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`; [sales_invoice.py L759–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L759-L759) `SalesInvoice.on_cancel`; [sales_invoice.py L1992–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1992-L1993) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L2127–2127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2127-L2127) `PurchaseInvoice.on_cancel`; [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [payment_entry.py L381–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L381-L384) `PaymentEntry.on_cancel`; [payment_entry.py L1532–1540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1540) `PaymentEntry.make_gl_entries`; [journal_entry.py L333–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L334) `JournalEntry.on_cancel`; [journal_entry.py L1265–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1274) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L728–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L775) `make_reverse_gl_entries`

**Tests cited** `TestTaxWithholdingCategory.test_tds_payment_entry_cancellation`, `TestTaxWithholdingCategory.test_tds_purchase_invoice_cancellation`

---
