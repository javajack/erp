---
title: "E-ACC-PRICE-TAX: rules 121 to 240"
description: "Rule catalogue for Pricing rules, promotions, tax rules, tax templates and tax withholding, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Pricing rules, promotions, tax rules, tax templates and tax withholding](/kb/accounting/e-acc-price-tax/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-price-tax-121"></a>

### E-ACC-PRICE-TAX-121 · Tax Withholding Entry fields from `taxable_amount`

`data-model` · trigger `validate` · applies to Tax Withholding Entry · confidence high

The following field definitions apply to Tax Withholding Entry. The Currency field `taxable_amount` uses `Company:company:default_currency`. The Link field `lower_deduction_certificate` uses `Lower Deduction Certificate` and is read-only. The Select field `status` offers blank, `Settled`, `Under Withheld`, `Over Withheld`, `Duplicate`, `Cancelled` and is read-only. The Link field `currency` uses `Currency` and is read-only. The Float field `conversion_rate` is read-only and specifies precision `9`.

**Evidence** [tax_withholding_entry.py L19–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L19-L52) `<module>`; [tax_withholding_entry.json L82–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L82-L145) `<module>`

---

<a id="e-acc-price-tax-122"></a>

### E-ACC-PRICE-TAX-122 · Tax Withholding Entry fields from `withholding_doctype`

`data-model` · trigger `validate` · applies to Tax Withholding Entry · confidence high

The following field definitions apply to Tax Withholding Entry. The Link field `withholding_doctype` uses `DocType`. The Dynamic Link field `withholding_name` uses `withholding_doctype`. The Link field `taxable_doctype` uses `DocType`. The Dynamic Link field `taxable_name` uses `taxable_doctype`. The Date field `taxable_date` is read-only.

**Evidence** [tax_withholding_entry.py L19–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L19-L52) `<module>`; [tax_withholding_entry.json L146–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L146-L176) `<module>`

---

<a id="e-acc-price-tax-123"></a>

### E-ACC-PRICE-TAX-123 · Tax Withholding Entry fields from `withholding_date`

`data-model` · trigger `validate` · applies to Tax Withholding Entry · confidence high

The following field definitions apply to Tax Withholding Entry. The Date field `withholding_date` is read-only. The Select field `under_withheld_reason` offers blank, `Threshold Exemption`, `Lower Deduction Certificate` and is read-only. The Currency field `withholding_amount` uses `Company:company:default_currency` and is read-only. The Link field `tax_withholding_group` uses `Tax Withholding Group` and is read-only. The Link field `company` uses `Company`.

**Evidence** [tax_withholding_entry.py L19–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L19-L52) `<module>`; [tax_withholding_entry.json L177–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L177-L213) `<module>`

---

<a id="e-acc-price-tax-124"></a>

### E-ACC-PRICE-TAX-124 · Tax Withholding Entry fields from `created_by_migration`

`data-model` · trigger `validate` · applies to Tax Withholding Entry · confidence high

The following field definitions apply to Tax Withholding Entry. The Check field `created_by_migration` is read-only, is hidden, and defaults to `0`.

**Evidence** [tax_withholding_entry.py L19–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L19-L52) `<module>`; [tax_withholding_entry.json L214–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L214-L221) `<module>`

---

<a id="e-acc-price-tax-125"></a>

### E-ACC-PRICE-TAX-125 · Tax Withholding Group lifecycle

`data-model` · trigger `validate` · applies to Tax Withholding Group · confidence high

Tax Withholding Group is an independent document, renameable. Its definition has no submission lifecycle of its own. The declared name comes from `group_name`.

**Evidence** [tax_withholding_group.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_group/tax_withholding_group.py#L8-L18) `<module>`; [tax_withholding_group.json L1–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_group/tax_withholding_group.json#L1-L74) `<module>`

---

<a id="e-acc-price-tax-126"></a>

### E-ACC-PRICE-TAX-126 · Tax Withholding Group role grants

`permission` · trigger `called-by:has_permission` · applies to Tax Withholding Group · confidence high

The Tax Withholding Group definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager. The following roles have select access under this definition — Accounts Manager, Accounts User, Purchase Manager, Purchase Master Manager, Sales Master Manager, Sales User.

**Conditions**

- The access check uses the standard permissions for Tax Withholding Group.

**Evidence** [tax_withholding_group.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_group/tax_withholding_group.py#L8-L18) `<module>`; [tax_withholding_group.json L32–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_group/tax_withholding_group.json#L32-L74) `<module>`

---

<a id="e-acc-price-tax-127"></a>

### E-ACC-PRICE-TAX-127 · Tax Withholding Group fields from `group_name`

`data-model` · trigger `validate` · applies to Tax Withholding Group · confidence high

The following field definitions apply to Tax Withholding Group. The Data field `group_name` is required and must be unique.

**Evidence** [tax_withholding_group.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_group/tax_withholding_group.py#L8-L18) `<module>`; [tax_withholding_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_group/tax_withholding_group.json#L13-L20) `<module>`

---

<a id="e-acc-price-tax-128"></a>

### E-ACC-PRICE-TAX-128 · Tax Withholding Rate lifecycle

`data-model` · trigger `validate` · applies to Tax Withholding Rate · confidence high

Tax Withholding Rate is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [tax_withholding_rate.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_rate/tax_withholding_rate.py#L8-L26) `<module>`; [tax_withholding_rate.json L1–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_rate/tax_withholding_rate.json#L1-L82) `<module>`

---

<a id="e-acc-price-tax-129"></a>

### E-ACC-PRICE-TAX-129 · Tax Withholding Rate fields from `tax_withholding_rate`

`data-model` · trigger `validate` · applies to Tax Withholding Rate · confidence high

The following field definitions apply to Tax Withholding Rate. The Float field `tax_withholding_rate` is required. The Float field `single_threshold` is optional. The Float field `cumulative_threshold` is optional. The Date field `from_date` is required. The Date field `to_date` is required.

**Evidence** [tax_withholding_rate.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_rate/tax_withholding_rate.py#L8-L26) `<module>`; [tax_withholding_rate.json L17–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_rate/tax_withholding_rate.json#L17-L58) `<module>`

---

<a id="e-acc-price-tax-130"></a>

### E-ACC-PRICE-TAX-130 · Tax Withholding Rate fields from `tax_withholding_group`

`data-model` · trigger `validate` · applies to Tax Withholding Rate · confidence high

The following field definitions apply to Tax Withholding Rate. The Link field `tax_withholding_group` uses `Tax Withholding Group`.

**Evidence** [tax_withholding_rate.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_rate/tax_withholding_rate.py#L8-L26) `<module>`; [tax_withholding_rate.json L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_rate/tax_withholding_rate.json#L59-L65) `<module>`

---

<a id="e-acc-price-tax-131"></a>

### E-ACC-PRICE-TAX-131 · Coupon identity

`naming` · trigger `autoname` · applies to Coupon Code · confidence high

A new coupon receives a name. Trim the coupon name (`coupon_name`) and use it as the document key. Preserve a supplied redemption code. For a promotional coupon without one, remove digits and whitespace, take the first eight remaining characters and uppercase them, retaining punctuation.

**Conditions**

- A new coupon is being named.

**Steps**

1. Trim the coupon name (`coupon_name`) and use it as the document key.
2. Preserve a supplied redemption code.
3. For a promotional coupon without one, remove digits and whitespace, take the first eight remaining characters and uppercase them, retaining punctuation.

**Evidence** [coupon_code.py L34–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L34-L41) `CouponCode.autoname`

---

<a id="e-acc-price-tax-132"></a>

### E-ACC-PRICE-TAX-132 · Promotional collisions

`naming` · trigger `autoname` · applies to Coupon Code · confidence high

The coupon is promotional and lacks a supplied code. Try the uppercase prefix alone. As long as the candidate is empty or already stored as a coupon code, append a fresh uppercase six-character hash to the original prefix and check again.

**Conditions**

- The coupon is promotional and lacks a supplied code.

**Porting notes**

- The existence check and insertion are separate. Preserve the unique constraint under concurrent creation.

**Evidence** [coupon_code.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L38-L45) `CouponCode.autoname`

**Tests cited** `TestCouponCode.test_generated_coupon_codes_do_not_collide`

---

<a id="e-acc-price-tax-133"></a>

### E-ACC-PRICE-TAX-133 · Gift card generation

`naming` · trigger `autoname` · applies to Coupon Code · confidence high

A Gift Card lacks a supplied code. Use the first ten characters of a generated hash in uppercase for the gift card. This branch makes no collision retry.

**Conditions**

- A Gift Card lacks a supplied code.

**Edge cases**

- A generated or supplied value that collides with an existing code is not regenerated here; the `coupon_code` field is declared unique, so the insert is left to fail on that constraint.

**Evidence** [coupon_code.py L38–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L38-L39) `CouponCode.autoname`; [coupon_code.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L46-L47) `CouponCode.autoname`; [coupon_code.json L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L59-L65) `<module>`

---

<a id="e-acc-price-tax-134"></a>

### E-ACC-PRICE-TAX-134 · Coupon validity window

`validation` · trigger `validate` · applies to Coupon Code · confidence high

Both validity dates are present. Before checking the linked rule, compare the end date (`valid_upto`) with the start date (`valid_from`). Equal dates and incomplete windows pass. An earlier end date prevents saving and identifies the reversed dates.

**Conditions**

- Both validity dates are present.

**Refused when**

- An earlier end date prevents saving and identifies the reversed dates.

**Evidence** [coupon_code.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L49-L51) `CouponCode.validate`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

**Tests cited** `TestCouponCode.test_cannot_save_coupon_with_reversed_validity_dates`

---

<a id="e-acc-price-tax-135"></a>

### E-ACC-PRICE-TAX-135 · Gift card ownership

`validation` · trigger `validate` · applies to Coupon Code · confidence high

The coupon type is Gift Card. After the rule check, force the use limit to one and require a customer. Promotional coupons skip both changes.

**Conditions**

- The coupon type is Gift Card.

**Refused when**

- A gift card without a customer is refused with a request to choose one.

**Evidence** [coupon_code.py L51–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L51-L56) `CouponCode.validate`

---

<a id="e-acc-price-tax-136"></a>

### E-ACC-PRICE-TAX-136 · Disabled coupon rule

`validation` · trigger `validate` · applies to Coupon Code · confidence high

A rule is linked, the external platform flag is off and either that flag or the rule link changed. Check the stored disable flag of the linked pricing rule. An unchanged link and flag allow edits even after that rule becomes disabled. External coupons skip this lookup.

**Conditions**

- A rule is linked, the external platform flag is off and either that flag or the rule link changed.

**Steps**

1. Check the stored disable flag of the linked pricing rule.
2. An unchanged link and flag allow edits even after that rule becomes disabled.
3. External coupons skip this lookup.

**Refused when**

- Reject a disabled selection and identify the unavailable rule.

**Evidence** [coupon_code.py L58–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L58-L69) `CouponCode.validate_pricing_rule`

**Tests cited** `TestCouponCode.test_disabled_pricing_rule_validation`

---

<a id="e-acc-price-tax-137"></a>

### E-ACC-PRICE-TAX-137 · Coupon rule picker

`integration` · trigger `client` · applies to Coupon Code · confidence high

The coupon form is set up or refreshed. Offer only enabled rules marked `coupon_code_based`. On refresh with a linked rule, expose a shortcut to its form. Omit that shortcut without a link.

**Conditions**

- The coupon form is set up or refreshed.

**Steps**

1. Offer only enabled rules marked `coupon_code_based`.
2. On refresh with a linked rule, expose a shortcut to its form.
3. Omit that shortcut without a link.

**Evidence** [coupon_code.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.js#L4-L21) `<module>`

---

<a id="e-acc-price-tax-138"></a>

### E-ACC-PRICE-TAX-138 · Company-qualified template name

`naming` · trigger `autoname` · applies to Item Tax Template, Purchase Taxes and Charges Template · confidence high

Both company and title are present. For item and purchase templates append a space, hyphen, space and cached company abbreviation to the title. Leave naming alone when either input is absent.

**Conditions**

- Both company and title are present.

**Evidence** [item_tax_template.py L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L39-L42) `ItemTaxTemplate.autoname`; [purchase_taxes_and_charges_template.py L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L39-L42) `PurchaseTaxesandChargesTemplate.autoname`

---

<a id="e-acc-price-tax-139"></a>

### E-ACC-PRICE-TAX-139 · Excluded item tax rate

`defaulting` · trigger `validate` · applies to Item Tax Template · confidence high

A tax row has `not_applicable` set. Before checking tax accounts, replace each excluded row’s rate with zero. Preserve rates on other rows and keep the exclusion marker.

**Conditions**

- A tax row has `not_applicable` set.

**Evidence** [item_tax_template.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L29-L31) `ItemTaxTemplate.validate`; [item_tax_template.py L33–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L33-L37) `ItemTaxTemplate.set_zero_rate_for_not_applicable_tax`

**Tests cited** `TestItemTaxTemplate.test_actual_charge_breakup_with_not_applicable_item`

---

<a id="e-acc-price-tax-140"></a>

### E-ACC-PRICE-TAX-140 · Tax account company

`validation` · trigger `validate` · applies to Item Tax Template · confidence high

A row names a tax account. Read cached account type, company and group status for each populated link. Compare the account company with the template company. Rows without links bypass this loop check. Reject a company mismatch and identify the row and required company.

**Conditions**

- A row names a tax account.

**Steps**

1. Read cached account type, company and group status for each populated link.
2. Compare the account company with the template company.
3. Rows without links bypass this loop check.

**Refused when**

- Reject a company mismatch and identify the row and required company.

**Evidence** [item_tax_template.py L44–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L44-L58) `ItemTaxTemplate.validate_tax_accounts`

---

<a id="e-acc-price-tax-141"></a>

### E-ACC-PRICE-TAX-141 · Tax account leaf

`validation` · trigger `validate` · applies to Item Tax Template · confidence high

A tax account is selected and its company has passed validation. Only ledger accounts can be used as item taxes. A group flag on the cached account blocks the row.

**Conditions**

- A tax account is selected and its company has passed validation.

**Refused when**

- A group selection stops saving and identifies the offending row and account.

**Evidence** [item_tax_template.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L47-L51) `ItemTaxTemplate.validate_tax_accounts`; [item_tax_template.py L60–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L60-L65) `ItemTaxTemplate.validate_tax_accounts`

**Tests cited** `TestItemTaxTemplate.test_group_account_throws`

---

<a id="e-acc-price-tax-142"></a>

### E-ACC-PRICE-TAX-142 · Allowed tax classifications

`validation` · trigger `validate` · applies to Item Tax Template · confidence high

The selected account passed company and group checks. Accept Tax, Chargeable, Income Account, Expense Account and Expenses Included In Valuation as account types for item taxes. Other classifications fail.

**Conditions**

- The selected account passed company and group checks.

**Refused when**

- Report the row and require a tax, income, expense or chargeable account for any other type.

**Evidence** [item_tax_template.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L47-L51) `ItemTaxTemplate.validate_tax_accounts`; [item_tax_template.py L67–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L67-L78) `ItemTaxTemplate.validate_tax_accounts`

---

<a id="e-acc-price-tax-143"></a>

### E-ACC-PRICE-TAX-143 · Unique tax head

`validation` · trigger `validate` · applies to Item Tax Template · confidence high

A populated account passed the type check. Track accepted account links across all item tax rows. Rates do not distinguish entries for this comparison. A repeated account stops validation and the duplicate is named.

**Conditions**

- A populated account passed the type check.

**Refused when**

- A repeated account stops validation and the duplicate is named.

**Evidence** [item_tax_template.py L44–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L44-L48) `ItemTaxTemplate.validate_tax_accounts`; [item_tax_template.py L79–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L79-L83) `ItemTaxTemplate.validate_tax_accounts`

---

<a id="e-acc-price-tax-144"></a>

### E-ACC-PRICE-TAX-144 · Item tax choices

`integration` · trigger `client` · applies to Item Tax Template · confidence high

The form initializes or the company changes. Restrict account choices to non-group accounts of the selected company. Limit classifications to Tax, Chargeable, Income Account, Expense Account and Expenses Included In Valuation.

**Conditions**

- The form initializes or the company changes.

**Evidence** [item_tax_template.js L4–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.js#L4-L49) `<module>`

---

<a id="e-acc-price-tax-145"></a>

### E-ACC-PRICE-TAX-145 · Exclude tax interactively

`defaulting` · trigger `client` · applies to Item Tax Template · confidence high

The detail exclusion flag changes to true. Set that detail’s tax rate to zero immediately. Clearing the flag does not restore the old rate.

**Conditions**

- The detail exclusion flag changes to true.

**Evidence** [item_tax_template.js L51–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.js#L51-L58) `<module>`

---

<a id="e-acc-price-tax-146"></a>

### E-ACC-PRICE-TAX-146 · Point link visibility

`integration` · trigger `called-by:linked-with` · applies to Loyalty Point Entry · confidence high

Loyalty Point Entry sets the `exclude_from_linked_with` flag. The module supplies this flag to exclude the type from linked-document discovery.

**Conditions**

- The framework loads the linked-document metadata.

**Evidence** [loyalty_point_entry.py L9–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L9-L12) `<module>`; [linked_with.py L979–995](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L979-L995) `<module>`

---

<a id="e-acc-price-tax-147"></a>

### E-ACC-PRICE-TAX-147 · Point lots available by expiry

`integration` · trigger `called-by:SalesInvoice.apply_loyalty_points on submit of a redeeming invoice` · applies to Loyalty Point Entry · confidence high

Customer, program and company match, points are positive and expiry is on or after the cutoff. Default the cutoff to today. Return entry key, points, expiry, tier and invoice type and reference in ascending expiry order. This query does not restrict posting date or subtract redemptions.

**Conditions**

- Customer, program and company match, points are positive and expiry is on or after the cutoff.

**Steps**

1. Default the cutoff to today.
2. Return entry key, points, expiry, tier and invoice type and reference in ascending expiry order.
3. This query does not restrict posting date or subtract redemptions.

**Evidence** [loyalty_point_entry.py L38–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L38-L52) `get_loyalty_point_entries`

**Tests cited** `TestLoyaltyPointEntry.test_redeem_loyalty_points`, `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`

---

<a id="e-acc-price-tax-148"></a>

### E-ACC-PRICE-TAX-148 · Point usage per lot

`calculation` · trigger `called-by:SalesInvoice.apply_loyalty_points on submit of a redeeming invoice` · applies to Loyalty Point Entry · confidence high

Only negative entries for the same customer, program and company qualify. Group spent points by their source entry (`redeem_against`). Return the signed sum per key without an expiry or posting date limit.

**Conditions**

- Only negative entries for the same customer, program and company qualify.

**Formula**

Usage per source = sum of negative `loyalty_points`.

**Evidence** [loyalty_point_entry.py L55–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L55-L66) `get_redemption_details`

**Tests cited** `TestLoyaltyPointEntry.test_redeem_loyalty_points`, `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`

---

<a id="e-acc-price-tax-149"></a>

### E-ACC-PRICE-TAX-149 · Entry tier floor

`validation` · trigger `validate` · applies to Loyalty Program · confidence high

At least one collection row exists. Sort tiers by numeric minimum spending. The first minimum must equal zero. The check alone permits an empty list.

**Conditions**

- At least one collection row exists.

**Steps**

1. Sort tiers by numeric minimum spending.
2. The first minimum must equal zero.
3. The check alone permits an empty list.

**Refused when**

- If the lowest amount is positive or negative, require a zero entry threshold so new members qualify.

**Evidence** [loyalty_program.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L40-L41) `LoyaltyProgram.validate`; [loyalty_program.py L43–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L43-L50) `LoyaltyProgram.validate_lowest_tier`

---

<a id="e-acc-price-tax-150"></a>

### E-ACC-PRICE-TAX-150 · Point balance on a date

`calculation` · trigger `called-by:get_loyalty_program_details_with_points, payment-request point check for web-shop orders, portal order page` · applies to Loyalty Program · confidence high

Customer and program match and posting is no later than the cutoff, which defaults to today. Restrict company only if supplied and require expiry on or after cutoff unless `include_expired_entry` is true. Sum points and purchase amounts independently by customer across the eligible entries. Return the first aggregate or zeros for both fields when none qualify. Including expired entries keeps the posting cutoff. The purchase amount total also includes redemption entries, because an invoice that redeems points stores its grand total as `purchase_amount` on every redemption entry it creates; the spending figure used for tier selection is therefore raised by redeeming.

**Conditions**

- Customer and program match and posting is no later than the cutoff, which defaults to today.
- Restrict company only if supplied and require expiry on or after cutoff unless `include_expired_entry` is true.

**Steps**

1. Sum points and purchase amounts independently by customer across the eligible entries.
2. Return the first aggregate or zeros for both fields when none qualify.
3. Including expired entries keeps the posting cutoff.

**Edge cases**

- An invoice that draws points from several lots writes one redemption entry per lot, so its `grand_total` is added to `total_spent` once per lot (besides the earning entry, if any).
- Entries dated after the cutoff, including later redemptions, are ignored, so a back-dated lookup does not see points already spent after that date.

**Formula**

Balance = sum of signed points. Spending = sum of purchase amounts.

**Evidence** [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`; [sales_invoice.py L2780–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2780-L2801) `SalesInvoice.apply_loyalty_points`; [payment_request.py L962–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L962-L970) `<module>`; [order.py L55–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L55-L61) `<module>`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_for_dashboard`, `TestLoyaltyProgram.test_tier_selection`, `TestLoyaltyProgram.test_points_never_expire_when_expiry_duration_is_zero`

---

<a id="e-acc-price-tax-151"></a>

### E-ACC-PRICE-TAX-151 · Balance lookup permission

`permission` · trigger `api:erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details_with_points` · applies to Loyalty Program · confidence high

The caller requests program details with points. Require customer access before retrieving program information. Load the program using the original argument, then merge the date, company and expiry-filtered totals. The silent choice goes only to the details lookup.

**Conditions**

- The caller requests program details with points.

**Steps**

1. Require customer access before retrieving program information.
2. Load the program using the original argument, then merge the date, company and expiry-filtered totals.
3. The silent choice goes only to the details lookup.

**Refused when**

- Missing customer permission denies the lookup.

**Edge cases**

- [E-ACC-PRICE-TAX-497](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-497) describes the separate load when the caller omits the program.

**Evidence** [loyalty_program.py L89–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L89-L106) `get_loyalty_program_details_with_points`

**Tests cited** `TestLoyaltyProgram.test_tier_selection`

---

<a id="e-acc-price-tax-152"></a>

### E-ACC-PRICE-TAX-152 · Tier for current purchase

`calculation` · trigger `api:erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details_with_points` · applies to Loyalty Program · confidence high

The program and spending totals have been loaded. The loyalty program adds the current transaction amount to recorded spending to determine the qualifying spend. Sort collection rows by increasing minimum spend. Choose the first unconditionally, then replace tier name and collection factor at each reached threshold. Stop at the first higher threshold. With no rows neither field is assigned here.

**Conditions**

- The program and spending totals have been loaded.

**Steps**

1. The loyalty program adds the current transaction amount to recorded spending to determine the qualifying spend.
2. Sort collection rows by increasing minimum spend.
3. Choose the first unconditionally, then replace tier name and collection factor at each reached threshold.
4. Stop at the first higher threshold.
5. With no rows neither field is assigned here.

**Formula**

Qualifying spend = `total_spent` + `current_transaction_amount` (default zero).

**Evidence** [loyalty_program.py L97–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L97-L98) `get_loyalty_program_details_with_points`; [loyalty_program.py L108–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L108-L119) `get_loyalty_program_details_with_points`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_earned_multiple_tier`, `TestLoyaltyProgram.test_tier_selection`

---

<a id="e-acc-price-tax-153"></a>

### E-ACC-PRICE-TAX-153 · Program lookup and enrollment

`permission` · trigger `api:erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details` · applies to Loyalty Program · confidence high

The caller provides a customer. Enrollment is consulted only if the program is absent. Check access to the customer even when a program is supplied. If the caller omitted the program, read the customer’s program. If none exists and `silent` is true, return a null value under the plural key `loyalty_programs`.

**Conditions**

- The caller provides a customer. Enrollment is consulted only if the program is absent.

**Steps**

1. Check access to the customer even when a program is supplied.
2. If the caller omitted the program, read the customer’s program.
3. If none exists and `silent` is true, return a null value under the plural key `loyalty_programs`.

**Refused when**

- Deny callers without customer permission.
- If no program is found and silent mode is off, report that the customer has no enrollment.

**Evidence** [loyalty_program.py L122–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L122-L143) `get_loyalty_program_details`

---

<a id="e-acc-price-tax-154"></a>

### E-ACC-PRICE-TAX-154 · Program details response

`defaulting` · trigger `api:erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details` · applies to Loyalty Program · confidence high

A program has been supplied or resolved. If company is missing, resolve the default company or take the first listed company. The response still loads by program name alone and includes its name under `loyalty_program` plus all document data. Expiry arguments do not filter this response. When no program is passed, the customer's `loyalty_program` is used; if the customer has none, the call is refused unless `silent` is set, in which case it returns only an empty `loyalty_programs` value (see [E-ACC-PRICE-TAX-153](/kb/rules/e-acc-price-tax-2/#e-acc-price-tax-153) for the access check).

**Conditions**

- A program has been supplied or resolved.

**Steps**

1. If company is missing, resolve the default company or take the first listed company.
2. The response still loads by program name alone and includes its name under `loyalty_program` plus all document data.
3. Expiry arguments do not filter this response.

**Refused when**

- Without a passed or enrolled program and with `silent` off, the call is refused because the customer is not enrolled.

**Evidence** [loyalty_program.py L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L123-L130) `get_loyalty_program_details`; [loyalty_program.py L145–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L145-L151) `get_loyalty_program_details`; [loyalty_program.py L137–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L137-L143) `get_loyalty_program_details`

---

<a id="e-acc-price-tax-155"></a>

### E-ACC-PRICE-TAX-155 · Conversion lookup access

`permission` · trigger `api:erpnext.accounts.doctype.loyalty_program.loyalty_program.get_redeemption_factor` · applies to Loyalty Program · confidence high

A redemption factor is requested, optionally for a customer. Allow permission on either Sales Invoice or POS Invoice. If a customer is supplied, additionally require access to that customer even with an explicit program.

**Conditions**

- A redemption factor is requested, optionally for a customer.

**Refused when**

- If neither invoice permission holds, deny the request.
- A supplied customer the caller cannot access also causes a permission failure.

**Evidence** [loyalty_program.py L154–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L154-L162) `get_redeemption_factor`

---

<a id="e-acc-price-tax-156"></a>

### E-ACC-PRICE-TAX-156 · Redemption factor source

`defaulting` · trigger `api:erpnext.accounts.doctype.loyalty_program.loyalty_program.get_redeemption_factor` · applies to Loyalty Program · confidence high

Invoice and optional customer access checks passed. Prefer the supplied program and otherwise use the customer's enrollment. Read its conversion factor without a tier lookup.

**Conditions**

- Invoice and optional customer access checks passed.

**Refused when**

- When neither path yields a program, report missing enrollment.
- The call is refused as not permitted when the user holds neither Sales Invoice nor POS Invoice permission.

**Evidence** [loyalty_program.py L163–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L163-L170) `get_redeemption_factor`; [loyalty_program.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L157-L158) `get_redeemption_factor`

---

<a id="e-acc-price-tax-157"></a>

### E-ACC-PRICE-TAX-157 · Redemption context

`validation` · trigger `validate of Sales Invoice and POS Invoice; web-shop payment request on a Sales Order` · applies to Loyalty Program · confidence high

A reference document is being checked. Company comparison requires a resolved program. Use the Sales Invoice posting date or today for every other document. Prefer the document program over customer enrollment. Compare its company even for zero points. Without a program skip the company check. The callers add their own guards: a Sales Invoice calls this only when `redeem_loyalty_points` and `loyalty_points` are set and it is not consolidated; the web-shop route accepts only a Sales Order whose `order_type` is Shopping Cart and requires write permission on it, then reports the customer as not enrolled if no amount comes back.

**Conditions**

- A reference document is being checked. Company comparison requires a resolved program.

**Steps**

1. Use the Sales Invoice posting date or today for every other document.
2. Prefer the document program over customer enrollment.
3. Compare its company even for zero points.
4. Without a program skip the company check.

**Refused when**

- A different program company blocks redemption as invalid for this company.
- The web-shop route refuses a Sales Order that is not a Shopping Cart order.
- The web-shop route refuses when the validation returns no amount, saying the customer is not enrolled.

**Edge cases**

- A POS Invoice and a Sales Order are checked against the balance as of today, not as of their own dates.

**Evidence** [loyalty_program.py L173–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L173-L187) `validate_loyalty_points`; [loyalty_program.py L222–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L222-L225) `get_loyalty_program`; [sales_invoice.py L445–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L445-L446) `SalesInvoice.validate`; [payment_request.py L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L946-L959) `<module>`

---

<a id="e-acc-price-tax-158"></a>

### E-ACC-PRICE-TAX-158 · Redemption sign

`validation` · trigger `validate of Sales Invoice and POS Invoice; web-shop payment request on a Sales Order (guards in E-ACC-PRICE-TAX-157)` · applies to Loyalty Program · confidence high

A program and nonzero redemption request exist. Check the sign before reading loyalty balances. Zero or an absent program bypasses the redemption block. Negative requests are refused with a requirement for positive points. When no program can be resolved, a nonzero request is neither checked nor refused, and no field of the document is rewritten by this routine.

**Conditions**

- A program and nonzero redemption request exist.

**Refused when**

- Negative requests are refused with a requirement for positive points.

**Evidence** [loyalty_program.py L189–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L189-L191) `validate_loyalty_points`; [loyalty_program.py L222–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L222-L225) `get_loyalty_program`

---

<a id="e-acc-price-tax-159"></a>

### E-ACC-PRICE-TAX-159 · Available points ceiling

`validation` · trigger `validate of Sales Invoice and POS Invoice; web-shop payment request on a Sales Order (guards in E-ACC-PRICE-TAX-157)` · applies to Loyalty Program · confidence high

A program exists and requested points are positive. Look up balances for the reference customer, program, effective date and company. Permit redemption up to and including available points. The balance counts only entries posted on or before the effective date and not expired on it, so redemptions posted later than a back-dated document are not subtracted.

**Conditions**

- A program exists and requested points are positive.

**Refused when**

- A request above the balance fails for insufficient points.

**Edge cases**

- A back-dated redemption can pass this check even though later documents have already spent the same points.

**Evidence** [loyalty_program.py L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L189-L189) `validate_loyalty_points`; [loyalty_program.py L193–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L193-L198) `validate_loyalty_points`; [loyalty_program.py L67–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L67-L81) `get_loyalty_details`

**Tests cited** `TestLoyaltyPointEntry.test_redeem_loyalty_points`

---

<a id="e-acc-price-tax-160"></a>

### E-ACC-PRICE-TAX-160 · Value ceiling

`calculation` · trigger `validate of Sales Invoice and POS Invoice; web-shop payment request on a Sales Order (guards in E-ACC-PRICE-TAX-157)` · applies to Loyalty Program · confidence high

A redemption has passed the points checks. Multiply requested points by the cached program conversion factor and coerce to float without explicit precision. Use grand total when rounding is disabled and rounded total otherwise. Equality passes. Refuse a redemption worth more than the chosen document total and explain the amount limit.

**Conditions**

- A redemption has passed the points checks.

**Steps**

1. Multiply requested points by the cached program conversion factor and coerce to float without explicit precision.
2. Use grand total when rounding is disabled and rounded total otherwise.
3. Equality passes.

**Settings**

- A document with a `disable_rounded_total` field uses that field; a document type without it uses Global Defaults `disable_rounded_total`.

**Refused when**

- Refuse a redemption worth more than the chosen document total and explain the amount limit.

**Formula**

Redemption value = `points_to_redeem` × `conversion_factor`.

**Evidence** [loyalty_program.py L200–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L200-L204) `validate_loyalty_points`; [loyalty_program.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L228-L230) `get_loyalty_amount`; [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `<module>`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`

---

<a id="e-acc-price-tax-161"></a>

### E-ACC-PRICE-TAX-161 · Redemption output

`defaulting` · trigger `validate of Sales Invoice and POS Invoice; web-shop payment request on a Sales Order (guards in E-ACC-PRICE-TAX-157)` · applies to Loyalty Program · confidence high

The program and nonzero request passed all checks. Write the loyalty amount. Set points only if the existing value is falsy and differs. On Sales Invoice set the program and fill only missing redemption account and cost center from program expense account and cost center. Sales Order returns the amount. A POS Invoice receives only the loyalty amount and, if empty, the points from this routine; program, account and cost center are not written for it here. A Sales Order returns the amount after the same two writes.

**Conditions**

- The program and nonzero request passed all checks.

**Steps**

1. Write the loyalty amount.
2. Set points only if the existing value is falsy and differs.
3. On Sales Invoice set the program and fill only missing redemption account and cost center from program expense account and cost center.
4. Sales Order returns the amount.

**Edge cases**

- A nonzero `loyalty_points` already on the document is kept even when it differs from the requested number; the amount is still computed from the requested number.

**Evidence** [loyalty_program.py L206–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L206-L219) `validate_loyalty_points`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`

---

<a id="e-acc-price-tax-162"></a>

### E-ACC-PRICE-TAX-162 · Loyalty company and dimensions

`defaulting` · trigger `client` · applies to Loyalty Program · confidence high

The form loads or its company changes. On load set the company from the user default and filter expense accounts to non-group Expense roots in the form company. Initialize dimension filters and request dimension updates on company changes.

**Conditions**

- The form loads or its company changes.

**Edge cases**

- The load handler sets `company` from the user default without checking the current value, so opening a saved program can overwrite the stored company on the form.

**Evidence** [loyalty_program.js L47–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.js#L47-L60) `<module>`; [loyalty_program.js L70–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.js#L70-L72) `<module>`

---

<a id="e-acc-price-tax-163"></a>

### E-ACC-PRICE-TAX-163 · Single tier form limit

`validation` · trigger `client` · applies to Loyalty Program · confidence high

On refresh the loyalty form allows at most one collection row for a single-tier program. If several rows exist, it interrupts the refresh and recommends a multiple-tier program. Other program types bypass this check.

**Conditions**

- The form refreshes in Single Tier Program mode.

**Refused when**

- When more than one row exists, interrupt refresh and recommend the multiple-tier type.

**Evidence** [loyalty_program.js L62–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.js#L62-L68) `<module>`

---

<a id="e-acc-price-tax-164"></a>

### E-ACC-PRICE-TAX-164 · Price list picker

`integration` · trigger `client` · applies to Pricing Rule, Promotional Scheme · confidence high

The pricing or scheme form initializes. Match price lists on selling, buying and currency simultaneously. In a scheme the filter belongs to the price slab grid.

**Conditions**

- The pricing or scheme form initializes.

**Evidence** [pricing_rule.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L4-L15) `<module>`; [promotional_scheme.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.js#L4-L15) `<module>`

---

<a id="e-acc-price-tax-165"></a>

### E-ACC-PRICE-TAX-165 · Required scope table

`validation` · trigger `client` · applies to Pricing Rule, Promotional Scheme · confidence high

The form refreshes or the application scope changes. Require only the table corresponding to Item Code, Item Group or Brand. Release requirements on the other two. Transaction scope requires none of the three.

**Conditions**

- The form refreshes or the application scope changes.

**Steps**

1. Require only the table corresponding to Item Code, Item Group or Brand.
2. Release requirements on the other two.
3. Transaction scope requires none of the three.

**Evidence** [pricing_rule.js L112–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L112-L130) `<module>`; [promotional_scheme.js L17–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.js#L17-L20) `<module>`; [promotional_scheme.js L55–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.js#L55-L69) `<module>`

---

<a id="e-acc-price-tax-166"></a>

### E-ACC-PRICE-TAX-166 · Party selector by direction

`defaulting` · trigger `client` · applies to Pricing Rule, Promotional Scheme · confidence high

The form refreshes or either direction changes. Start with blank. Selling adds Customer, Customer Group, Territory, Sales Partner and Campaign. Buying adds Supplier and Supplier Group. Clear any selection outside the resulting choices. On a scheme, changing either switch also disables editing of the opposite switch while the changed switch is on.

**Conditions**

- The form refreshes or either direction changes.

**Steps**

1. Start with blank.
2. Selling adds Customer, Customer Group, Territory, Sales Partner and Campaign.
3. Buying adds Supplier and Supplier Group.
4. Clear any selection outside the resulting choices.
5. On a scheme, changing either switch also disables editing of the opposite switch while the changed switch is on.

**Edge cases**

- On the scheme form the opposite switch is disabled only by the change handlers; a refresh of a saved scheme does not apply that disabling.

**Evidence** [pricing_rule.js L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L112-L113) `<module>`; [pricing_rule.js L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L138-L144) `<module>`; [pricing_rule.js L155–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L155-L176) `<module>`; [promotional_scheme.js L17–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.js#L17-L53) `<module>`

---

<a id="e-acc-price-tax-167"></a>

### E-ACC-PRICE-TAX-167 · Scope unit lookup

`integration` · trigger `client` · applies to Pricing Rule · confidence high

When the user searches for a unit on an item, group or brand row, the form sends the application type and the matching scope value to `get_item_uoms`. Each grid obtains the scope value from its current row.

**Conditions**

- The user queries the unit field on an item, group or brand row.

**Evidence** [pricing_rule.js L16–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L16-L25) `<module>`

---

<a id="e-acc-price-tax-168"></a>

### E-ACC-PRICE-TAX-168 · Prefilled trading partner

`defaulting` · trigger `client` · applies to Pricing Rule · confidence high

A local document has no applicability selection and has a customer or supplier. Choose Customer and enable selling when a customer exists, even with both links present. Otherwise choose Supplier and enable buying. Leave existing applicability unchanged.

**Conditions**

- A local document has no applicability selection and has a customer or supplier.

**Steps**

1. Choose Customer and enable selling when a customer exists, even with both links present.
2. Otherwise choose Supplier and enable buying.
3. Leave existing applicability unchanged.

**Evidence** [pricing_rule.js L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L27-L37) `<module>`

---

<a id="e-acc-price-tax-169"></a>

### E-ACC-PRICE-TAX-169 · Rate price list reset

`defaulting` · trigger `client` · applies to Pricing Rule · confidence high

The rate or discount mode changes to Rate. Clear the price list restriction for a direct rate. Switching to another mode leaves the field alone.

**Conditions**

- The rate or discount mode changes to Rate.

**Evidence** [pricing_rule.js L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.js#L132-L136) `<module>`

---

<a id="e-acc-price-tax-170"></a>

### E-ACC-PRICE-TAX-170 · Shipping company change

`defaulting` · trigger `client` · applies to Shipping Rule · confidence high

The form loads, refreshes or handles a company edit. Initialize dimension filters on load. Remember company on refresh and limit account choices to that company. Clear the account and remember the new company only on a difference, then update dimensions on every company event.

**Conditions**

- The form loads, refreshes or handles a company edit.

**Steps**

1. Initialize dimension filters on load.
2. Remember company on refresh and limit account choices to that company.
3. Clear the account and remember the new company only on a difference, then update dimensions on every company event.

**Evidence** [shipping_rule.js L6–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.js#L6-L27) `<module>`

---

<a id="e-acc-price-tax-171"></a>

### E-ACC-PRICE-TAX-171 · Shipping basis fields

`validation` · trigger `client` · applies to Shipping Rule · confidence high

The form refreshes or the calculation basis changes. Fixed shipping requires the amount alone and other bases require conditions alone. Changing to Fixed also empties and refreshes the conditions table. Refresh alone keeps existing rows.

**Conditions**

- The form refreshes or the calculation basis changes.

**Steps**

1. Fixed shipping requires the amount alone and other bases require conditions alone.
2. Changing to Fixed also empties and refreshes the conditions table.
3. Refresh alone keeps existing rows.

**Evidence** [shipping_rule.js L29–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.js#L29-L41) `<module>`

---

<a id="e-acc-price-tax-172"></a>

### E-ACC-PRICE-TAX-172 · Tax rule address fill

`defaulting` · trigger `client` · applies to Tax Rule · confidence high

A changed customer or supplier has a value and the request succeeds. Request party details by GET with the matching lowercase party type. Assign each returned key to its form field. An empty selection or failed response leaves the fields unchanged.

**Conditions**

- A changed customer or supplier has a value and the request succeeds.

**Steps**

1. Request party details by GET with the matching lowercase party type.
2. Assign each returned key to its form field.
3. An empty selection or failed response leaves the fields unchanged.

**Evidence** [tax_rule.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.js#L4-L42) `<module>`

---

<a id="e-acc-price-tax-173"></a>

### E-ACC-PRICE-TAX-173 · Withholding account choices

`integration` · trigger `client` · applies to Tax Withholding Category · confidence high

The account row specifies a company. Limit choices to non-group Asset or Liability accounts in the row company. Without a company this callback supplies no filter.

**Conditions**

- The account row specifies a company.

**Evidence** [tax_withholding_category.js L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.js#L4-L18) `<module>`

---

<a id="e-acc-price-tax-174"></a>

### E-ACC-PRICE-TAX-174 · Disable one threshold

`state` · trigger `client` · applies to Tax Withholding Category · confidence high

The form refreshes or a threshold switch changes. Clearing values requires turning a switch on. Turning on either disable switch turns off the other and zeroes the corresponding column on every rate row. The cumulative switch targets `cumulative_threshold` and the transaction switch targets `single_threshold`. Refresh and either switch event set each column read-only exactly while disabled. Re-enabling does not recover old values.

**Conditions**

- The form refreshes or a threshold switch changes. Clearing values requires turning a switch on.

**Steps**

1. Turning on either disable switch turns off the other and zeroes the corresponding column on every rate row.
2. The cumulative switch targets `cumulative_threshold` and the transaction switch targets `single_threshold`.
3. Refresh and either switch event set each column read-only exactly while disabled.
4. Re-enabling does not recover old values.

**Evidence** [tax_withholding_category.js L20–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.js#L20-L69) `<module>`

---

<a id="e-acc-price-tax-175"></a>

### E-ACC-PRICE-TAX-175 · Shared template controls

`integration` · trigger `client` · applies to Purchase Taxes and Charges Template, Sales Taxes and Charges Template · confidence high

A purchase or sales template script initializes. Set the form tax table to the corresponding purchase or sales child type. Register shared tax validations on the template and filters for that child type.

**Conditions**

- A purchase or sales template script initializes.

**Evidence** [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`

---

<a id="e-acc-price-tax-176"></a>

### E-ACC-PRICE-TAX-176 · Purchase deduction chooser

`validation` · trigger `client` · applies to Purchase Taxes and Charges Template · confidence high

The addition or deduction selection or its category changes. Refresh the direction field after either change. A new nonempty direction requires a category first. Deduction survives only for Total. Other valid selections remain unchanged.

**Conditions**

- The addition or deduction selection or its category changes.

**Steps**

1. Refresh the direction field after either change.
2. A new nonempty direction requires a category first.
3. Deduction survives only for Total.
4. Other valid selections remain unchanged.

**Refused when**

- Without a category, warn that category must be selected and clear a newly selected direction.
- On a direction change, clear a deduction for a non-total category and warn about valuation.
- On a category change away from Total, warn about valuation and clear an existing deduction.

**Evidence** [purchase_taxes_and_charges_template.js L8–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L8-L31) `<module>`

---

<a id="e-acc-price-tax-177"></a>

### E-ACC-PRICE-TAX-177 · Deletion link exception

`integration` · trigger `on_trash` · applies to Tax Withholding Entry · confidence high

The framework consults `ignore_links_on_delete`. The application includes Tax Withholding Entry in the deletion link exception list. The hook itself supplies no entry deletion or reversal routine.

**Conditions**

- The framework consults `ignore_links_on_delete`.

**Evidence** [tax_withholding_entry.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L16-L20) `<module>`; [hooks.py L778–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L778-L781) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_delete_draft_pi_with_tax_withholding_entries`

---

<a id="e-acc-price-tax-178"></a>

### E-ACC-PRICE-TAX-178 · Accounting dimension registration

`integration` · trigger `called-by:accounting_dimension_doctypes` · applies to Shipping Rule, Loyalty Program, Sales Taxes and Charges, Purchase Taxes and Charges · confidence high

The application supplies its accounting dimension document list. Include sales and purchase tax rows, Shipping Rule and Loyalty Program among the types registered for accounting dimensions.

**Conditions**

- The application supplies its accounting dimension document list.

**Evidence** [shipping_rule.py L27–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L27-L29) `<module>`; [loyalty_program.py L12–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L12-L16) `<module>`; [purchase_taxes_and_charges.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L12) `<module>`; [sales_taxes_and_charges.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L12) `<module>`; [hooks.py L645–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L645-L675) `<module>`

---

<a id="e-acc-price-tax-179"></a>

### E-ACC-PRICE-TAX-179 · Sales template key

`naming` · trigger `autoname` · applies to Sales Taxes and Charges Template · confidence high

Company and title are both populated. Append the cached company abbreviation to the title with a spaced hyphen. Otherwise this naming hook assigns nothing. The purchase template names itself the same way (see [E-ACC-PRICE-TAX-138](/kb/rules/e-acc-price-tax-2/#e-acc-price-tax-138)).

**Conditions**

- Company and title are both populated.

**Evidence** [sales_taxes_and_charges_template.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L43-L46) `SalesTaxesandChargesTemplate.autoname`; [purchase_taxes_and_charges_template.py L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L39-L42) `PurchaseTaxesandChargesTemplate.autoname`

---

<a id="e-acc-price-tax-180"></a>

### E-ACC-PRICE-TAX-180 · Sales template missing rate

`defaulting` · trigger `called-by:SalesTaxesandChargesTemplate.set_missing_values (no caller found in the searched server or transaction client code)` · applies to Sales Taxes and Charges Template · confidence high

A tax uses On Net Total and its rate converts to zero. Replace that row’s rate with the cached tax rate of its account. Explicit zero also triggers replacement. Other charge types and nonzero rates survive.

**Conditions**

- A tax uses On Net Total and its rate converts to zero.

**Steps**

1. Replace that row’s rate with the cached tax rate of its account.
2. Explicit zero also triggers replacement.
3. Other charge types and nonzero rates survive.

**Open questions**

- No code that invokes this method on a template was found; whether the framework calls it elsewhere was not established.

**Evidence** [sales_taxes_and_charges_template.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L48-L51) `SalesTaxesandChargesTemplate.set_missing_values`

---

<a id="e-acc-price-tax-181"></a>

### E-ACC-PRICE-TAX-181 · Company default replacement

`state` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The template’s `is_default` equals one. Before other checks, directly clear default flags on all other default templates of this type and company. Saving a nondefault does not promote a replacement.

**Conditions**

- The template’s `is_default` equals one.

**Porting notes**

- Rollback must cover sibling updates on later failure. Concurrent writers need coordinated default selection.
- Changes to other templates occur before validation finishes. Preserve rollback across documents and serialize competing default changes for a company.

**Evidence** [sales_taxes_and_charges_template.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L40-L41) `SalesTaxesandChargesTemplate.validate`; [purchase_taxes_and_charges_template.py L35–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L35-L36) `PurchaseTaxesandChargesTemplate.validate`; [sales_taxes_and_charges_template.py L54–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L54-L64) `valdiate_taxes_and_charges_template`

---

<a id="e-acc-price-tax-182"></a>

### E-ACC-PRICE-TAX-182 · Active default requirement

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A template marked as the default must remain enabled. The validator checks this before category uniqueness. A nondefault template may be disabled.

**Conditions**

- The template has the default flag.

**Refused when**

- A disabled default is refused because the default must remain available.

**Evidence** [sales_taxes_and_charges_template.py L66–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L66-L69) `valdiate_taxes_and_charges_template`; [sales_taxes_and_charges_template.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L79-L81) `validate_disabled`

---

<a id="e-acc-price-tax-183"></a>

### E-ACC-PRICE-TAX-183 · Exclusive category

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A tax category is specified. Look for another enabled template of the same type, company and category, excluding this name. Skip an empty category. The current template’s disabled state does not exempt it.

**Conditions**

- A tax category is specified.

**Steps**

1. Look for another enabled template of the same type, company and category, excluding this name.
2. Skip an empty category.
3. The current template’s disabled state does not exempt it.

**Refused when**

- An enabled peer blocks saving and the conflicting category is reported.

**Evidence** [sales_taxes_and_charges_template.py L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L69-L69) `valdiate_taxes_and_charges_template`; [sales_taxes_and_charges_template.py L84–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L84-L101) `validate_for_tax_category`

---

<a id="e-acc-price-tax-184"></a>

### E-ACC-PRICE-TAX-184 · Standalone charge references

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

Each tax row is checked in table order. The reference prohibition targets Actual, On Net Total and On Paid Amount. Check charge structure, account ownership and group status, party type, cost center and inclusive logic in that order. Disallow a row reference for the three standalone modes and clear the rate to null for Actual.

**Conditions**

- Each tax row is checked in table order. The reference prohibition targets Actual, On Net Total and On Paid Amount.

**Refused when**

- A populated reference on those modes fails with a requirement to use a prior-row mode.

**Evidence** [sales_taxes_and_charges_template.py L71–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L71-L76) `valdiate_taxes_and_charges_template`; [accounts_controller.py L3975–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3975-L3979) `validate_taxes_and_charges`; [accounts_controller.py L3996–3997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3996-L3997) `validate_taxes_and_charges`

---

<a id="e-acc-price-tax-185"></a>

### E-ACC-PRICE-TAX-185 · Chained charge index

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A charge uses the preceding row amount or total mode. Require a reference to an earlier row and compare integer indices. This check supplies no explicit positive lower bound.

**Conditions**

- A charge uses the preceding row amount or total mode.

**Refused when**

- A chained charge in the first row is rejected as having no predecessor.
- A missing reference in later rows prompts for a row identifier.
- A reference at or beyond the current index is refused because the row must be earlier.

**Evidence** [sales_taxes_and_charges_template.py L71–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L71-L72) `valdiate_taxes_and_charges_template`; [accounts_controller.py L3980–3994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3980-L3994) `validate_taxes_and_charges`

---

<a id="e-acc-price-tax-186"></a>

### E-ACC-PRICE-TAX-186 · Template account ownership

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A tax row is being checked. Compare the cached account company with the template company. Require a leaf account after the company check.

**Conditions**

- A tax row is being checked.

**Refused when**

- An account outside the company fails with the expected company and row.
- A group account fails with a request to select a single account.

**Evidence** [sales_taxes_and_charges_template.py L73–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L73-L73) `valdiate_taxes_and_charges_template`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`

---

<a id="e-acc-price-tax-187"></a>

### E-ACC-PRICE-TAX-187 · Party ledger exclusion

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

A template tax account has passed ownership checks. Read the cached account classification. Receivable and Payable classifications cannot serve as template tax heads. Other types pass this step.

**Conditions**

- A template tax account has passed ownership checks.

**Steps**

1. Read the cached account classification.
2. Receivable and Payable classifications cannot serve as template tax heads.
3. Other types pass this step.

**Refused when**

- Either party classification blocks the row and prompts for another account.

**Evidence** [sales_taxes_and_charges_template.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L74-L74) `valdiate_taxes_and_charges_template`; [accounts_controller.py L4019–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4027) `validate_account_is_not_party_account`

---

<a id="e-acc-price-tax-188"></a>

### E-ACC-PRICE-TAX-188 · Template allocation company

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The row has a cost center. Compare the cost center’s cached company with the template company. Skip rows with no cost center.

**Conditions**

- The row has a cost center.

**Refused when**

- A different company blocks the row and identifies the allocation and required company.

**Evidence** [sales_taxes_and_charges_template.py L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L75-L75) `valdiate_taxes_and_charges_template`; [accounts_controller.py L4030–4042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4030-L4042) `validate_cost_center`

---

<a id="e-acc-price-tax-189"></a>

### E-ACC-PRICE-TAX-189 · Inclusive charge chain

`validation` · trigger `validate` · applies to Sales Taxes and Charges Template, Purchase Taxes and Charges Template · confidence high

The row’s `included_in_print_rate` converts to a nonzero integer. An inclusive amount-based dependency requires the referenced row to be inclusive. An inclusive total-based dependency requires every row through the reference inclusive. Actual charges and pure Valuation are ineligible.

**Conditions**

- The row’s `included_in_print_rate` converts to a nonzero integer.

**Steps**

1. An inclusive amount-based dependency requires the referenced row to be inclusive.
2. An inclusive total-based dependency requires every row through the reference inclusive.
3. Actual charges and pure Valuation are ineligible.

**Refused when**

- Reject an inclusive Actual row as incompatible with inclusion.
- An exclusive amount reference fails and identifies the row that must be inclusive.
- Any exclusive row through a total reference fails and identifies the required range.
- Reject pure valuation charges marked inclusive.

**Evidence** [sales_taxes_and_charges_template.py L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L76-L76) `valdiate_taxes_and_charges_template`; [accounts_controller.py L4045–4072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4045-L4072) `validate_inclusive_tax`

---

<a id="e-acc-price-tax-190"></a>

### E-ACC-PRICE-TAX-190 · Purchase valuation deduction

`validation` · trigger `validate` · applies to Purchase Taxes and Charges Template · confidence high

Shared validation passed and the purchase template contains taxes. Check every purchase tax without any allowed account exceptions. Only pure Valuation combined with Deduct triggers this server check. The combined valuation and total category passes it.

**Conditions**

- Shared validation passed and the purchase template contains taxes.

**Steps**

1. Check every purchase tax without any allowed account exceptions.
2. Only pure Valuation combined with Deduct triggers this server check.
3. The combined valuation and total category passes it.

**Refused when**

- A deduction against pure valuation is refused with the affected row and incompatible options.

**Evidence** [purchase_taxes_and_charges_template.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L35-L37) `PurchaseTaxesandChargesTemplate.validate`; [accounts_controller.py L4075–4093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4093) `<module>`

**Tests cited** `TestPurchaseTaxesandChargesTemplate.test_deduct_with_valuation_category_in_template`

---

<a id="e-acc-price-tax-191"></a>

### E-ACC-PRICE-TAX-191 · Shipping account belongs to company

`validation` · trigger `validate` · applies to Shipping Rule · confidence high

Both company and account exist. Compare cached account ownership before checking bounds, sorting and testing overlaps. Missing links skip this comparison.

**Conditions**

- Both company and account exist.

**Refused when**

- A different company blocks saving and identifies the shipping account and expected company.

**Evidence** [shipping_rule.py L54–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L54-L58) `ShippingRule.validate`; [shipping_rule.py L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L60-L70) `ShippingRule.validate_account_company`

**Tests cited** `TestShippingRule.test_account_company_on_insert`, `TestShippingRule.test_account_company_on_update`

---

<a id="e-acc-price-tax-192"></a>

### E-ACC-PRICE-TAX-192 · Flat charge cleanup

`state` · trigger `validate` · applies to Shipping Rule · confidence high

The shipping basis is Fixed. Remove all existing conditions and return from range validation. A fixed rule with no conditions stays unchanged.

**Conditions**

- The shipping basis is Fixed.

**Evidence** [shipping_rule.py L72–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L72-L76) `ShippingRule.validate_from_to_values`

---

<a id="e-acc-price-tax-193"></a>

### E-ACC-PRICE-TAX-193 · Shipping bound precision

`validation` · trigger `validate` · applies to Shipping Rule · confidence high

The basis is not Fixed and condition rows exist. Round each currency, float and percentage field in the row to its field precision using the system rounding method before comparisons. Require both endpoints to be at least zero.

**Conditions**

- The basis is not Fixed and condition rows exist.

**Settings**

- System Settings `rounding_method` controls field rounding.

**Refused when**

- A negative lower bound fails with the row and minimum allowed value.
- A negative upper bound fails with the row and minimum allowed value.

**Evidence** [shipping_rule.py L72–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L72-L85) `ShippingRule.validate_from_to_values`; [document.py L2016–2046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2016-L2046) `Document.validate_value`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`

**Tests cited** `TestShippingRule.test_from_greater_than_to`

---

<a id="e-acc-price-tax-194"></a>

### E-ACC-PRICE-TAX-194 · Increasing shipping band

`validation` · trigger `validate` · applies to Shipping Rule · confidence high

A nonfixed row has a nonzero rounded upper value. Treat a falsy upper bound as open. For a closed band require the lower value to be strictly less than the upper value. If the lower endpoint equals or exceeds the upper, reject the row and identify its index.

**Conditions**

- A nonfixed row has a nonzero rounded upper value.

**Refused when**

- If the lower endpoint equals or exceeds the upper, reject the row and identify its index.

**Evidence** [shipping_rule.py L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L87-L93) `ShippingRule.validate_from_to_values`

**Tests cited** `TestShippingRule.test_from_greater_than_to`

---

<a id="e-acc-price-tax-195"></a>

### E-ACC-PRICE-TAX-195 · Open band count

`validation` · trigger `validate` · applies to Shipping Rule · confidence high

Nonfixed bands have been checked individually. Count rows with a zero or missing upper bound together. Permit at most one across the entire rule.

**Conditions**

- Nonfixed bands have been checked individually.

**Refused when**

- Two or more open bands block saving and the user is told only one upper limit can be blank or zero.

**Evidence** [shipping_rule.py L87–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L87-L88) `ShippingRule.validate_from_to_values`; [shipping_rule.py L95–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L95-L100) `ShippingRule.validate_from_to_values`

**Tests cited** `TestShippingRule.test_many_zero_to_values`

---

<a id="e-acc-price-tax-196"></a>

### E-ACC-PRICE-TAX-196 · Shipping order preservation

`state` · trigger `validate` · applies to Shipping Rule · confidence high

The validator reaches condition sorting. Store a copy sorted by numeric lower bound in `shipping_rules_conditions`. Renumber the original `conditions` in their existing order from one. The sorted copy does not replace the lookup sequence.

**Conditions**

- The validator reaches condition sorting.

**Steps**

1. Store a copy sorted by numeric lower bound in `shipping_rules_conditions`.
2. Renumber the original `conditions` in their existing order from one.
3. The sorted copy does not replace the lookup sequence.

**Evidence** [shipping_rule.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L193-L197) `ShippingRule.sort_shipping_rule_conditions`

---

<a id="e-acc-price-tax-197"></a>

### E-ACC-PRICE-TAX-197 · Shipping band overlap

`validation` · trigger `validate` · applies to Shipping Rule · confidence high

Compare every pair of distinct positions whose row dictionaries differ. For this check only, substitute the lower bound for an empty upper bound. Bands are separate when either ordered pair ends at or before the other begins. Shared endpoints pass. Collect every other pair before failing. When overlaps exist, announce the conflict and reject with both ranges and company-currency charges for every pair.

**Conditions**

- Compare every pair of distinct positions whose row dictionaries differ.

**Steps**

1. For this check only, substitute the lower bound for an empty upper bound.
2. Bands are separate when either ordered pair ends at or before the other begins.
3. Shared endpoints pass.
4. Collect every other pair before failing.

**Refused when**

- When overlaps exist, announce the conflict and reject with both ranges and company-currency charges for every pair.

**Edge cases**

- An empty upper bound turns that band into a single point at its lower bound for this test only. A point that lies strictly inside another band is reported as overlapping, while a point that equals an end of that band passes, so an open-ended band starting where the previous band ends is accepted.
- Two bands with identical bounds and a positive width are reported as overlapping.

**Porting notes**

- Pair comparison is quadratic.

**Evidence** [shipping_rule.py L199–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L199-L234) `ShippingRule.validate_overlapping_shipping_rule_conditions`; [shipping_rule.py L200–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L200-L210) `ShippingRule.validate_overlapping_shipping_rule_conditions.overlap_exists_between`

**Tests cited** `TestShippingRule.test_overlapping_conditions`

---

<a id="e-acc-price-tax-198"></a>

### E-ACC-PRICE-TAX-198 · Destination restriction

`validation` · trigger `called-by:ShippingRule.apply, from the totals calculation (E-ACC-PRICE-TAX-462) and the on-demand method (E-ACC-PRICE-TAX-521)` · applies to Shipping Rule · confidence high

The document supplies a shipping address and the rule lists countries. Require the address country to occur in the rule’s country rows. No address or no restriction skips this test. The address is the Address record named in `shipping_address_name`, or else in `shipping_address`, when that field is a link and is filled.

**Conditions**

- The document supplies a shipping address and the rule lists countries.

**Refused when**

- A missing country blocks application and requests a destination country.
- An unlisted country blocks application and is identified as unsupported.

**Evidence** [shipping_rule.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L108-L110) `ShippingRule.apply`; [shipping_rule.py L140–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L140-L153) `ShippingRule.validate_countries`; [accounts_controller.py L1891–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1891-L1903) `<module>`

---

<a id="e-acc-price-tax-199"></a>

### E-ACC-PRICE-TAX-199 · Shipping band selection

`calculation` · trigger `called-by:ShippingRule.apply, from the totals calculation (E-ACC-PRICE-TAX-462) and the on-demand method (E-ACC-PRICE-TAX-521)` · applies to Shipping Rule · confidence high

Country checks have passed or were skipped. Fixed uses the configured amount. Net Total compares company-currency net total and Net Weight compares total net weight. Take the first row with no upper bound or with numeric input between both bounds inclusive. Return zero without a match or recognized basis.

**Conditions**

- Country checks have passed or were skipped.

**Steps**

1. Fixed uses the configured amount.
2. Net Total compares company-currency net total and Net Weight compares total net weight.
3. Take the first row with no upper bound or with numeric input between both bounds inclusive.
4. Return zero without a match or recognized basis.

**Edge cases**

- A row with no upper bound matches even a value below its lower bound.
- The first row in table order wins, so two closed rows sharing an endpoint are decided by row order.

**Formula**

Charge = fixed amount or first qualifying band amount, otherwise zero.

**Evidence** [shipping_rule.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L102-L106) `ShippingRule.apply`; [shipping_rule.py L112–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L112-L126) `ShippingRule.apply`; [shipping_rule.py L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L133-L138) `ShippingRule.get_shipping_amount_from_rules`

---

<a id="e-acc-price-tax-200"></a>

### E-ACC-PRICE-TAX-200 · Shipping currency conversion

`calculation` · trigger `called-by:ShippingRule.apply, from the totals calculation (E-ACC-PRICE-TAX-462) and the on-demand method (E-ACC-PRICE-TAX-521)` · applies to Shipping Rule · confidence high

Document currency differs from company currency. Divide the shipping amount by the document conversion rate and round to two places using `flt`. For equal currencies leave it unchanged. Pass even a zero result to tax row handling.

**Conditions**

- Document currency differs from company currency.

**Steps**

1. Divide the shipping amount by the document conversion rate and round to two places using `flt`.
2. For equal currencies leave it unchanged.
3. Pass even a zero result to tax row handling.

**Edge cases**

- There is no divisor fallback.

**Formula**

Foreign charge = rounded(company charge ÷ `conversion_rate`, 2).

**Evidence** [shipping_rule.py L127–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L127-L131) `ShippingRule.apply`

---

<a id="e-acc-price-tax-201"></a>

### E-ACC-PRICE-TAX-201 · Tax table direction

`validation` · trigger `called-by:ShippingRule.apply, from the totals calculation (E-ACC-PRICE-TAX-462) and the on-demand method (E-ACC-PRICE-TAX-521)` · applies to Shipping Rule · confidence high

The shipping charge is ready to add. Build an Actual charge from the rule account and cost center. Selling requires sales tax rows. Every other direction requires purchase rows with Add and category Valuation and Total if stock or asset items exist, Total otherwise.

**Conditions**

- The shipping charge is ready to add.

**Steps**

1. Build an Actual charge from the rule account and cost center.
2. Selling requires sales tax rows.
3. Every other direction requires purchase rows with Add and category Valuation and Total if stock or asset items exist, Total otherwise.

**Refused when**

- A selling rule on another table fails as restricted to sales.
- A non-selling rule on another table fails as restricted to purchases.

**Evidence** [shipping_rule.py L155–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L155-L175) `ShippingRule.add_shipping_rule_to_tax_table`

---

<a id="e-acc-price-tax-202"></a>

### E-ACC-PRICE-TAX-202 · Replace last freight charge

`state` · trigger `called-by:ShippingRule.apply, from the totals calculation (E-ACC-PRICE-TAX-462) and the on-demand method (E-ACC-PRICE-TAX-521)` · applies to Shipping Rule · confidence high

The target table passed direction checks. Match the constructed charge type, account, child type, cost center and any purchase category and direction. A missing rule cost center accepts null, blank or the document company default. Replace only the last matching row’s tax amount. Otherwise append the charge with the rule label as description.

**Conditions**

- The target table passed direction checks.

**Steps**

1. Match the constructed charge type, account, child type, cost center and any purchase category and direction.
2. A missing rule cost center accepts null, blank or the document company default.
3. Replace only the last matching row’s tax amount.
4. Otherwise append the charge with the rule label as description.

**Evidence** [shipping_rule.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L155-L161) `ShippingRule.add_shipping_rule_to_tax_table`; [shipping_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L165-L166) `ShippingRule.add_shipping_rule_to_tax_table`; [shipping_rule.py L171–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L171-L191) `ShippingRule.add_shipping_rule_to_tax_table`

---

<a id="e-acc-price-tax-203"></a>

### E-ACC-PRICE-TAX-203 · Numeric conversion and precision

`calculation` · trigger `called-by:flt` · applies to Shipping Rule, Pricing Rule, Tax Withholding Entry · confidence high

A monetary or quantity computation uses `flt`. Rounding occurs only with explicit precision. Null converts to zero and strings lose commas before float conversion. Conversion or rounding exceptions yield zero except an invalid rounding method. With precision, use the explicit method, then the system setting, then legacy banker rounding.

**Conditions**

- A monetary or quantity computation uses `flt`. Rounding occurs only with explicit precision.

**Steps**

1. Null converts to zero and strings lose commas before float conversion.
2. Conversion or rounding exceptions yield zero except an invalid rounding method.
3. With precision, use the explicit method, then the system setting, then legacy banker rounding.

**Settings**

- System Settings `rounding_method` selects banker, legacy banker or commercial rounding.

**Refused when**

- An unknown method raises an invalid rounding selection failure.

**Formula**

Result = numeric input if precision is omitted, otherwise the selected rounding of that input.

**Evidence** [shipping_rule.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L127-L129) `ShippingRule.apply`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [utils.py L435–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L435-L440) `filter_pricing_rules_for_qty_amount`; [tax_withholding_entry.py L793–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L793-L796) `TaxWithholdingController.update_tax_rows`

---

<a id="e-acc-price-tax-204"></a>

### E-ACC-PRICE-TAX-204 · Legacy banker ties

`calculation` · trigger `called-by:flt` · applies to Shipping Rule, Pricing Rule, Tax Withholding Entry · confidence high

Legacy banker rounding applies, including when no method is set. Scale the signed value by ten raised to the precision and round to eight decimals. At an exact half use the even neighbor for zero precision and the higher integer otherwise. For other fractions take the nearest integer. Undo the scale.

**Conditions**

- Legacy banker rounding applies, including when no method is set.

**Steps**

1. Scale the signed value by ten raised to the precision and round to eight decimals.
2. At an exact half use the even neighbor for zero precision and the higher integer otherwise.
3. For other fractions take the nearest integer.
4. Undo the scale.

**Formula**

Result = chosen integer ÷ 10^precision.

**Evidence** [shipping_rule.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L127-L129) `ShippingRule.apply`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [utils.py L435–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L435-L440) `filter_pricing_rules_for_qty_amount`; [tax_withholding_entry.py L793–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L793-L796) `TaxWithholdingController.update_tax_rows`

---

<a id="e-acc-price-tax-205"></a>

### E-ACC-PRICE-TAX-205 · Banker ties with tolerance

`calculation` · trigger `called-by:flt` · applies to Shipping Rule, Pricing Rule, Tax Withholding Entry · confidence high

The selected method is nonlegacy banker rounding. Scale the magnitude by ten raised to precision and round to twelve decimals. Return zero for zero. If tolerance is below half and distance from the half fraction is strictly below tolerance, choose the even neighbor. Otherwise round normally to nearest integer. Restore scale and sign.

**Conditions**

- The selected method is nonlegacy banker rounding.

**Steps**

1. Scale the magnitude by ten raised to precision and round to twelve decimals.
2. Return zero for zero.
3. If tolerance is below half and distance from the half fraction is strictly below tolerance, choose the even neighbor.
4. Otherwise round normally to nearest integer.
5. Restore scale and sign.

**Formula**

Tolerance = 2^(log base 2 of scaled magnitude − 52).

**Evidence** [shipping_rule.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L127-L129) `ShippingRule.apply`; [data.py L1249–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1249-L1255) `rounded`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [utils.py L435–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L435-L440) `filter_pricing_rules_for_qty_amount`; [tax_withholding_entry.py L793–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L793-L796) `TaxWithholdingController.update_tax_rows`

---

<a id="e-acc-price-tax-206"></a>

### E-ACC-PRICE-TAX-206 · Commercial ties

`calculation` · trigger `called-by:flt` · applies to Shipping Rule, Pricing Rule, Tax Withholding Entry · confidence high

Commercial rounding is selected. Return zero unchanged. Compute the spacing to the next representable float at the input magnitude. For finite input with spacing at least a quarter rounding step, quantize the exact float in decimal with half ties away from zero. Otherwise add one spacing with the input sign and round to the requested places.

**Conditions**

- Commercial rounding is selected.

**Steps**

1. Return zero unchanged.
2. Compute the spacing to the next representable float at the input magnitude.
3. For finite input with spacing at least a quarter rounding step, quantize the exact float in decimal with half ties away from zero.
4. Otherwise add one spacing with the input sign and round to the requested places.

**Formula**

Step = 10 raised to negative precision.

**Evidence** [shipping_rule.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L127-L129) `ShippingRule.apply`; [data.py L1254–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1254-L1255) `rounded`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [utils.py L435–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L435-L440) `filter_pricing_rules_for_qty_amount`; [tax_withholding_entry.py L793–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L793-L796) `TaxWithholdingController.update_tax_rows`

---

<a id="e-acc-price-tax-207"></a>

### E-ACC-PRICE-TAX-207 · Tax direction normalization

`state` · trigger `validate` · applies to Tax Rule · confidence high

Tax type determines which side survives. For Sales clear purchase template, supplier and supplier group, then clear customer group if a customer is present. Otherwise clear sales template, customer and customer group and clear supplier group if a supplier exists. Retain the relevant group when its party is absent.

**Conditions**

- Tax type determines which side survives.

**Steps**

1. For Sales clear purchase template, supplier and supplier group, then clear customer group if a customer is present.
2. Otherwise clear sales template, customer and customer group and clear supplier group if a supplier exists.
3. Retain the relevant group when its party is absent.

**Refused when**

- If no template remains, refuse saving and require a template.

**Evidence** [tax_rule.py L69–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L69-L72) `TaxRule.validate`; [tax_rule.py L74–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L74-L87) `TaxRule.validate_tax_template`

**Tests cited** `TestTaxRule.test_tax_template`

---

<a id="e-acc-price-tax-208"></a>

### E-ACC-PRICE-TAX-208 · Tax rule date order

`validation` · trigger `validate` · applies to Tax Rule · confidence high

Both start and end dates are present. After template cleanup and before conflict checks, allow the same day or a later ending day. A missing bound bypasses ordering. An end before the start fails with the date ordering requirement.

**Conditions**

- Both start and end dates are present.

**Refused when**

- An end before the start fails with the date ordering requirement.

**Evidence** [tax_rule.py L69–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L69-L72) `TaxRule.validate`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

---

<a id="e-acc-price-tax-209"></a>

### E-ACC-PRICE-TAX-209 · Tax conflict dimensions

`validation` · trigger `validate` · applies to Tax Rule · confidence high

The existing rule has another name. Require equality on tax type, customer and supplier and their groups, item and item group, both billing and shipping city, county, state, zipcode and country, tax category and company. Treat stored null as blank and convert candidate values to text. Template and shopping cart choice do not distinguish conflicts.

**Conditions**

- The existing rule has another name.

**Steps**

1. Require equality on tax type, customer and supplier and their groups, item and item group, both billing and shipping city, county, state, zipcode and country, tax category and company.
2. Treat stored null as blank and convert candidate values to text.
3. Template and shopping cart choice do not distinguish conflicts.

**Evidence** [tax_rule.py L89–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L89-L119) `TaxRule.validate_filters`

**Tests cited** `TestTaxRule.test_conflict`

---

<a id="e-acc-price-tax-210"></a>

### E-ACC-PRICE-TAX-210 · Conflict windows and priority

`validation` · trigger `validate` · applies to Tax Rule · confidence high

Other filter dimensions match. Only the first returned row is checked for equal priority. With both new dates, retain a peer if either old endpoint lies strictly inside the new interval, the new start lies strictly inside the old interval, or both endpoints agree. With start alone require old end later than start. With end alone require old start earlier than end. Without dates impose no time test. Equal priority on the first match blocks saving and names that conflicting rule.

**Conditions**

- Other filter dimensions match. Only the first returned row is checked for equal priority.

**Steps**

1. With both new dates, retain a peer if either old endpoint lies strictly inside the new interval, the new start lies strictly inside the old interval, or both endpoints agree.
2. With start alone require old end later than start.
3. With end alone require old start earlier than end.
4. Without dates impose no time test.

**Refused when**

- Equal priority on the first match blocks saving and names that conflicting rule.

**Edge cases**

- A saved rule with no dates is never returned when the rule being saved has a start date or an end date, because a comparison with a missing date is not satisfied; an undated rule and a dated rule with the same filters therefore coexist.
- With both new dates, a saved rule that has the same start date and a later end date meets none of the four tests, so that overlap is not detected. The same pair is detected when the longer rule is the one being saved and the shorter one is already stored.
- Ranges that only touch at one end date and do not otherwise overlap are not conflicts.

**Porting notes**

- No result order is requested. Later equal priorities can escape detection.

**Evidence** [tax_rule.py L121–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L121-L141) `TaxRule.validate_filters`

**Tests cited** `TestTaxRule.test_conflict`, `TestTaxRule.test_conflict_with_non_overlapping_dates`, `TestTaxRule.test_conflict_with_overlapping_dates`

---

<a id="e-acc-price-tax-211"></a>

### E-ACC-PRICE-TAX-211 · Tax party authorization

`permission` · trigger `api:erpnext.accounts.doctype.tax_rule.tax_rule.get_party_details` · applies to Tax Rule · confidence high

The party argument is nonempty after string conversion. Normalize lowercase customer and supplier types to title case and convert the party to text. Require a registered Party Type and document select access for select-only users or read access otherwise. Empty party skips this helper’s permission check.

**Conditions**

- The party argument is nonempty after string conversion.

**Steps**

1. Normalize lowercase customer and supplier types to title case and convert the party to text.
2. Require a registered Party Type and document select access for select-only users or read access otherwise.
3. Empty party skips this helper’s permission check.

**Refused when**

- An unregistered party type results in permission denial without traceback.
- Insufficient party access also produces a permission denial.

**Evidence** [tax_rule.py L144–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L144-L150) `get_party_details`; [__init__.py L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L204-L213) `require_party_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestTaxRule.test_get_party_details_respects_customer_user_permission`

---

<a id="e-acc-price-tax-212"></a>

### E-ACC-PRICE-TAX-212 · Tax address authorization

`permission` · trigger `api:erpnext.accounts.doctype.tax_rule.tax_rule.get_party_details` · applies to Tax Rule · confidence high

Check each nonempty address name returned after party validation. With nonempty arguments check Address read permission directly. For default addresses use the guarded read check, treating a missing document as denied and restoring previous messages. Return address details only after all checks pass.

**Conditions**

- Check each nonempty address name returned after party validation.

**Steps**

1. With nonempty arguments check Address read permission directly.
2. For default addresses use the guarded read check, treating a missing document as denied and restoring previous messages.
3. Return address details only after all checks pass.

**Refused when**

- An unreadable explicit address results in denial.
- An inaccessible or missing default address results in denial.

**Evidence** [tax_rule.py L152–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L152-L162) `get_party_details`; [__init__.py L216–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L232) `<module>`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Tests cited** `TestTaxRule.test_get_party_details_refuses_unreadable_address`, `TestTaxRule.test_get_party_details_refuses_unreadable_default_address`

---

<a id="e-acc-price-tax-213"></a>

### E-ACC-PRICE-TAX-213 · Internal address lookup

`integration` · trigger `called-by:erpnext.accounts.party.set_taxes` · applies to Tax Rule · confidence high

An internal caller uses the tax rule party helper. Resolve the two address names and return their fields directly. This path omits the public party and address access checks.

**Conditions**

- An internal caller uses the tax rule party helper.

**Evidence** [tax_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L165-L166) `get_tax_rule_party_details`

**Tests cited** `TestTaxRule.test_set_taxes_does_not_check_party_details_permission`

---

<a id="e-acc-price-tax-214"></a>

### E-ACC-PRICE-TAX-214 · Explicit versus default addresses

`defaulting` · trigger `called-by:get_party_details and get_tax_rule_party_details` · applies to Tax Rule · confidence high

A truthy argument map selects explicit mode, including when one address is absent. Use the supplied billing and shipping names without filling omissions. Otherwise choose one enabled dynamically linked address per purpose, sorting the primary flag descending for billing and shipping flag descending for shipping. Return null for an empty result.

**Conditions**

- A truthy argument map selects explicit mode, including when one address is absent.

**Steps**

1. Use the supplied billing and shipping names without filling omissions.
2. Otherwise choose one enabled dynamically linked address per purpose, sorting the primary flag descending for billing and shipping flag descending for shipping.
3. Return null for an empty result.

**Refused when**

- Reject a truthy non-string address value with an invalid-address permission failure.

**Evidence** [tax_rule.py L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L169-L182) `get_party_address_names`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`

**Tests cited** `TestTaxRule.test_get_party_details_refuses_unreadable_address`, `TestTaxRule.test_get_party_details_refuses_unreadable_default_address`

---

<a id="e-acc-price-tax-215"></a>

### E-ACC-PRICE-TAX-215 · Tax locality mapping

`integration` · trigger `called-by:get_party_details and get_tax_rule_party_details` · applies to Tax Rule · confidence high

Only populated address names are loaded. Merge city, county, state, postal code from `pincode` and country under billing and shipping prefixes, using zipcode as the postal suffix. Return an empty mapping when neither name exists.

**Conditions**

- Only populated address names are loaded.

**Evidence** [tax_rule.py L185–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L185-L193) `get_address_details`; [tax_rule.py L196–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L196-L204) `get_address_fields`

**Tests cited** `TestTaxRule.test_get_party_details_respects_customer_user_permission`

---

<a id="e-acc-price-tax-216"></a>

### E-ACC-PRICE-TAX-216 · Effective tax windows

`integration` · trigger `called-by:erpnext.accounts.party.set_taxes` · applies to Tax Rule · confidence high

A posting date may be supplied. Accept each null boundary as unrestricted and require start no later and end no earlier than a supplied date. Without a posting date only rules with both dates null qualify.

**Conditions**

- A posting date may be supplied.

**Evidence** [tax_rule.py L207–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L207-L220) `get_tax_template`

**Tests cited** `TestTaxRule.test_conflict_with_non_overlapping_dates`

---

<a id="e-acc-price-tax-217"></a>

### E-ACC-PRICE-TAX-217 · Parent group tax matching

`integration` · trigger `called-by:erpnext.accounts.party.set_taxes` · applies to Tax Rule · confidence high

The arguments include a customer or supplier group key. Use the group or its tree root for a missing value. Accept blank rules and the group plus all ancestors whose left bound is no greater and right bound no smaller. Stored null matches blank.

**Conditions**

- The arguments include a customer or supplier group key.

**Steps**

1. Use the group or its tree root for a missing value.
2. Accept blank rules and the group plus all ancestors whose left bound is no greater and right bound no smaller.
3. Stored null matches blank.

**Edge cases**

- The group condition exists only when the lookup arguments carry the key `customer_group` or `supplier_group`. When the key is absent no group condition is applied, so rules restricted to any customer or supplier group stay eligible.

**Evidence** [tax_rule.py L222–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L222-L230) `get_tax_template`; [tax_rule.py L222–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L222-L230) `get_tax_template.get_group_ancestors`; [tax_rule.py L239–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L239-L243) `get_tax_template`; [customer_group.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L101-L108) `get_parent_customer_groups`; [supplier_group.py L78–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L78-L85) `get_parent_supplier_groups`; [tax_rule.py L232–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L232-L249) `get_tax_template`

**Tests cited** `TestTaxRule.test_for_parent_customer_group`, `TestTaxRule.test_for_parent_supplier_group`

---

<a id="e-acc-price-tax-218"></a>

### E-ACC-PRICE-TAX-218 · Exact tax category and optional filters

`integration` · trigger `called-by:erpnext.accounts.party.set_taxes` · applies to Tax Rule · confidence high

Consider only argument keys, adding a blank category when omitted. Require exact shopping cart flag equality when supplied. Require exact tax category equality even when absent, treating null as blank. For ordinary non-group keys accept either blank or the requested value, mapping missing values to blank.

**Conditions**

- Consider only argument keys, adding a blank category when omitted.

**Steps**

1. Require exact shopping cart flag equality when supplied.
2. Require exact tax category equality even when absent, treating null as blank.
3. For ordinary non-group keys accept either blank or the requested value, mapping missing values to blank.

**Edge cases**

- A rule column whose key is not among the arguments is not filtered at all. For example, a lookup that passes no item, item group, shipping city or customer group leaves rules restricted to those values eligible.
- Because the shopping cart condition is applied only when `use_for_shopping_cart` is passed, a lookup without it can also select rules that are marked for the shopping cart.

**Evidence** [tax_rule.py L232–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L232-L249) `get_tax_template`

**Tests cited** `TestTaxRule.test_use_for_shopping_cart_filter`, `TestTaxRule.test_use_for_shopping_cart_default`, `TestTaxRule.test_select_tax_rule_based_on_customer`, `TestTaxRule.test_select_tax_rule_based_on_tax_category`

---

<a id="e-acc-price-tax-219"></a>

### E-ACC-PRICE-TAX-219 · Tax rule ranking

`calculation` · trigger `called-by:erpnext.accounts.party.set_taxes` · applies to Tax Rule · confidence high

At least one eligible rule exists. Count truthy stored values for keys in the argument map, including any added category key. Sort descending by that count and then descending by numeric priority. Preserve result order for ties and choose the first. No candidates returns null.

**Conditions**

- At least one eligible rule exists.

**Steps**

1. Count truthy stored values for keys in the argument map, including any added category key.
2. Sort descending by that count and then descending by numeric priority.
3. Preserve result order for ties and choose the first.
4. No candidates returns null.

**Formula**

Score = count of supplied keys with truthy rule values.

**Evidence** [tax_rule.py L247–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L247-L267) `get_tax_template`; [tax_rule.py L258–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L258-L267) `get_tax_template.cmp`

**Tests cited** `TestTaxRule.test_select_tax_rule_based_on_better_match`, `TestTaxRule.test_select_tax_rule_based_on_state_match`, `TestTaxRule.test_select_tax_rule_based_on_better_priority`, `TestTaxRule.test_select_tax_rule_based_cross_matching_keys`, `TestTaxRule.test_select_tax_rule_based_cross_partially_keys`

---

<a id="e-acc-price-tax-220"></a>

### E-ACC-PRICE-TAX-220 · Tax template resolution

`integration` · trigger `called-by:erpnext.accounts.party.set_taxes` · applies to Tax Rule · confidence high

The highest-ranked tax rule supplies its sales template if present and its purchase template otherwise. The lookup checks the `disabled` flag on the template type corresponding to the rule’s tax direction. If the flag equals 1, the lookup returns no template and does not try a lower-ranked rule. Otherwise it returns the selected name.

**Conditions**

- A highest-ranked rule exists.

**Steps**

1. The highest-ranked tax rule supplies its sales template if present and its purchase template otherwise.
2. The lookup checks the `disabled` flag on the template type corresponding to the rule’s tax direction.
3. If the flag equals 1, the lookup returns no template and does not try a lower-ranked rule.
4. Otherwise it returns the selected name.

**Evidence** [tax_rule.py L269–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L269-L275) `get_tax_template`

**Tests cited** `TestTaxRule.test_taxes_fetch_via_tax_rule`

---

<a id="e-acc-price-tax-221"></a>

### E-ACC-PRICE-TAX-221 · Scheme direction

`validation` · trigger `validate` · applies to Promotional Scheme · confidence high

The scheme is being validated. Require at least one trading direction. The server check accepts both directions together. When neither is enabled, require buying or selling.

**Conditions**

- The scheme is being validated.

**Refused when**

- When neither is enabled, require buying or selling.

**Evidence** [promotional_scheme.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L148-L150) `PromotionalScheme.validate`

---

<a id="e-acc-price-tax-222"></a>

### E-ACC-PRICE-TAX-222 · Scheme contents

`validation` · trigger `validate` · applies to Promotional Scheme · confidence high

A direction is present. Require at least one price or product slab, including disabled rows in the presence test. Then check applicability, overlaps, existing rule validity and mixed recursion in order.

**Conditions**

- A direction is present.

**Refused when**

- When both tables are empty, ask for a price or product slab.

**Evidence** [promotional_scheme.py L151–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L151-L157) `PromotionalScheme.validate`

---

<a id="e-acc-price-tax-223"></a>

### E-ACC-PRICE-TAX-223 · Scheme party list

`validation` · trigger `validate` · applies to Promotional Scheme · confidence high

A party dimension is selected. Require entries in the table named by the normalized applicability selection. Leave unrestricted schemes exempt. An empty selected table blocks saving and identifies the required dimension.

**Conditions**

- A party dimension is selected.

**Refused when**

- An empty selected table blocks saving and identifies the required dimension.

**Evidence** [promotional_scheme.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L159-L165) `PromotionalScheme.validate_applicable_for`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme_without_applicable_for`

---

<a id="e-acc-price-tax-224"></a>

### E-ACC-PRICE-TAX-224 · Cross-table slab check

`validation` · trigger `validate` · applies to Promotional Scheme · confidence high

The scheme is enabled and scope is not Transaction. Only enabled slabs participate. Combine price rows followed by product rows. Compare each row with every later row and stop at the first conflicting pair. Exempt disabled schemes and transaction scope. Identify the conflicting rows and tables and suggest changing ranges, priority or allowing stacking on both rows.

**Conditions**

- The scheme is enabled and scope is not Transaction. Only enabled slabs participate.

**Steps**

1. Combine price rows followed by product rows.
2. Compare each row with every later row and stop at the first conflicting pair.
3. Exempt disabled schemes and transaction scope.

**Refused when**

- Identify the conflicting rows and tables and suggest changing ranges, priority or allowing stacking on both rows.

**Evidence** [promotional_scheme.py L167–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L167-L187) `PromotionalScheme.validate_overlapping_slabs`

**Tests cited** `TestPromotionalScheme.test_overlapping_slabs_are_not_allowed`, `TestPromotionalScheme.test_price_and_product_slab_for_the_same_quantity`, `TestPromotionalScheme.test_overlapping_slabs_are_allowed_for_transaction`

---

<a id="e-acc-price-tax-225"></a>

### E-ACC-PRICE-TAX-225 · Slab intersection

`calculation` · trigger `validate of Promotional Scheme, through validate_overlapping_slabs` · applies to Promotional Scheme · confidence high

Integer priorities agree, stacking is not enabled on both, and neither warehouse nor price list distinguishes the pair. Require intersection on both quantity and amount. Convert bounds to floats, replacing a falsy upper bound with positive infinity. A shared endpoint counts. A failed guard or either disjoint interval prevents conflict.

**Conditions**

- Integer priorities agree, stacking is not enabled on both, and neither warehouse nor price list distinguishes the pair.

**Steps**

1. Require intersection on both quantity and amount.
2. Convert bounds to floats, replacing a falsy upper bound with positive infinity.
3. A shared endpoint counts.
4. A failed guard or either disjoint interval prevents conflict.

**Formula**

Overlap per dimension holds if the larger minimum ≤ the smaller effective maximum.

**Evidence** [promotional_scheme.py L308–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L308-L325) `are_slabs_conflicting`; [promotional_scheme.py L351–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L351-L353) `are_ranges_overlapping`

**Tests cited** `TestPromotionalScheme.test_overlapping_slabs_are_not_allowed`, `TestPromotionalScheme.test_price_and_product_slab_for_the_same_quantity`

---

<a id="e-acc-price-tax-226"></a>

### E-ACC-PRICE-TAX-226 · Warehouse separation

`validation` · trigger `called-by:are_slabs_conflicting` · applies to Promotional Scheme · confidence high

Both warehouses are populated and different. Read both cached nested-set intervals. Only a right edge strictly before the other left edge separates them. Identical, blank or ancestor-related warehouses cannot establish separation.

**Conditions**

- Both warehouses are populated and different.

**Steps**

1. Read both cached nested-set intervals.
2. Only a right edge strictly before the other left edge separates them.
3. Identical, blank or ancestor-related warehouses cannot establish separation.

**Evidence** [promotional_scheme.py L328–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L328-L334) `are_warehouses_distinct`

**Tests cited** `TestPromotionalScheme.test_blank_or_group_warehouse_overlaps_its_warehouses`

---

<a id="e-acc-price-tax-227"></a>

### E-ACC-PRICE-TAX-227 · Price list separation

`validation` · trigger `called-by:are_slabs_conflicting` · applies to Promotional Scheme · confidence high

The pair is still being compared for overlap. Normalize absent lists to blank. Equal lists never separate slabs. Different nonblank lists always do. With exactly one blank list require both discount modes to be Discount Percentage, defaulting an absent mode to that value. When that holds, the two slabs count as distinct and cannot conflict; with any other mode on either slab they are treated as sharing a price list. A slab without a `for_price_list` or `rate_or_discount` value (such as a product slab) counts as blank and Discount Percentage.

**Conditions**

- The pair is still being compared for overlap.

**Steps**

1. Normalize absent lists to blank.
2. Equal lists never separate slabs.
3. Different nonblank lists always do.
4. With exactly one blank list require both discount modes to be Discount Percentage, defaulting an absent mode to that value.

**Evidence** [promotional_scheme.py L337–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L337-L348) `are_price_lists_distinct`

**Tests cited** `TestPromotionalScheme.test_blank_price_list_overlaps_a_rate_slab`, `TestPromotionalScheme.test_price_list_price_slab_and_product_slab_for_the_same_quantity`

---

<a id="e-acc-price-tax-228"></a>

### E-ACC-PRICE-TAX-228 · Used applicability protection

`validation` · trigger `validate` · applies to Promotional Scheme · confidence high

An existing scheme has invalid generated rules and at least one is referenced by a Pricing Rule Detail with status below two. Check usage before deleting any invalid rules. New schemes and empty invalid sets skip the check. Cancelled detail alone does not activate this guard. Refuse a change affecting active transactions and recommend disabling the old scheme and creating another.

**Conditions**

- An existing scheme has invalid generated rules and at least one is referenced by a Pricing Rule Detail with status below two.

**Steps**

1. Check usage before deleting any invalid rules.
2. New schemes and empty invalid sets skip the check.
3. Cancelled detail alone does not activate this guard.

**Refused when**

- Refuse a change affecting active transactions and recommend disabling the old scheme and creating another.

**Evidence** [promotional_scheme.py L189–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L189-L206) `PromotionalScheme.validate_pricing_rules`; [promotional_scheme.py L356–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L356-L361) `raise_for_transaction_exists`

**Tests cited** `TestPromotionalScheme.test_change_applicable_for_in_promotional_scheme`

---

<a id="e-acc-price-tax-229"></a>

### E-ACC-PRICE-TAX-229 · Obsolete party rules

`integration` · trigger `validate and on_update of Promotional Scheme, through validate_pricing_rules` · applies to Promotional Scheme · confidence high

Only generated rules linked to this scheme qualify. With applicability set, select rules of a different dimension or with a selected dimension value outside the scheme’s list. Without applicability, select rules with any nonblank dimension. Treat stored null as blank and return names.

**Conditions**

- Only generated rules linked to this scheme qualify.

**Steps**

1. With applicability set, select rules of a different dimension or with a selected dimension value outside the scheme’s list.
2. Without applicability, select rules with any nonblank dimension.
3. Treat stored null as blank and return names.

**Evidence** [promotional_scheme.py L217–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L217-L236) `PromotionalScheme.get_invalid_pricing_rules`

**Tests cited** `TestPromotionalScheme.test_change_applicable_for_in_promotional_scheme`, `TestPromotionalScheme.test_change_applicable_for_values_in_promotional_scheme`

---

<a id="e-acc-price-tax-230"></a>

### E-ACC-PRICE-TAX-230 · Remove obsolete applicability

`state` · trigger `validate` · applies to Promotional Scheme · confidence high

An existing scheme has invalid rules and none has a detail below cancelled status. Delete each obsolete pricing rule through document deletion and announce the deleted names. Leave other rules alone.

**Conditions**

- An existing scheme has invalid rules and none has a detail below cancelled status.

**Refused when**

- An active detail blocks this deletion and the applicability change.

**Evidence** [promotional_scheme.py L189–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L189-L215) `PromotionalScheme.validate_pricing_rules`

**Tests cited** `TestPromotionalScheme.test_change_applicable_for_values_in_promotional_scheme`

---

<a id="e-acc-price-tax-231"></a>

### E-ACC-PRICE-TAX-231 · Regenerate after save

`automation` · trigger `on_update` · applies to Promotional Scheme · confidence high

The scheme update hook runs. Validate again, clean up removed slabs, then retrieve linked rules with current applicability in ascending creation order. Pass these or an empty mapping into regeneration.

**Conditions**

- The scheme update hook runs.

**Evidence** [promotional_scheme.py L238–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L238-L250) `PromotionalScheme.on_update`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`

---

<a id="e-acc-price-tax-232"></a>

### E-ACC-PRICE-TAX-232 · Retire removed slabs

`state` · trigger `on_update` · applies to Promotional Scheme · confidence high

A linked rule’s scheme row identifier no longer occurs in either slab table. Delete unreferenced rules even if disabled. For linked rules set the disable flag directly only when currently enabled. With no missing slabs skip link discovery.

**Conditions**

- A linked rule’s scheme row identifier no longer occurs in either slab table.

**Steps**

1. Delete unreferenced rules even if disabled.
2. For linked rules set the disable flag directly only when currently enabled.
3. With no missing slabs skip link discovery.

**Evidence** [promotional_scheme.py L252–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L252-L270) `PromotionalScheme.remove_pricing_rules_of_deleted_slabs`

**Tests cited** `TestPromotionalScheme.test_pricing_rule_of_removed_slab_is_deleted`, `TestPromotionalScheme.test_pricing_rule_of_removed_disabled_slab_is_deleted`, `TestPromotionalScheme.test_pricing_rule_of_removed_slab_used_in_transaction_is_disabled`, `TestPromotionalScheme.test_pricing_rule_of_removed_slab_used_in_cancelled_transaction_is_disabled`

---

<a id="e-acc-price-tax-233"></a>

### E-ACC-PRICE-TAX-233 · Link discovery for retirement

`integration` · trigger `on_update of Promotional Scheme, through remove_pricing_rules_of_deleted_slabs` · applies to Promotional Scheme · confidence high

There are candidate generated rules to retire. Enumerate link fields for Pricing Rule. Skip unknown singleton metadata. Read a singleton field directly, otherwise collect distinct field values among candidate names. Union all results without excluding cancelled records or custom links.

**Conditions**

- There are candidate generated rules to retire.

**Steps**

1. Enumerate link fields for Pricing Rule.
2. Skip unknown singleton metadata.
3. Read a singleton field directly, otherwise collect distinct field values among candidate names.
4. Union all results without excluding cancelled records or custom links.

**Porting notes**

- Cost scales with the number of link fields.

**Evidence** [promotional_scheme.py L364–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L364-L383) `get_linked_pricing_rules`

**Tests cited** `TestPromotionalScheme.test_pricing_rule_of_removed_slab_used_in_cancelled_transaction_is_disabled`, `TestPromotionalScheme.test_pricing_rule_of_removed_slab_used_in_coupon_code_is_disabled`, `TestPromotionalScheme.test_pricing_rule_of_removed_slab_used_in_a_custom_link_is_disabled`, `TestPromotionalScheme.test_pricing_rule_of_removed_slab_used_in_a_single_doctype_or_missing_doctype_link`

---

<a id="e-acc-price-tax-234"></a>

### E-ACC-PRICE-TAX-234 · Scheme recursion exclusion

`validation` · trigger `validate` · applies to Promotional Scheme · confidence high

Mixed conditions are enabled and product rows exist. Inspect every product slab for recursion, even a disabled slab. Without mixed conditions this test has no effect. Any recursive slab blocks saving as incompatible with mixed conditions.

**Conditions**

- Mixed conditions are enabled and product rows exist.

**Refused when**

- Any recursive slab blocks saving as incompatible with mixed conditions.

**Evidence** [promotional_scheme.py L272–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L272-L279) `PromotionalScheme.validate_mixed_with_recursion`

**Tests cited** `TestPromotionalScheme.test_validation_on_recurse_with_mixed_condition`

---

<a id="e-acc-price-tax-235"></a>

### E-ACC-PRICE-TAX-235 · Save generated documents

`state` · trigger `on_update` · applies to Promotional Scheme · confidence high

The update hook supplies existing rules, possibly empty. Index slab identifiers using the same growing list of rule names for each key. Build generated documents and validate each before persistence. Insert local documents and count them, save other documents and announce each update. Announce new count only when positive.

**Conditions**

- The update hook supplies existing rules, possibly empty.

**Steps**

1. Index slab identifiers using the same growing list of rule names for each key.
2. Build generated documents and validate each before persistence.
3. Insert local documents and count them, save other documents and announce each update.
4. Announce new count only when positive.

**Refused when**

- Any validation failure of a generated Pricing Rule stops the regeneration, so the scheme save fails with that rule's error.

**Evidence** [promotional_scheme.py L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L281-L301) `PromotionalScheme.update_pricing_rules`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`, `TestPromotionalScheme.test_promotional_scheme_without_applicable_for`

---

<a id="e-acc-price-tax-236"></a>

### E-ACC-PRICE-TAX-236 · Delete scheme dependents

`state` · trigger `on_trash` · applies to Promotional Scheme · confidence high

The scheme is being deleted. Request document deletion for every rule linked by scheme name. This path supplies no fallback to disabling when linked elsewhere.

**Conditions**

- The scheme is being deleted.

**Evidence** [promotional_scheme.py L303–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L303-L305) `PromotionalScheme.on_trash`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`, `TestPromotionalScheme.test_promotional_scheme_without_applicable_for`

---

<a id="e-acc-price-tax-237"></a>

### E-ACC-PRICE-TAX-237 · Slab traversal

`automation` · trigger `on_update of Promotional Scheme, through update_pricing_rules` · applies to Promotional Scheme · confidence high

A slab table is populated. Process price rows before product rows using their respective field lists. Default the existing-rule map to empty, derive scheme arguments and normalize applicability. Empty tables contribute no documents.

**Conditions**

- A slab table is populated.

**Steps**

1. Process price rows before product rows using their respective field lists.
2. Default the existing-rule map to empty, derive scheme arguments and normalize applicability.
3. Empty tables contribute no documents.

**Evidence** [promotional_scheme.py L386–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L386-L397) `get_pricing_rules`; [promotional_scheme.py L400–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L400-L407) `_get_pricing_rules`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`, `TestPromotionalScheme.test_pricing_rule_for_product_discount_slabs`

---

<a id="e-acc-price-tax-238"></a>

### E-ACC-PRICE-TAX-238 · One rule per slab and value

`automation` · trigger `on_update of Promotional Scheme, through update_pricing_rules` · applies to Promotional Scheme · confidence high

A scheme slab is visited with or without selected party values. Generate one document per selected value or one unrestricted document if none. Only for an indexed slab look up the first existing rule by slab identifier and, when applicable, dimension value. A missing match or unindexed slab supplies no existing name.

**Conditions**

- A scheme slab is visited with or without selected party values.

**Steps**

1. Generate one document per selected value or one unrestricted document if none.
2. Only for an indexed slab look up the first existing rule by slab identifier and, when applicable, dimension value.
3. A missing match or unindexed slab supplies no existing name.

**Porting notes**

- The lookup has no explicit sort or additional scheme filter.

**Evidence** [promotional_scheme.py L407–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L407-L446) `_get_pricing_rules`; [promotional_scheme.py L449–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L449-L460) `get_pricing_rule_docname`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`, `TestPromotionalScheme.test_promotional_scheme_without_applicable_for`, `TestPromotionalScheme.test_change_applicable_for_values_in_promotional_scheme`

---

<a id="e-acc-price-tax-239"></a>

### E-ACC-PRICE-TAX-239 · Scheme header propagation

`defaulting` · trigger `on_update of Promotional Scheme, through update_pricing_rules` · applies to Promotional Scheme · confidence high

Rules are being prepared for a scheme. Build arguments from scheme identity, application scope, mixing, accumulation, other targets, directions, applicability, dates, customer and supplier dimensions, territory, partner, campaign, company, currency and stacking. For the active dimension collect child values into a list. Copy all other named values directly.

**Conditions**

- Rules are being prepared for a scheme.

**Steps**

1. Build arguments from scheme identity, application scope, mixing, accumulation, other targets, directions, applicability, dates, customer and supplier dimensions, territory, partner, campaign, company, currency and stacking.
2. For the active dimension collect child values into a list.
3. Copy all other named values directly.

**Evidence** [promotional_scheme.py L14–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L14-L37) `<module>`; [promotional_scheme.py L505–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L505-L517) `get_args_for_pricing_rule`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`

---

<a id="e-acc-price-tax-240"></a>

### E-ACC-PRICE-TAX-240 · Prepare individual rule

`defaulting` · trigger `on_update of Promotional Scheme, through update_pricing_rules` · applies to Promotional Scheme · confidence high

One generated rule is needed. Load the named rule or create a fresh one. Set title to scheme name and copy the shared arguments. Replace the active dimension list only for a truthy individual value before applying slab fields.

**Conditions**

- One generated rule is needed.

**Steps**

1. Load the named rule or create a fresh one.
2. Set title to scheme name and copy the shared arguments.
3. Replace the active dimension list only for a truthy individual value before applying slab fields.

**Edge cases**

- For an existing generated rule the shared arguments and slab fields overwrite any manual edits to those fields; fields that are not copied keep their old values.

**Evidence** [promotional_scheme.py L463–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L463-L477) `prepare_pricing_rule`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`

---
