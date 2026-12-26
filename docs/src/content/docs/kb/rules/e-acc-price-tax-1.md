---
title: "E-ACC-PRICE-TAX: rules 001 to 120"
description: "Rule catalogue for Pricing rules, promotions, tax rules, tax templates and tax withholding, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Pricing rules, promotions, tax rules, tax templates and tax withholding](/kb/accounting/e-acc-price-tax/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-price-tax-001"></a>

### E-ACC-PRICE-TAX-001 · Applicable On Account lifecycle

`data-model` · trigger `validate` · applies to Applicable On Account · confidence high

Applicable On Account is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [applicable_on_account.py L9–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/applicable_on_account/applicable_on_account.py#L9-L23) `<module>`; [applicable_on_account.json L1–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/applicable_on_account/applicable_on_account.json#L1-L43) `<module>`

---

<a id="e-acc-price-tax-002"></a>

### E-ACC-PRICE-TAX-002 · Applicable On Account fields from `applicable_on_account`

`data-model` · trigger `validate` · applies to Applicable On Account · confidence high

The following field definitions apply to Applicable On Account. The Link field `applicable_on_account` uses `Account` and is required. The Check field `is_mandatory` defaults to `0`.

**Evidence** [applicable_on_account.py L9–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/applicable_on_account/applicable_on_account.py#L9-L23) `<module>`; [applicable_on_account.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/applicable_on_account/applicable_on_account.json#L12-L27) `<module>`

---

<a id="e-acc-price-tax-003"></a>

### E-ACC-PRICE-TAX-003 · Campaign Item lifecycle

`data-model` · trigger `validate` · applies to Campaign Item · confidence high

Campaign Item is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [campaign_item.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/campaign_item/campaign_item.py#L8-L21) `<module>`; [campaign_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/campaign_item/campaign_item.json#L1-L32) `<module>`

---

<a id="e-acc-price-tax-004"></a>

### E-ACC-PRICE-TAX-004 · Campaign Item fields from `campaign`

`data-model` · trigger `validate` · applies to Campaign Item · confidence high

The following field definitions apply to Campaign Item. The Link field `campaign` uses `UTM Campaign`.

**Evidence** [campaign_item.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/campaign_item/campaign_item.py#L8-L21) `<module>`; [campaign_item.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/campaign_item/campaign_item.json#L11-L17) `<module>`

---

<a id="e-acc-price-tax-005"></a>

### E-ACC-PRICE-TAX-005 · Coupon Code lifecycle

`data-model` · trigger `validate` · applies to Coupon Code · confidence high

Coupon Code is an independent document, enabled for import, tracked for changes. Its definition has no submission lifecycle of its own. The declared name comes from `coupon_name`. The form title shows `coupon_name`.

**Evidence** [coupon_code.py L11–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L11-L32) `<module>`; [coupon_code.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L1-L136) `<module>`; [coupon_code.json L137–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L137-L200) `<module>`

---

<a id="e-acc-price-tax-006"></a>

### E-ACC-PRICE-TAX-006 · Coupon Code role grants

`permission` · trigger `called-by:has_permission` · applies to Coupon Code · confidence high

The Coupon Code definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager, Accounts User, Sales Manager, Website Manager. The following roles have select access under this definition — Maintenance Manager, Maintenance User.

**Conditions**

- The access check uses the standard permissions for Coupon Code.

**Evidence** [coupon_code.py L11–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L11-L32) `<module>`; [coupon_code.json L137–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L137-L200) `<module>`

---

<a id="e-acc-price-tax-007"></a>

### E-ACC-PRICE-TAX-007 · Coupon Code fields from `coupon_name`

`data-model` · trigger `validate` · applies to Coupon Code · confidence high

The following field definitions apply to Coupon Code. The Data field `coupon_name` is required and must be unique. The Select field `coupon_type` offers `Promotional`, `Gift Card` and is required. The Link field `customer` uses `Customer` and is displayed when `coupon_type` is `Gift Card`. The Data field `coupon_code` must be unique, can be set only once, and is omitted on duplication. The Link field `pricing_rule` uses `Pricing Rule`, is displayed when `from_external_ecomm_platform` is unset, and is required when `from_external_ecomm_platform` is unset.

**Conditions**

- The Link field `customer` uses `Customer` and is displayed when `coupon_type` is `Gift Card`.
- The Link field `pricing_rule` uses `Pricing Rule`, is displayed when `from_external_ecomm_platform` is unset, and is required when `from_external_ecomm_platform` is unset.

**Evidence** [coupon_code.py L11–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L11-L32) `<module>`; [coupon_code.json L30–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L30-L73) `<module>`

---

<a id="e-acc-price-tax-008"></a>

### E-ACC-PRICE-TAX-008 · Coupon Code fields from `valid_from`

`data-model` · trigger `validate` · applies to Coupon Code · confidence high

The following field definitions apply to Coupon Code. The Date field `valid_from` is optional. The Date field `valid_upto` is optional. The Int field `maximum_use` is displayed when `coupon_type` is `Promotional`. The Int field `used` is read-only, is omitted on duplication, and defaults to `0`. The Text Editor field `description` is optional.

**Conditions**

- The Int field `maximum_use` is displayed when `coupon_type` is `Promotional`.

**Evidence** [coupon_code.py L11–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L11-L32) `<module>`; [coupon_code.json L79–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L79-L112) `<module>`

---

<a id="e-acc-price-tax-009"></a>

### E-ACC-PRICE-TAX-009 · Coupon Code fields from `amended_from`

`data-model` · trigger `validate` · applies to Coupon Code · confidence high

The following field definitions apply to Coupon Code. The Link field `amended_from` uses `Coupon Code`, is read-only, is omitted on duplication, and is hidden in print. The Check field `from_external_ecomm_platform` defaults to `0`.

**Evidence** [coupon_code.py L11–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.py#L11-L32) `<module>`; [coupon_code.json L113–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/coupon_code/coupon_code.json#L113-L127) `<module>`

---

<a id="e-acc-price-tax-010"></a>

### E-ACC-PRICE-TAX-010 · Item Tax Template lifecycle

`data-model` · trigger `validate` · applies to Item Tax Template · confidence high

Item Tax Template is an independent document, renameable, enabled for import, tracked for changes. Its definition has no submission lifecycle of its own. The form title shows `title`, and templates appear in global search.

**Evidence** [item_tax_template.py L10–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L10-L27) `<module>`; [item_tax_template.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.json#L1-L136) `<module>`; [item_tax_template.json L137–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.json#L137-L157) `<module>`

---

<a id="e-acc-price-tax-011"></a>

### E-ACC-PRICE-TAX-011 · Item Tax Template role grants

`permission` · trigger `called-by:has_permission` · applies to Item Tax Template · confidence high

The Item Tax Template definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager, Accounts Manager. The following roles have email, export, print, read, report, share access under this definition — Accounts User. The following roles have select access under this definition — Delivery Manager, Delivery User, Item Manager, Maintenance Manager, Maintenance User, Manufacturing Manager, Purchase Manager, Purchase User, Sales Manager, Sales User, Stock Manager, Stock User.

**Conditions**

- The access check uses the standard permissions for Item Tax Template.

**Evidence** [item_tax_template.py L10–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L10-L27) `<module>`; [item_tax_template.json L68–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.json#L68-L157) `<module>`

---

<a id="e-acc-price-tax-012"></a>

### E-ACC-PRICE-TAX-012 · Item Tax Template fields from `title`

`data-model` · trigger `validate` · applies to Item Tax Template · confidence high

The following field definitions apply to Item Tax Template. The Data field `title` is required and is omitted on duplication. The Table field `taxes` uses `Item Tax Template Detail` and is required. The Link field `company` uses `Company` and is required. The Check field `disabled` defaults to `0`.

**Evidence** [item_tax_template.py L10–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.py#L10-L27) `<module>`; [item_tax_template.json L21–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template/item_tax_template.json#L21-L59) `<module>`

---

<a id="e-acc-price-tax-013"></a>

### E-ACC-PRICE-TAX-013 · Item Tax Template Detail lifecycle

`data-model` · trigger `validate` · applies to Item Tax Template Detail · confidence high

Item Tax Template Detail is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [item_tax_template_detail.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template_detail/item_tax_template_detail.py#L8-L23) `<module>`; [item_tax_template_detail.json L1–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template_detail/item_tax_template_detail.json#L1-L51) `<module>`

---

<a id="e-acc-price-tax-014"></a>

### E-ACC-PRICE-TAX-014 · Item Tax Template Detail fields from `tax_type`

`data-model` · trigger `validate` · applies to Item Tax Template Detail · confidence high

The following field definitions apply to Item Tax Template Detail. The Link field `tax_type` uses `Account` and is required. The Float field `tax_rate` is read-only when `not_applicable` is set. The Check field `not_applicable` defaults to `0`.

**Conditions**

- The Float field `tax_rate` is read-only when `not_applicable` is set.

**Evidence** [item_tax_template_detail.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template_detail/item_tax_template_detail.py#L8-L23) `<module>`; [item_tax_template_detail.json L13–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template_detail/item_tax_template_detail.json#L13-L35) `<module>`

---

<a id="e-acc-price-tax-015"></a>

### E-ACC-PRICE-TAX-015 · Loyalty Point Entry lifecycle

`data-model` · trigger `validate` · applies to Loyalty Point Entry · confidence high

Loyalty Point Entry is an independent document, tracked for changes. Its definition has no submission lifecycle of its own. The definition sets `in_create`, which stops users from creating entries in the desk. The form title shows `customer`, and quick entry is enabled.

**Evidence** [loyalty_point_entry.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L12-L33) `<module>`; [loyalty_point_entry.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.json#L1-L136) `<module>`; [loyalty_point_entry.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.json#L135-L141) `<module>`

---

<a id="e-acc-price-tax-016"></a>

### E-ACC-PRICE-TAX-016 · Loyalty Point Entry role grants

`permission` · trigger `called-by:has_permission` · applies to Loyalty Point Entry · confidence high

The Loyalty Point Entry definition assigns permissions by role. The following roles have email, export, print, read, report access under this definition — Auditor, Accounts Manager, Accounts User.

**Conditions**

- The access check uses the standard permissions for Loyalty Point Entry.

**Evidence** [loyalty_point_entry.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L12-L33) `<module>`; [loyalty_point_entry.json L109–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.json#L109-L141) `<module>`

---

<a id="e-acc-price-tax-017"></a>

### E-ACC-PRICE-TAX-017 · Loyalty Point Entry fields from `loyalty_program`

`data-model` · trigger `validate` · applies to Loyalty Point Entry · confidence high

The following field definitions apply to Loyalty Point Entry. The Link field `loyalty_program` uses `Loyalty Program` and is required. The Data field `loyalty_program_tier` is optional. The Link field `customer` uses `Customer` and is required. The Link field `redeem_against` uses `Loyalty Point Entry`. The Int field `loyalty_points` is required.

**Evidence** [loyalty_point_entry.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L12-L33) `<module>`; [loyalty_point_entry.json L23–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.json#L23-L55) `<module>`

---

<a id="e-acc-price-tax-018"></a>

### E-ACC-PRICE-TAX-018 · Loyalty Point Entry fields from `purchase_amount`

`data-model` · trigger `validate` · applies to Loyalty Point Entry · confidence high

The following field definitions apply to Loyalty Point Entry. The Currency field `purchase_amount` is optional. The Date field `expiry_date` is required. The Date field `posting_date` is required. The Link field `company` uses `Company` and is required. The Link field `invoice_type` uses `DocType` and is required.

**Evidence** [loyalty_point_entry.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L12-L33) `<module>`; [loyalty_point_entry.json L56–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.json#L56-L87) `<module>`

---

<a id="e-acc-price-tax-019"></a>

### E-ACC-PRICE-TAX-019 · Loyalty Point Entry fields from `invoice`

`data-model` · trigger `validate` · applies to Loyalty Point Entry · confidence high

The following field definitions apply to Loyalty Point Entry. The Dynamic Link field `invoice` uses `invoice_type`. The Data field `discretionary_reason` is optional.

**Evidence** [loyalty_point_entry.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L12-L33) `<module>`; [loyalty_point_entry.json L88–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.json#L88-L99) `<module>`

**Tests cited** `TestLoyaltyPointEntry.test_add_loyalty_points_with_discretionary_reason`

---

<a id="e-acc-price-tax-020"></a>

### E-ACC-PRICE-TAX-020 · Loyalty Point Entry Redemption lifecycle

`data-model` · trigger `validate` · applies to Loyalty Point Entry Redemption · confidence high

Loyalty Point Entry Redemption is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [loyalty_point_entry_redemption.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry_redemption/loyalty_point_entry_redemption.py#L8-L23) `<module>`; [loyalty_point_entry_redemption.json L1–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry_redemption/loyalty_point_entry_redemption.json#L1-L45) `<module>`

---

<a id="e-acc-price-tax-021"></a>

### E-ACC-PRICE-TAX-021 · Loyalty Point Entry Redemption fields from `sales_invoice`

`data-model` · trigger `validate` · applies to Loyalty Point Entry Redemption · confidence high

The following field definitions apply to Loyalty Point Entry Redemption. The Data field `sales_invoice` is optional. The Date field `redemption_date` is optional. The Int field `redeemed_points` is optional.

**Evidence** [loyalty_point_entry_redemption.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry_redemption/loyalty_point_entry_redemption.py#L8-L23) `<module>`; [loyalty_point_entry_redemption.json L13–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry_redemption/loyalty_point_entry_redemption.json#L13-L30) `<module>`

---

<a id="e-acc-price-tax-022"></a>

### E-ACC-PRICE-TAX-022 · Loyalty Program lifecycle

`data-model` · trigger `validate` · applies to Loyalty Program · confidence high

Loyalty Program is an independent document, tracked for changes. Its definition has no submission lifecycle of its own. The declared name comes from `loyalty_program_name`. Quick entry is enabled.

**Evidence** [loyalty_program.py L12–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L12-L38) `<module>`; [loyalty_program.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.json#L1-L136) `<module>`; [loyalty_program.json L137–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.json#L137-L192) `<module>`

---

<a id="e-acc-price-tax-023"></a>

### E-ACC-PRICE-TAX-023 · Loyalty Program role grants

`permission` · trigger `called-by:has_permission` · applies to Loyalty Program · confidence high

The Loyalty Program definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager. The following roles have select access under this definition — Sales Master Manager, Sales User.

**Conditions**

- The access check uses the standard permissions for Loyalty Program.

**Evidence** [loyalty_program.py L12–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L12-L38) `<module>`; [loyalty_program.json L165–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.json#L165-L192) `<module>`

---

<a id="e-acc-price-tax-024"></a>

### E-ACC-PRICE-TAX-024 · Loyalty Program fields from `loyalty_program_name`

`data-model` · trigger `validate` · applies to Loyalty Program · confidence high

The following field definitions apply to Loyalty Program. The Data field `loyalty_program_name` is required and must be unique. The Select field `loyalty_program_type` offers `Single Tier Program`, `Multiple Tier Program`. The Date field `from_date` is required. The Date field `to_date` is optional. The Link field `customer_group` uses `Customer Group`.

**Evidence** [loyalty_program.py L12–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L12-L38) `<module>`; [loyalty_program.json L35–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.json#L35-L69) `<module>`

---

<a id="e-acc-price-tax-025"></a>

### E-ACC-PRICE-TAX-025 · Loyalty Program fields from `customer_territory`

`data-model` · trigger `validate` · applies to Loyalty Program · confidence high

The following field definitions apply to Loyalty Program. The Link field `customer_territory` uses `Territory`. The Check field `auto_opt_in` defaults to `0`. The Table field `collection_rules` uses `Loyalty Program Collection` and is required. The Float field `conversion_factor` is optional. The Int field `expiry_duration` is optional.

**Evidence** [loyalty_program.py L12–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L12-L38) `<module>`; [loyalty_program.json L70–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.json#L70-L109) `<module>`

---

<a id="e-acc-price-tax-026"></a>

### E-ACC-PRICE-TAX-026 · Loyalty Program fields from `expense_account`

`data-model` · trigger `validate` · applies to Loyalty Program · confidence high

The following field definitions apply to Loyalty Program. The Link field `expense_account` uses `Account`. The Link field `cost_center` uses `Cost Center`. The Link field `company` uses `Company`. The HTML field `loyalty_program_help` is optional. The Link field `project` uses `Project`.

**Evidence** [loyalty_program.py L12–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L12-L38) `<module>`; [loyalty_program.json L114–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.json#L114-L156) `<module>`

---

<a id="e-acc-price-tax-027"></a>

### E-ACC-PRICE-TAX-027 · Loyalty Program Collection lifecycle

`data-model` · trigger `validate` · applies to Loyalty Program Collection · confidence high

Loyalty Program Collection is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [loyalty_program_collection.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program_collection/loyalty_program_collection.py#L8-L23) `<module>`; [loyalty_program_collection.json L1–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program_collection/loyalty_program_collection.json#L1-L55) `<module>`

---

<a id="e-acc-price-tax-028"></a>

### E-ACC-PRICE-TAX-028 · Loyalty Program Collection fields from `tier_name`

`data-model` · trigger `validate` · applies to Loyalty Program Collection · confidence high

The following field definitions apply to Loyalty Program Collection. The Data field `tier_name` is required. The Currency field `min_spent` is optional. The Currency field `collection_factor` is required.

**Evidence** [loyalty_program_collection.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program_collection/loyalty_program_collection.py#L8-L23) `<module>`; [loyalty_program_collection.json L13–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program_collection/loyalty_program_collection.json#L13-L40) `<module>`

---

<a id="e-acc-price-tax-029"></a>

### E-ACC-PRICE-TAX-029 · Pricing Rule lifecycle

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

Pricing Rule is an independent document, renameable, enabled for import. Its definition has no submission lifecycle of its own. The selected naming series (`naming_series`) supplies the name. The form title shows `title`, and rules appear in global search.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L1-L136) `<module>`; [pricing_rule.json L137–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L137-L272) `<module>`; [pricing_rule.json L273–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L273-L408) `<module>`; [pricing_rule.json L409–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L409-L544) `<module>`; [pricing_rule.json L545–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L545-L680) `<module>`; [pricing_rule.json L681–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L681-L725) `<module>`

---

<a id="e-acc-price-tax-030"></a>

### E-ACC-PRICE-TAX-030 · Pricing Rule role grants

`permission` · trigger `called-by:has_permission` · applies to Pricing Rule · confidence high

The Pricing Rule definition assigns permissions by role. The following roles have create, delete, export, import, read, report, share, write access under this definition — Accounts Manager, System Manager. The following roles have create, delete, read, report, share, write access under this definition — Sales Manager, Purchase Manager, Website Manager.

**Conditions**

- The access check uses the standard permissions for Pricing Rule.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L668–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L668-L725) `<module>`

---

<a id="e-acc-price-tax-031"></a>

### E-ACC-PRICE-TAX-031 · Pricing Rule fields from `title`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Data field `title` is required and is omitted on duplication. The Check field `disable` defaults to `0`. The Select field `apply_on` offers `Item Code`, `Item Group`, `Brand`, `Transaction`, is required, and defaults to `Item Code`. The Select field `price_or_product_discount` offers `Price`, `Product` and is required. The Link field `warehouse` uses `Warehouse` and is displayed when `apply_on` is different from `Transaction`. The `warehouse` field has a search index.

**Conditions**

- The Link field `warehouse` uses `Warehouse` and is displayed when `apply_on` is different from `Transaction`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L106–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L106-L143) `<module>`

---

<a id="e-acc-price-tax-032"></a>

### E-ACC-PRICE-TAX-032 · Pricing Rule fields from `items`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Table field `items` uses `Pricing Rule Item Code` and is displayed when `apply_on` is `Item Code`. The Table field `item_groups` uses `Pricing Rule Item Group` and is displayed when `apply_on` is `Item Group`. The Table field `brands` uses `Pricing Rule Brand` and is displayed when `apply_on` is `Brand`. The Check field `mixed_conditions` defaults to `0` and is displayed when `apply_on` is different from `Transaction`. The Check field `is_cumulative` defaults to `0` and is displayed when `apply_on` is different from `Transaction`.

**Conditions**

- The Table field `items` uses `Pricing Rule Item Code` and is displayed when `apply_on` is `Item Code`.
- The Table field `item_groups` uses `Pricing Rule Item Group` and is displayed when `apply_on` is `Item Group`.
- The Table field `brands` uses `Pricing Rule Brand` and is displayed when `apply_on` is `Brand`.
- The Check field `mixed_conditions` defaults to `0` and is displayed when `apply_on` is different from `Transaction`.
- The Check field `is_cumulative` defaults to `0` and is displayed when `apply_on` is different from `Transaction`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L148–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L148-L183) `<module>`

---

<a id="e-acc-price-tax-033"></a>

### E-ACC-PRICE-TAX-033 · Pricing Rule fields from `coupon_code_based`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Check field `coupon_code_based` defaults to `0`. The Section Break field `section_break_18` is displayed when `apply_on` is different from `Transaction` and `mixed_conditions` is unset. The Select field `apply_rule_on_other` offers blank, `Item Code`, `Item Group`, `Brand`. The Link field `other_item_code` uses `Item` and is displayed when `apply_rule_on_other` is `Item Code`. The Link field `other_item_group` uses `Item Group` and is displayed when `apply_rule_on_other` is `Item Group`.

**Conditions**

- The Section Break field `section_break_18` is displayed when `apply_on` is different from `Transaction` and `mixed_conditions` is unset.
- The Link field `other_item_code` uses `Item` and is displayed when `apply_rule_on_other` is `Item Code`.
- The Link field `other_item_group` uses `Item Group` and is displayed when `apply_rule_on_other` is `Item Group`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L184–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L184-L220) `<module>`

---

<a id="e-acc-price-tax-034"></a>

### E-ACC-PRICE-TAX-034 · Pricing Rule fields from `other_brand`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Link field `other_brand` uses `Brand` and is displayed when `apply_rule_on_other` is `Brand`. The Check field `selling` defaults to `0`. The Check field `buying` defaults to `0`. The Select field `applicable_for` offers blank, `Customer`, `Customer Group`, `Territory`, `Sales Partner`, `Campaign`, `Supplier`, `Supplier Group` and is displayed when `buying` is set or `selling` is set. The Link field `customer` uses `Customer` and is displayed when `applicable_for` is `Customer`.

**Conditions**

- The Link field `other_brand` uses `Brand` and is displayed when `apply_rule_on_other` is `Brand`.
- The Select field `applicable_for` offers blank, `Customer`, `Customer Group`, `Territory`, `Sales Partner`, `Campaign`, `Supplier`, `Supplier Group` and is displayed when `buying` is set or `selling` is set.
- The Link field `customer` uses `Customer` and is displayed when `applicable_for` is `Customer`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L221–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L221-L262) `<module>`

---

<a id="e-acc-price-tax-035"></a>

### E-ACC-PRICE-TAX-035 · Pricing Rule fields from `customer_group`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Link field `customer_group` uses `Customer Group` and is displayed when `applicable_for` is `Customer Group`. The Link field `territory` uses `Territory` and is displayed when `applicable_for` is `Territory`. The Link field `sales_partner` uses `Sales Partner` and is displayed when `applicable_for` is `Sales Partner`. The Link field `campaign` uses `UTM Campaign` and is displayed when `applicable_for` is `Campaign`. The Link field `supplier` uses `Supplier` and is displayed when `applicable_for` is `Supplier`.

**Conditions**

- The Link field `customer_group` uses `Customer Group` and is displayed when `applicable_for` is `Customer Group`.
- The Link field `territory` uses `Territory` and is displayed when `applicable_for` is `Territory`.
- The Link field `sales_partner` uses `Sales Partner` and is displayed when `applicable_for` is `Sales Partner`.
- The Link field `campaign` uses `UTM Campaign` and is displayed when `applicable_for` is `Campaign`.
- The Link field `supplier` uses `Supplier` and is displayed when `applicable_for` is `Supplier`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L263–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L263-L297) `<module>`

---

<a id="e-acc-price-tax-036"></a>

### E-ACC-PRICE-TAX-036 · Pricing Rule fields from `supplier_group`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Link field `supplier_group` uses `Supplier Group` and is displayed when `applicable_for` is `Supplier Group`. The Float field `min_qty` is optional. The Float field `max_qty` is optional. The Currency field `min_amt` uses `currency` and defaults to `0`. The Currency field `max_amt` uses `currency` and defaults to `0`.

**Conditions**

- The Link field `supplier_group` uses `Supplier Group` and is displayed when `applicable_for` is `Supplier Group`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L298–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L298-L337) `<module>`

---

<a id="e-acc-price-tax-037"></a>

### E-ACC-PRICE-TAX-037 · Pricing Rule fields from `valid_from`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Date field `valid_from` defaults to `Today`. The Date field `valid_upto` is optional. The Link field `company` uses `Company` and remembers the last selection. The Link field `currency` uses `Currency`, is required, and is hidden in print. The Select field `margin_type` offers blank, `Percentage`, `Amount` and defaults to `Percentage`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L343–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L343-L384) `<module>`

---

<a id="e-acc-price-tax-038"></a>

### E-ACC-PRICE-TAX-038 · Pricing Rule fields from `margin_rate_or_amount`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Float field `margin_rate_or_amount` defaults to `0` and is displayed when `margin_type` is set. The Section Break field `price_discount_scheme_section` is displayed when `price_or_product_discount` is `Price`. The Select field `rate_or_discount` offers blank, `Rate`, `Discount Percentage`, `Discount Amount` and defaults to `Discount Percentage`. The Select field `apply_discount_on` offers `Grand Total`, `Net Total`, defaults to `Grand Total`, and is displayed when `apply_on` is `Transaction` and `rate_or_discount` is different from `Rate`. The Currency field `rate` uses `currency`, defaults to `0`, and is displayed when `rate_or_discount` is `Rate`.

**Conditions**

- The Float field `margin_rate_or_amount` defaults to `0` and is displayed when `margin_type` is set.
- The Section Break field `price_discount_scheme_section` is displayed when `price_or_product_discount` is `Price`.
- The Select field `apply_discount_on` offers `Grand Total`, `Net Total`, defaults to `Grand Total`, and is displayed when `apply_on` is `Transaction` and `rate_or_discount` is different from `Rate`.
- The Currency field `rate` uses `currency`, defaults to `0`, and is displayed when `rate_or_discount` is `Rate`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L389–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L389-L428) `<module>`

---

<a id="e-acc-price-tax-039"></a>

### E-ACC-PRICE-TAX-039 · Pricing Rule fields from `discount_amount`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Currency field `discount_amount` uses `currency`, defaults to `0`, and is displayed when `rate_or_discount` is `Discount Amount`. The Float field `discount_percentage` is displayed when `rate_or_discount` is `Discount Percentage`. The Link field `for_price_list` uses `Price List` and is displayed when `rate_or_discount` is different from `Rate`. The Section Break field `product_discount_scheme_section` is displayed when `price_or_product_discount` is `Product`. The Check field `same_item` defaults to `0` and is displayed when `mixed_conditions` is unset and `apply_on` is different from `Transaction`.

**Conditions**

- The Currency field `discount_amount` uses `currency`, defaults to `0`, and is displayed when `rate_or_discount` is `Discount Amount`.
- The Float field `discount_percentage` is displayed when `rate_or_discount` is `Discount Percentage`.
- The Link field `for_price_list` uses `Price List` and is displayed when `rate_or_discount` is different from `Rate`.
- The Section Break field `product_discount_scheme_section` is displayed when `price_or_product_discount` is `Product`.
- The Check field `same_item` defaults to `0` and is displayed when `mixed_conditions` is unset and `apply_on` is different from `Transaction`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L429–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L429-L462) `<module>`

---

<a id="e-acc-price-tax-040"></a>

### E-ACC-PRICE-TAX-040 · Pricing Rule fields from `free_item`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Link field `free_item` uses `Item` and is displayed when `same_item` is unset or `apply_on` is `Transaction` or `mixed_conditions` is set. The Float field `free_qty` defaults to `0`. The Link field `free_item_uom` uses `UOM`. The Currency field `free_item_rate` is optional. The Percent field `threshold_percentage` is optional.

**Conditions**

- The Link field `free_item` uses `Item` and is displayed when `same_item` is unset or `apply_on` is `Transaction` or `mixed_conditions` is set.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L463–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L463-L499) `<module>`

---

<a id="e-acc-price-tax-041"></a>

### E-ACC-PRICE-TAX-041 · Pricing Rule fields from `priority`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Select field `priority` offers blank, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20` and is displayed when `has_priority` is set. The Check field `apply_multiple_pricing_rules` defaults to `0`. The Check field `apply_discount_on_rate` defaults to `0` and is displayed when `apply_multiple_pricing_rules` is enabled and `rate_or_discount` is `Discount Percentage`. The Check field `validate_applied_rule` defaults to `0` and is displayed when `price_or_product_discount` is `Price`. The Small Text field `rule_description` is displayed when `validate_applied_rule` is set.

**Conditions**

- The Select field `priority` offers blank, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20` and is displayed when `has_priority` is set.
- The Check field `apply_discount_on_rate` defaults to `0` and is displayed when `apply_multiple_pricing_rules` is enabled and `rate_or_discount` is `Discount Percentage`.
- The Check field `validate_applied_rule` defaults to `0` and is displayed when `price_or_product_discount` is `Price`.
- The Small Text field `rule_description` is displayed when `validate_applied_rule` is set.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L500–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L500-L538) `<module>`

---

<a id="e-acc-price-tax-042"></a>

### E-ACC-PRICE-TAX-042 · Pricing Rule fields from `pricing_rule_help`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The HTML field `pricing_rule_help` is optional. The Data field `promotional_scheme_id` is read-only, is hidden, is omitted on duplication, and is hidden in print. The Link field `promotional_scheme` uses `Promotional Scheme`, is read-only, is omitted on duplication, and is hidden in print. The Code field `condition` uses `PythonExpression`. The Check field `is_recursive` defaults to `0`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L545–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L545-L591) `<module>`

---

<a id="e-acc-price-tax-043"></a>

### E-ACC-PRICE-TAX-043 · Pricing Rule fields from `naming_series`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Select field `naming_series` offers `PRLE-.####` and defaults to `PRLE-.####`. The Check field `round_free_qty` defaults to `0`. The Float field `recurse_for` is displayed when `is_recursive` is set and is required when `is_recursive` is set. The Float field `apply_recursion_over` defaults to `0` and is displayed when `is_recursive` is set. The Check field `has_priority` defaults to `0`.

**Conditions**

- The Float field `recurse_for` is displayed when `is_recursive` is set and is required when `is_recursive` is set.
- The Float field `apply_recursion_over` defaults to `0` and is displayed when `is_recursive` is set.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L592–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L592-L650) `<module>`

---

<a id="e-acc-price-tax-044"></a>

### E-ACC-PRICE-TAX-044 · Pricing Rule fields from `dont_enforce_free_item_qty`

`data-model` · trigger `validate` · applies to Pricing Rule · confidence high

The following field definitions apply to Pricing Rule. The Check field `dont_enforce_free_item_qty` defaults to `0` and is displayed when `price_or_product_discount` is `Product`.

**Conditions**

- The Check field `dont_enforce_free_item_qty` defaults to `0` and is displayed when `price_or_product_discount` is `Product`.

**Evidence** [pricing_rule.py L71–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L71-L179) `<module>`; [pricing_rule.json L651–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.json#L651-L657) `<module>`

---

<a id="e-acc-price-tax-045"></a>

### E-ACC-PRICE-TAX-045 · Pricing Rule Brand lifecycle

`data-model` · trigger `validate` · applies to Pricing Rule Brand · confidence high

Pricing Rule Brand is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [pricing_rule_brand.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_brand/pricing_rule_brand.py#L8-L22) `<module>`; [pricing_rule_brand.json L1–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_brand/pricing_rule_brand.json#L1-L42) `<module>`

---

<a id="e-acc-price-tax-046"></a>

### E-ACC-PRICE-TAX-046 · Pricing Rule Brand fields from `brand`

`data-model` · trigger `validate` · applies to Pricing Rule Brand · confidence high

The following field definitions apply to Pricing Rule Brand. The Link field `brand` uses `Brand` and is displayed when the parent `apply_on` is `Brand`. The Link field `uom` uses `UOM`. The `brand` field has a search index.

**Conditions**

- The Link field `brand` uses `Brand` and is displayed when the parent `apply_on` is `Brand`.

**Evidence** [pricing_rule_brand.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_brand/pricing_rule_brand.py#L8-L22) `<module>`; [pricing_rule_brand.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_brand/pricing_rule_brand.json#L12-L27) `<module>`

---

<a id="e-acc-price-tax-047"></a>

### E-ACC-PRICE-TAX-047 · Pricing Rule Detail lifecycle

`data-model` · trigger `validate` · applies to Pricing Rule Detail · confidence high

Pricing Rule Detail is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [pricing_rule_detail.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_detail/pricing_rule_detail.py#L8-L26) `<module>`; [pricing_rule_detail.json L1–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_detail/pricing_rule_detail.json#L1-L75) `<module>`

---

<a id="e-acc-price-tax-048"></a>

### E-ACC-PRICE-TAX-048 · Pricing Rule Detail fields from `pricing_rule`

`data-model` · trigger `validate` · applies to Pricing Rule Detail · confidence high

The following field definitions apply to Pricing Rule Detail. The Link field `pricing_rule` uses `Pricing Rule` and is read-only. The Data field `item_code` is read-only. The Data field `margin_type` is read-only and is hidden. The Data field `rate_or_discount` is read-only and is hidden. The Data field `child_docname` is read-only, is hidden, is omitted on duplication, and is hidden in print.

**Evidence** [pricing_rule_detail.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_detail/pricing_rule_detail.py#L8-L26) `<module>`; [pricing_rule_detail.json L16–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_detail/pricing_rule_detail.json#L16-L53) `<module>`

---

<a id="e-acc-price-tax-049"></a>

### E-ACC-PRICE-TAX-049 · Pricing Rule Detail fields from `rule_applied`

`data-model` · trigger `validate` · applies to Pricing Rule Detail · confidence high

The following field definitions apply to Pricing Rule Detail. The Check field `rule_applied` is read-only and defaults to `1`.

**Evidence** [pricing_rule_detail.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_detail/pricing_rule_detail.py#L8-L26) `<module>`; [pricing_rule_detail.json L54–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_detail/pricing_rule_detail.json#L54-L60) `<module>`

---

<a id="e-acc-price-tax-050"></a>

### E-ACC-PRICE-TAX-050 · Pricing Rule Item Code lifecycle

`data-model` · trigger `validate` · applies to Pricing Rule Item Code · confidence high

Pricing Rule Item Code is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [pricing_rule_item_code.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_code/pricing_rule_item_code.py#L8-L22) `<module>`; [pricing_rule_item_code.json L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_code/pricing_rule_item_code.json#L1-L41) `<module>`

---

<a id="e-acc-price-tax-051"></a>

### E-ACC-PRICE-TAX-051 · Pricing Rule Item Code fields from `item_code`

`data-model` · trigger `validate` · applies to Pricing Rule Item Code · confidence high

The following field definitions apply to Pricing Rule Item Code. The Link field `item_code` uses `Item` and is displayed when the parent `apply_on` is `Item Code`. The Link field `uom` uses `UOM`. The `item_code` field has a search index.

**Conditions**

- The Link field `item_code` uses `Item` and is displayed when the parent `apply_on` is `Item Code`.

**Evidence** [pricing_rule_item_code.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_code/pricing_rule_item_code.py#L8-L22) `<module>`; [pricing_rule_item_code.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_code/pricing_rule_item_code.json#L12-L27) `<module>`

---

<a id="e-acc-price-tax-052"></a>

### E-ACC-PRICE-TAX-052 · Pricing Rule Item Group lifecycle

`data-model` · trigger `validate` · applies to Pricing Rule Item Group · confidence high

Pricing Rule Item Group is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [pricing_rule_item_group.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_group/pricing_rule_item_group.py#L8-L22) `<module>`; [pricing_rule_item_group.json L1–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_group/pricing_rule_item_group.json#L1-L42) `<module>`

---

<a id="e-acc-price-tax-053"></a>

### E-ACC-PRICE-TAX-053 · Pricing Rule Item Group fields from `item_group`

`data-model` · trigger `validate` · applies to Pricing Rule Item Group · confidence high

The following field definitions apply to Pricing Rule Item Group. The Link field `item_group` uses `Item Group` and is displayed when the parent `apply_on` is `Item Group`. The Link field `uom` uses `UOM`. The `item_group` field has a search index.

**Conditions**

- The Link field `item_group` uses `Item Group` and is displayed when the parent `apply_on` is `Item Group`.

**Evidence** [pricing_rule_item_group.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_group/pricing_rule_item_group.py#L8-L22) `<module>`; [pricing_rule_item_group.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule_item_group/pricing_rule_item_group.json#L12-L27) `<module>`

---

<a id="e-acc-price-tax-054"></a>

### E-ACC-PRICE-TAX-054 · Promotional Scheme lifecycle

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

Promotional Scheme is an independent document, renameable, enabled for import, tracked for changes. Its definition has no submission lifecycle of its own. The user supplies the name at the prompt.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L1-L136) `<module>`; [promotional_scheme.json L137–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L137-L272) `<module>`; [promotional_scheme.json L273–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L273-L345) `<module>`

---

<a id="e-acc-price-tax-055"></a>

### E-ACC-PRICE-TAX-055 · Promotional Scheme role grants

`permission` · trigger `called-by:has_permission` · applies to Promotional Scheme · confidence high

The Promotional Scheme definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager, Accounts Manager, Sales Manager, Accounts User.

**Conditions**

- The access check uses the standard permissions for Promotional Scheme.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L291–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L291-L345) `<module>`

---

<a id="e-acc-price-tax-056"></a>

### E-ACC-PRICE-TAX-056 · Promotional Scheme fields from `apply_on`

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

The following field definitions apply to Promotional Scheme. The Select field `apply_on` offers blank, `Item Code`, `Item Group`, `Brand`, `Transaction`, is required, and defaults to `Item Code`. The Check field `disable` defaults to `0`. The Table field `items` uses `Pricing Rule Item Code` and is displayed when `apply_on` is `Item Code`. The Table field `item_groups` uses `Pricing Rule Item Group` and is displayed when `apply_on` is `Item Group`. The Table field `brands` uses `Pricing Rule Brand` and is displayed when `apply_on` is `Brand`.

**Conditions**

- The Table field `items` uses `Pricing Rule Item Code` and is displayed when `apply_on` is `Item Code`.
- The Table field `item_groups` uses `Pricing Rule Item Group` and is displayed when `apply_on` is `Item Group`.
- The Table field `brands` uses `Pricing Rule Brand` and is displayed when `apply_on` is `Brand`.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L56–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L56-L95) `<module>`

---

<a id="e-acc-price-tax-057"></a>

### E-ACC-PRICE-TAX-057 · Promotional Scheme fields from `mixed_conditions`

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

The following field definitions apply to Promotional Scheme. The Check field `mixed_conditions` defaults to `0` and is displayed when `apply_on` is different from `Transaction`. The Check field `is_cumulative` defaults to `0` and is displayed when `apply_on` is different from `Transaction`. The Select field `apply_rule_on_other` offers blank, `Item Code`, `Item Group`, `Brand`. The Link field `other_item_code` uses `Item` and is displayed when `apply_rule_on_other` is `Item Code`. The Link field `other_item_group` uses `Item Group` and is displayed when `apply_rule_on_other` is `Item Group`.

**Conditions**

- The Check field `mixed_conditions` defaults to `0` and is displayed when `apply_on` is different from `Transaction`.
- The Check field `is_cumulative` defaults to `0` and is displayed when `apply_on` is different from `Transaction`.
- The Link field `other_item_code` uses `Item` and is displayed when `apply_rule_on_other` is `Item Code`.
- The Link field `other_item_group` uses `Item Group` and is displayed when `apply_rule_on_other` is `Item Group`.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L96–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L96-L139) `<module>`

---

<a id="e-acc-price-tax-058"></a>

### E-ACC-PRICE-TAX-058 · Promotional Scheme fields from `other_brand`

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

The following field definitions apply to Promotional Scheme. The Link field `other_brand` uses `Brand` and is displayed when `apply_rule_on_other` is `Brand`. The Check field `selling` defaults to `0`. The Check field `buying` defaults to `0`. The Select field `applicable_for` offers blank, `Customer`, `Customer Group`, `Territory`, `Sales Partner`, `Campaign`, `Supplier`, `Supplier Group` and is displayed when `buying` is set or `selling` is set. The Table MultiSelect field `customer` uses `Customer Item` and is displayed when `applicable_for` is `Customer`.

**Conditions**

- The Link field `other_brand` uses `Brand` and is displayed when `apply_rule_on_other` is `Brand`.
- The Select field `applicable_for` offers blank, `Customer`, `Customer Group`, `Territory`, `Sales Partner`, `Campaign`, `Supplier`, `Supplier Group` and is displayed when `buying` is set or `selling` is set.
- The Table MultiSelect field `customer` uses `Customer Item` and is displayed when `applicable_for` is `Customer`.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L140–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L140-L182) `<module>`

---

<a id="e-acc-price-tax-059"></a>

### E-ACC-PRICE-TAX-059 · Promotional Scheme fields from `customer_group`

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

The following field definitions apply to Promotional Scheme. The Table MultiSelect field `customer_group` uses `Customer Group Item` and is displayed when `applicable_for` is `Customer Group`. The Table MultiSelect field `territory` uses `Territory Item` and is displayed when `applicable_for` is `Territory`. The Table MultiSelect field `sales_partner` uses `Sales Partner Item` and is displayed when `applicable_for` is `Sales Partner`. The Table MultiSelect field `campaign` uses `Campaign Item` and is displayed when `applicable_for` is `Campaign`. The Table MultiSelect field `supplier` uses `Supplier Item` and is displayed when `applicable_for` is `Supplier`.

**Conditions**

- The Table MultiSelect field `customer_group` uses `Customer Group Item` and is displayed when `applicable_for` is `Customer Group`.
- The Table MultiSelect field `territory` uses `Territory Item` and is displayed when `applicable_for` is `Territory`.
- The Table MultiSelect field `sales_partner` uses `Sales Partner Item` and is displayed when `applicable_for` is `Sales Partner`.
- The Table MultiSelect field `campaign` uses `Campaign Item` and is displayed when `applicable_for` is `Campaign`.
- The Table MultiSelect field `supplier` uses `Supplier Item` and is displayed when `applicable_for` is `Supplier`.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L183–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L183-L217) `<module>`

---

<a id="e-acc-price-tax-060"></a>

### E-ACC-PRICE-TAX-060 · Promotional Scheme fields from `supplier_group`

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

The following field definitions apply to Promotional Scheme. The Table MultiSelect field `supplier_group` uses `Supplier Group Item` and is displayed when `applicable_for` is `Supplier Group`. The Date field `valid_from` defaults to `Today`. The Date field `valid_upto` is optional. The Link field `company` uses `Company` and is required. The Link field `currency` uses `Currency`.

**Conditions**

- The Table MultiSelect field `supplier_group` uses `Supplier Group Item` and is displayed when `applicable_for` is `Supplier Group`.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L218–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L218-L258) `<module>`

---

<a id="e-acc-price-tax-061"></a>

### E-ACC-PRICE-TAX-061 · Promotional Scheme fields from `price_discount_slabs`

`data-model` · trigger `validate` · applies to Promotional Scheme · confidence high

The following field definitions apply to Promotional Scheme. The Table field `price_discount_slabs` uses `Promotional Scheme Price Discount` and allows bulk editing. The Table field `product_discount_slabs` uses `Promotional Scheme Product Discount` and allows bulk editing.

**Evidence** [promotional_scheme.py L80–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L80-L146) `<module>`; [promotional_scheme.json L264–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L264-L282) `<module>`

---

<a id="e-acc-price-tax-062"></a>

### E-ACC-PRICE-TAX-062 · Promotional Scheme Price Discount lifecycle

`data-model` · trigger `validate` · applies to Promotional Scheme Price Discount · confidence high

Promotional Scheme Price Discount is a child row. Its definition has no submission lifecycle of its own.

**Evidence** [promotional_scheme_price_discount.py L8–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.py#L8-L59) `<module>`; [promotional_scheme_price_discount.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.json#L1-L136) `<module>`; [promotional_scheme_price_discount.json L137–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.json#L137-L189) `<module>`

---

<a id="e-acc-price-tax-063"></a>

### E-ACC-PRICE-TAX-063 · Promotional Scheme Price Discount fields from `disable`

`data-model` · trigger `validate` · applies to Promotional Scheme Price Discount · confidence high

The following field definitions apply to Promotional Scheme Price Discount. The Check field `disable` defaults to `0`. The Small Text field `rule_description` is required and is omitted on duplication. The Float field `min_qty` defaults to `0`. The Float field `max_qty` defaults to `0`. The Currency field `min_amount` defaults to `0`.

**Evidence** [promotional_scheme_price_discount.py L8–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.py#L8-L59) `<module>`; [promotional_scheme_price_discount.json L34–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.json#L34-L81) `<module>`

---

<a id="e-acc-price-tax-064"></a>

### E-ACC-PRICE-TAX-064 · Promotional Scheme Price Discount fields from `max_amount`

`data-model` · trigger `validate` · applies to Promotional Scheme Price Discount · confidence high

The following field definitions apply to Promotional Scheme Price Discount. The Currency field `max_amount` defaults to `0`. The Select field `rate_or_discount` offers blank, `Rate`, `Discount Percentage`, `Discount Amount` and defaults to `Discount Percentage`. The Currency field `rate` is displayed when `rate_or_discount` is `Rate`. The Currency field `discount_amount` is displayed when `rate_or_discount` is `Discount Amount`. The Float field `discount_percentage` is displayed when `rate_or_discount` is `Discount Percentage`.

**Conditions**

- The Currency field `rate` is displayed when `rate_or_discount` is `Rate`.
- The Currency field `discount_amount` is displayed when `rate_or_discount` is `Discount Amount`.
- The Float field `discount_percentage` is displayed when `rate_or_discount` is `Discount Percentage`.

**Evidence** [promotional_scheme_price_discount.py L8–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.py#L8-L59) `<module>`; [promotional_scheme_price_discount.json L82–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.json#L82-L123) `<module>`

---

<a id="e-acc-price-tax-065"></a>

### E-ACC-PRICE-TAX-065 · Promotional Scheme Price Discount fields from `for_price_list`

`data-model` · trigger `validate` · applies to Promotional Scheme Price Discount · confidence high

The following field definitions apply to Promotional Scheme Price Discount. The Link field `for_price_list` uses `Price List` and is displayed when `rate_or_discount` is different from `Rate`. The Link field `warehouse` uses `Warehouse`. The Percent field `threshold_percentage` is optional. The Check field `validate_applied_rule` defaults to `0`. The Select field `priority` offers blank, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`.

**Conditions**

- The Link field `for_price_list` uses `Price List` and is displayed when `rate_or_discount` is different from `Rate`.

**Evidence** [promotional_scheme_price_discount.py L8–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.py#L8-L59) `<module>`; [promotional_scheme_price_discount.json L124–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.json#L124-L161) `<module>`

---

<a id="e-acc-price-tax-066"></a>

### E-ACC-PRICE-TAX-066 · Promotional Scheme Price Discount fields from `apply_multiple_pricing_rules`

`data-model` · trigger `validate` · applies to Promotional Scheme Price Discount · confidence high

The following field definitions apply to Promotional Scheme Price Discount. The Check field `apply_multiple_pricing_rules` defaults to `0` and is displayed when `priority` is set. The Check field `apply_discount_on_rate` defaults to `0` and is displayed when `apply_multiple_pricing_rules` is enabled and `rate_or_discount` is `Discount Percentage` or `Discount Amount`.

**Conditions**

- The Check field `apply_multiple_pricing_rules` defaults to `0` and is displayed when `priority` is set.
- The Check field `apply_discount_on_rate` defaults to `0` and is displayed when `apply_multiple_pricing_rules` is enabled and `rate_or_discount` is `Discount Percentage` or `Discount Amount`.

**Evidence** [promotional_scheme_price_discount.py L8–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.py#L8-L59) `<module>`; [promotional_scheme_price_discount.json L162–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_price_discount/promotional_scheme_price_discount.json#L162-L175) `<module>`

---

<a id="e-acc-price-tax-067"></a>

### E-ACC-PRICE-TAX-067 · Promotional Scheme Product Discount lifecycle

`data-model` · trigger `validate` · applies to Promotional Scheme Product Discount · confidence high

Promotional Scheme Product Discount is a child row. Its definition has no submission lifecycle of its own.

**Evidence** [promotional_scheme_product_discount.py L8–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.py#L8-L61) `<module>`; [promotional_scheme_product_discount.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.json#L1-L136) `<module>`; [promotional_scheme_product_discount.json L137–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.json#L137-L205) `<module>`

---

<a id="e-acc-price-tax-068"></a>

### E-ACC-PRICE-TAX-068 · Promotional Scheme Product Discount fields from `disable`

`data-model` · trigger `validate` · applies to Promotional Scheme Product Discount · confidence high

The following field definitions apply to Promotional Scheme Product Discount. The Check field `disable` defaults to `0`. The Small Text field `rule_description` is required and is omitted on duplication. The Float field `min_qty` defaults to `0`. The Float field `max_qty` defaults to `0`. The Currency field `min_amount` defaults to `0`.

**Evidence** [promotional_scheme_product_discount.py L8–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.py#L8-L61) `<module>`; [promotional_scheme_product_discount.json L36–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.json#L36-L81) `<module>`

---

<a id="e-acc-price-tax-069"></a>

### E-ACC-PRICE-TAX-069 · Promotional Scheme Product Discount fields from `max_amount`

`data-model` · trigger `validate` · applies to Promotional Scheme Product Discount · confidence high

The following field definitions apply to Promotional Scheme Product Discount. The Currency field `max_amount` defaults to `0`. The Check field `same_item` defaults to `0` and is displayed when the parent `mixed_conditions` is unset. The Link field `free_item` uses `Item` and is displayed when `same_item` is unset or the parent `mixed_conditions` is set. The Float field `free_qty` is optional. The Link field `free_item_uom` uses `UOM`.

**Conditions**

- The Check field `same_item` defaults to `0` and is displayed when the parent `mixed_conditions` is unset.
- The Link field `free_item` uses `Item` and is displayed when `same_item` is unset or the parent `mixed_conditions` is set.

**Evidence** [promotional_scheme_product_discount.py L8–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.py#L8-L61) `<module>`; [promotional_scheme_product_discount.json L82–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.json#L82-L124) `<module>`

---

<a id="e-acc-price-tax-070"></a>

### E-ACC-PRICE-TAX-070 · Promotional Scheme Product Discount fields from `free_item_rate`

`data-model` · trigger `validate` · applies to Promotional Scheme Product Discount · confidence high

The following field definitions apply to Promotional Scheme Product Discount. The Currency field `free_item_rate` is optional. The Link field `warehouse` uses `Warehouse`. The Percent field `threshold_percentage` is optional. The Select field `priority` offers blank, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`. The Check field `apply_multiple_pricing_rules` defaults to `0`.

**Evidence** [promotional_scheme_product_discount.py L8–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.py#L8-L61) `<module>`; [promotional_scheme_product_discount.json L125–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.json#L125-L160) `<module>`

---

<a id="e-acc-price-tax-071"></a>

### E-ACC-PRICE-TAX-071 · Promotional Scheme Product Discount fields from `is_recursive`

`data-model` · trigger `validate` · applies to Promotional Scheme Product Discount · confidence high

The following field definitions apply to Promotional Scheme Product Discount. The Check field `is_recursive` defaults to `0`. The Float field `recurse_for` defaults to `0`, is displayed when `is_recursive` is set, and is required when `is_recursive` is set. The Float field `apply_recursion_over` defaults to `0`, is displayed when `is_recursive` is set, and is required when `is_recursive` is set. The Check field `round_free_qty` defaults to `0`.

**Conditions**

- The Float field `recurse_for` defaults to `0`, is displayed when `is_recursive` is set, and is required when `is_recursive` is set.
- The Float field `apply_recursion_over` defaults to `0`, is displayed when `is_recursive` is set, and is required when `is_recursive` is set.

**Evidence** [promotional_scheme_product_discount.py L8–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.py#L8-L61) `<module>`; [promotional_scheme_product_discount.json L161–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme_product_discount/promotional_scheme_product_discount.json#L161-L191) `<module>`

---

<a id="e-acc-price-tax-072"></a>

### E-ACC-PRICE-TAX-072 · Purchase Taxes and Charges lifecycle

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges · confidence high

Purchase Taxes and Charges is a child row, tracked for changes. Its definition has no submission lifecycle of its own. The declared naming convention is `hash`.

**Evidence** [purchase_taxes_and_charges.py L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L52) `<module>`; [purchase_taxes_and_charges.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L1-L136) `<module>`; [purchase_taxes_and_charges.json L137–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L137-L272) `<module>`; [purchase_taxes_and_charges.json L273–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L273-L324) `<module>`

---

<a id="e-acc-price-tax-073"></a>

### E-ACC-PRICE-TAX-073 · Purchase Taxes and Charges fields from `category`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges · confidence high

The following field definitions apply to Purchase Taxes and Charges. The Select field `category` offers `Valuation and Total`, `Valuation`, `Total`, is required, and defaults to `Total`. The Select field `add_deduct_tax` offers `Add`, `Deduct`, is required, and defaults to `Add`. The Select field `charge_type` offers blank, `Actual`, `On Net Total`, `On Previous Row Amount`, `On Previous Row Total`, `On Item Quantity`, is required, and defaults to `On Net Total`. The Data field `row_id` is displayed when `charge_type` is `On Previous Row Amount` or `On Previous Row Total`. The Check field `allocate_full_amount_to_stock_items` defaults to `1` and is displayed when `charge_type` is `Actual` and `category` is either `Valuation` or `Valuation and Total`.

**Conditions**

- The Data field `row_id` is displayed when `charge_type` is `On Previous Row Amount` or `On Previous Row Total`.
- The Check field `allocate_full_amount_to_stock_items` defaults to `1` and is displayed when `charge_type` is `Actual` and `category` is either `Valuation` or `Valuation and Total`.

**Evidence** [purchase_taxes_and_charges.py L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L52) `<module>`; [purchase_taxes_and_charges.json L45–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L45-L93) `<module>`

---

<a id="e-acc-price-tax-074"></a>

### E-ACC-PRICE-TAX-074 · Purchase Taxes and Charges fields from `included_in_print_rate`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges · confidence high

The following field definitions apply to Purchase Taxes and Charges. The Check field `included_in_print_rate` is hidden in reports and defaults to `0`. The Link field `account_head` uses `Account`, is required, and allows edits after submission. The Link field `cost_center` uses `Cost Center`, allows edits after submission, and defaults to `:Company`. The Small Text field `description` is required. The Float field `rate` is optional.

**Evidence** [purchase_taxes_and_charges.py L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L52) `<module>`; [purchase_taxes_and_charges.json L94–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L94-L150) `<module>`

---

<a id="e-acc-price-tax-075"></a>

### E-ACC-PRICE-TAX-075 · Purchase Taxes and Charges fields from `tax_amount`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges · confidence high

The following field definitions apply to Purchase Taxes and Charges. The Currency field `tax_amount` uses `currency`. The Currency field `tax_amount_after_discount_amount` uses `currency`, is read-only, and is hidden in print. The Currency field `total` uses `currency` and is read-only. The Currency field `base_tax_amount` uses `Company:company:default_currency`, is read-only, and is hidden in print. The Currency field `base_total` uses `Company:company:default_currency`, is hidden, and is hidden in print.

**Evidence** [purchase_taxes_and_charges.py L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L52) `<module>`; [purchase_taxes_and_charges.json L155–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L155-L203) `<module>`

---

<a id="e-acc-price-tax-076"></a>

### E-ACC-PRICE-TAX-076 · Purchase Taxes and Charges fields from `base_tax_amount_after_discount_amount`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges · confidence high

The following field definitions apply to Purchase Taxes and Charges. The Currency field `base_tax_amount_after_discount_amount` uses `Company:company:default_currency`, is read-only, and is hidden in print. The Link field `project` uses `Project` and allows edits after submission. The Check field `included_in_paid_amount` defaults to `0` and is displayed when the parent `doctype` is `Purchase Taxes and Charges Template` or `Payment Entry`. The Link field `account_currency` uses `Currency`, is read-only, and fetches its value from `account_head.account_currency`. The Check field `is_tax_withholding_account` is read-only and defaults to `0`.

**Conditions**

- The Check field `included_in_paid_amount` defaults to `0` and is displayed when the parent `doctype` is `Purchase Taxes and Charges Template` or `Payment Entry`.

**Evidence** [purchase_taxes_and_charges.py L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L52) `<module>`; [purchase_taxes_and_charges.json L204–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L204-L250) `<module>`

---

<a id="e-acc-price-tax-077"></a>

### E-ACC-PRICE-TAX-077 · Purchase Taxes and Charges fields from `net_amount`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges · confidence high

The following field definitions apply to Purchase Taxes and Charges. The Currency field `net_amount` uses `currency` and is read-only. The Currency field `base_net_amount` uses `Company:company:default_currency`, is read-only, and is hidden in print. The Check field `set_by_item_tax_template` is read-only, is hidden, is hidden in print, is hidden in reports, and defaults to `0`. The Check field `dont_recompute_tax` is read-only, is hidden, is hidden in print, and defaults to `0`. The Check field `allocate_by_item_wise_tax` is read-only, is hidden, is omitted on duplication, is hidden in print, and defaults to `0`.

**Evidence** [purchase_taxes_and_charges.py L8–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.py#L8-L52) `<module>`; [purchase_taxes_and_charges.json L251–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges/purchase_taxes_and_charges.json#L251-L298) `<module>`

---

<a id="e-acc-price-tax-078"></a>

### E-ACC-PRICE-TAX-078 · Purchase Taxes and Charges Template lifecycle

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges Template · confidence high

Purchase Taxes and Charges Template is an independent document, renameable, enabled for import, tracked for changes. Its definition has no submission lifecycle of its own. The form title shows `title`, and link fields display that title.

**Evidence** [purchase_taxes_and_charges_template.py L14–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L14-L33) `<module>`; [purchase_taxes_and_charges_template.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.json#L1-L136) `<module>`

---

<a id="e-acc-price-tax-079"></a>

### E-ACC-PRICE-TAX-079 · Purchase Taxes and Charges Template role grants

`permission` · trigger `called-by:has_permission` · applies to Purchase Taxes and Charges Template · confidence high

The Purchase Taxes and Charges Template definition assigns permissions by role. The following roles have email, print, read, report access under this definition — Purchase Manager. The following roles have create, delete, email, print, read, report, share, write access under this definition — Purchase Master Manager. The following roles have read access under this definition — Purchase User. The following roles have select access under this definition — Accounts Manager, Accounts User, Manufacturing Manager, Stock Manager, Stock User.

**Conditions**

- The access check uses the standard permissions for Purchase Taxes and Charges Template.

**Evidence** [purchase_taxes_and_charges_template.py L14–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L14-L33) `<module>`; [purchase_taxes_and_charges_template.json L86–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.json#L86-L136) `<module>`

---

<a id="e-acc-price-tax-080"></a>

### E-ACC-PRICE-TAX-080 · Purchase Taxes and Charges Template fields from `title`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges Template · confidence high

The following field definitions apply to Purchase Taxes and Charges Template. The Data field `title` is required and is omitted on duplication. The Check field `is_default` defaults to `0`. The Check field `disabled` defaults to `0`. The Link field `company` uses `Company`, is required, and remembers the last selection. The Table field `taxes` uses `Purchase Taxes and Charges`.

**Evidence** [purchase_taxes_and_charges_template.py L14–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L14-L33) `<module>`; [purchase_taxes_and_charges_template.json L22–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.json#L22-L70) `<module>`

---

<a id="e-acc-price-tax-081"></a>

### E-ACC-PRICE-TAX-081 · Purchase Taxes and Charges Template fields from `tax_category`

`data-model` · trigger `validate` · applies to Purchase Taxes and Charges Template · confidence high

The following field definitions apply to Purchase Taxes and Charges Template. The Link field `tax_category` uses `Tax Category`.

**Evidence** [purchase_taxes_and_charges_template.py L14–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L14-L33) `<module>`; [purchase_taxes_and_charges_template.json L71–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.json#L71-L76) `<module>`

---

<a id="e-acc-price-tax-082"></a>

### E-ACC-PRICE-TAX-082 · Sales Taxes and Charges lifecycle

`data-model` · trigger `validate` · applies to Sales Taxes and Charges · confidence high

Sales Taxes and Charges is a child row. Its definition has no submission lifecycle of its own.

**Evidence** [sales_taxes_and_charges.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L48) `<module>`; [sales_taxes_and_charges.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L1-L136) `<module>`; [sales_taxes_and_charges.json L137–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L137-L268) `<module>`

---

<a id="e-acc-price-tax-083"></a>

### E-ACC-PRICE-TAX-083 · Sales Taxes and Charges fields from `charge_type`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges · confidence high

The following field definitions apply to Sales Taxes and Charges. The Select field `charge_type` offers blank, `Actual`, `On Net Total`, `On Previous Row Amount`, `On Previous Row Total`, `On Item Quantity` and is required. The Data field `row_id` is displayed when `charge_type` is `On Previous Row Amount` or `On Previous Row Total`. The Link field `account_head` uses `Account`, is required, and allows edits after submission. The Link field `cost_center` uses `Cost Center`, allows edits after submission, and defaults to `:Company`. The Small Text field `description` is required. The `account_head` field has a search index.

**Conditions**

- The Data field `row_id` is displayed when `charge_type` is `On Previous Row Amount` or `On Previous Row Total`.

**Evidence** [sales_taxes_and_charges.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L48) `<module>`; [sales_taxes_and_charges.json L38–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L38-L94) `<module>`

---

<a id="e-acc-price-tax-084"></a>

### E-ACC-PRICE-TAX-084 · Sales Taxes and Charges fields from `included_in_print_rate`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges · confidence high

The following field definitions apply to Sales Taxes and Charges. The Check field `included_in_print_rate` is hidden in print, is hidden in reports, and defaults to `0`. The Float field `rate` is optional. The Currency field `tax_amount` uses `currency`. The Currency field `total` uses `currency` and is read-only. The Currency field `tax_amount_after_discount_amount` uses `currency` and is read-only.

**Evidence** [sales_taxes_and_charges.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L48) `<module>`; [sales_taxes_and_charges.json L95–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L95-L146) `<module>`

---

<a id="e-acc-price-tax-085"></a>

### E-ACC-PRICE-TAX-085 · Sales Taxes and Charges fields from `base_tax_amount`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges · confidence high

The following field definitions apply to Sales Taxes and Charges. The Currency field `base_tax_amount` uses `Company:company:default_currency` and is read-only. The Currency field `base_total` uses `Company:company:default_currency` and is read-only. The Currency field `base_tax_amount_after_discount_amount` uses `Company:company:default_currency`, is read-only, and is displayed when the parent `discount_amount` is set. The Link field `project` uses `Project` and allows edits after submission. The Check field `included_in_paid_amount` defaults to `0` and is displayed when the parent `doctype` is `Sales Taxes and Charges Template` or `Payment Entry`.

**Conditions**

- The Currency field `base_tax_amount_after_discount_amount` uses `Company:company:default_currency`, is read-only, and is displayed when the parent `discount_amount` is set.
- The Check field `included_in_paid_amount` defaults to `0` and is displayed when the parent `doctype` is `Sales Taxes and Charges Template` or `Payment Entry`.

**Evidence** [sales_taxes_and_charges.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L48) `<module>`; [sales_taxes_and_charges.json L151–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L151-L200) `<module>`

---

<a id="e-acc-price-tax-086"></a>

### E-ACC-PRICE-TAX-086 · Sales Taxes and Charges fields from `dont_recompute_tax`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges · confidence high

The following field definitions apply to Sales Taxes and Charges. The Check field `dont_recompute_tax` is read-only, is hidden, is hidden in print, and defaults to `0`. The Link field `account_currency` uses `Currency`, is read-only, and fetches its value from `account_head.account_currency`. The Currency field `net_amount` uses `currency` and is read-only. The Currency field `base_net_amount` uses `Company:company:default_currency` and is read-only. The Check field `set_by_item_tax_template` is read-only, is hidden, is hidden in print, is hidden in reports, and defaults to `0`.

**Evidence** [sales_taxes_and_charges.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L48) `<module>`; [sales_taxes_and_charges.json L201–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L201-L245) `<module>`

---

<a id="e-acc-price-tax-087"></a>

### E-ACC-PRICE-TAX-087 · Sales Taxes and Charges fields from `is_tax_withholding_account`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges · confidence high

The following field definitions apply to Sales Taxes and Charges. The Check field `is_tax_withholding_account` is read-only and defaults to `0`.

**Evidence** [sales_taxes_and_charges.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.py#L8-L48) `<module>`; [sales_taxes_and_charges.json L246–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L246-L252) `<module>`

---

<a id="e-acc-price-tax-088"></a>

### E-ACC-PRICE-TAX-088 · Sales Taxes and Charges Template lifecycle

`data-model` · trigger `validate` · applies to Sales Taxes and Charges Template · confidence high

Sales Taxes and Charges Template is an independent document, renameable, enabled for import, tracked for changes. Its definition has no submission lifecycle of its own. The form title shows `title`, and link fields display that title. Lists sort by creation time in ascending order by default.

**Evidence** [sales_taxes_and_charges_template.py L19–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L19-L38) `<module>`; [sales_taxes_and_charges_template.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.json#L1-L136) `<module>`; [sales_taxes_and_charges_template.json L137–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.json#L137-L173) `<module>`

---

<a id="e-acc-price-tax-089"></a>

### E-ACC-PRICE-TAX-089 · Sales Taxes and Charges Template role grants

`permission` · trigger `called-by:has_permission` · applies to Sales Taxes and Charges Template · confidence high

The Sales Taxes and Charges Template definition assigns permissions by role. The following roles have email, print, read, report access under this definition — Sales User. The following roles have create, delete, email, print, read, report, share, write access under this definition — Accounts Manager, Sales Master Manager. The following roles have select access under this definition — Delivery Manager, Delivery User, Maintenance Manager, Maintenance User, Stock Manager, Sales Manager, Accounts User, Stock User, Purchase Manager, Purchase User, Manufacturing Manager, Manufacturing User.

**Conditions**

- The access check uses the standard permissions for Sales Taxes and Charges Template.

**Evidence** [sales_taxes_and_charges_template.py L19–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L19-L38) `<module>`; [sales_taxes_and_charges_template.json L88–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.json#L88-L173) `<module>`

---

<a id="e-acc-price-tax-090"></a>

### E-ACC-PRICE-TAX-090 · Sales Taxes and Charges Template fields from `title`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges Template · confidence high

The following field definitions apply to Sales Taxes and Charges Template. The Data field `title` is required and is omitted on duplication. The Check field `is_default` defaults to `0`. The Check field `disabled` defaults to `0`. The Link field `company` uses `Company`, is required, and remembers the last selection. The Table field `taxes` uses `Sales Taxes and Charges`.

**Evidence** [sales_taxes_and_charges_template.py L19–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L19-L38) `<module>`; [sales_taxes_and_charges_template.json L22–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.json#L22-L72) `<module>`

---

<a id="e-acc-price-tax-091"></a>

### E-ACC-PRICE-TAX-091 · Sales Taxes and Charges Template fields from `tax_category`

`data-model` · trigger `validate` · applies to Sales Taxes and Charges Template · confidence high

The following field definitions apply to Sales Taxes and Charges Template. The Link field `tax_category` uses `Tax Category`.

**Evidence** [sales_taxes_and_charges_template.py L19–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.py#L19-L38) `<module>`; [sales_taxes_and_charges_template.json L73–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.json#L73-L78) `<module>`

---

<a id="e-acc-price-tax-092"></a>

### E-ACC-PRICE-TAX-092 · Shipping Rule lifecycle

`data-model` · trigger `validate` · applies to Shipping Rule · confidence high

Shipping Rule is an independent document, enabled for import. Its definition has no submission lifecycle of its own. The declared name comes from `label`. Lists sort by creation time in ascending order by default.

**Evidence** [shipping_rule.py L27–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L27-L52) `<module>`; [shipping_rule.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.json#L1-L136) `<module>`; [shipping_rule.json L137–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.json#L137-L237) `<module>`

---

<a id="e-acc-price-tax-093"></a>

### E-ACC-PRICE-TAX-093 · Shipping Rule role grants

`permission` · trigger `called-by:has_permission` · applies to Shipping Rule · confidence high

The Shipping Rule definition assigns permissions by role. The following roles have email, print, read, report access under this definition — Accounts User, Sales User. The following roles have create, delete, email, export, import, print, read, report, share, write access under this definition — Accounts Manager, Sales Master Manager. The following roles have select access under this definition — Delivery Manager, Delivery User, Maintenance Manager, Maintenance User, Manufacturing Manager, Purchase Manager, Purchase User, Stock Manager.

**Conditions**

- The access check uses the standard permissions for Shipping Rule.

**Evidence** [shipping_rule.py L27–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L27-L52) `<module>`; [shipping_rule.json L159–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.json#L159-L237) `<module>`

---

<a id="e-acc-price-tax-094"></a>

### E-ACC-PRICE-TAX-094 · Shipping Rule fields from `label`

`data-model` · trigger `validate` · applies to Shipping Rule · confidence high

The following field definitions apply to Shipping Rule. The Data field `label` is required and must be unique. The Check field `disabled` defaults to `0`. The Select field `shipping_rule_type` offers `Selling`, `Buying`. The Section Break field `section_break_10` is displayed when `disabled` is unset. The Link field `company` uses `Company`, is required, and remembers the last selection.

**Conditions**

- The Section Break field `section_break_10` is displayed when `disabled` is unset.

**Evidence** [shipping_rule.py L27–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L27-L52) `<module>`; [shipping_rule.json L33–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.json#L33-L70) `<module>`

---

<a id="e-acc-price-tax-095"></a>

### E-ACC-PRICE-TAX-095 · Shipping Rule fields from `account`

`data-model` · trigger `validate` · applies to Shipping Rule · confidence high

The following field definitions apply to Shipping Rule. The Link field `account` uses `Account` and is required. The Link field `cost_center` uses `Cost Center`. The Select field `calculate_based_on` offers `Fixed`, `Net Total`, `Net Weight` and defaults to `Fixed`. The Currency field `shipping_amount` is displayed when `calculate_based_on` is `Fixed`. The Section Break field `rule_conditions_section` is displayed when `calculate_based_on` is different from `Fixed`.

**Conditions**

- The Currency field `shipping_amount` is displayed when `calculate_based_on` is `Fixed`.
- The Section Break field `rule_conditions_section` is displayed when `calculate_based_on` is different from `Fixed`.

**Evidence** [shipping_rule.py L27–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L27-L52) `<module>`; [shipping_rule.json L75–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.json#L75-L116) `<module>`

---

<a id="e-acc-price-tax-096"></a>

### E-ACC-PRICE-TAX-096 · Shipping Rule fields from `conditions`

`data-model` · trigger `validate` · applies to Shipping Rule · confidence high

The following field definitions apply to Shipping Rule. The Table field `conditions` uses `Shipping Rule Condition`. The Table field `countries` uses `Shipping Rule Country`. The Link field `project` uses `Project`.

**Evidence** [shipping_rule.py L27–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L27-L52) `<module>`; [shipping_rule.json L117–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.json#L117-L148) `<module>`

---

<a id="e-acc-price-tax-097"></a>

### E-ACC-PRICE-TAX-097 · Shipping Rule Condition lifecycle

`data-model` · trigger `validate` · applies to Shipping Rule Condition · confidence high

Shipping Rule Condition is a child row. Its definition has no submission lifecycle of its own.

**Evidence** [shipping_rule_condition.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_condition/shipping_rule_condition.py#L10-L25) `<module>`; [shipping_rule_condition.json L1–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_condition/shipping_rule_condition.json#L1-L48) `<module>`

---

<a id="e-acc-price-tax-098"></a>

### E-ACC-PRICE-TAX-098 · Shipping Rule Condition fields from `from_value`

`data-model` · trigger `validate` · applies to Shipping Rule Condition · confidence high

The following field definitions apply to Shipping Rule Condition. The Float field `from_value` is required. The Float field `to_value` is optional. The Currency field `shipping_amount` uses `Company:company:default_currency` and is required.

**Evidence** [shipping_rule_condition.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_condition/shipping_rule_condition.py#L10-L25) `<module>`; [shipping_rule_condition.json L14–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_condition/shipping_rule_condition.json#L14-L34) `<module>`

---

<a id="e-acc-price-tax-099"></a>

### E-ACC-PRICE-TAX-099 · Shipping Rule Country lifecycle

`data-model` · trigger `validate` · applies to Shipping Rule Country · confidence high

Shipping Rule Country is a child row. Its definition has no submission lifecycle of its own.

**Evidence** [shipping_rule_country.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_country/shipping_rule_country.py#L8-L21) `<module>`; [shipping_rule_country.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_country/shipping_rule_country.json#L1-L32) `<module>`

---

<a id="e-acc-price-tax-100"></a>

### E-ACC-PRICE-TAX-100 · Shipping Rule Country fields from `country`

`data-model` · trigger `validate` · applies to Shipping Rule Country · confidence high

The following field definitions apply to Shipping Rule Country. The Link field `country` uses `Country` and is required.

**Evidence** [shipping_rule_country.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_country/shipping_rule_country.py#L8-L21) `<module>`; [shipping_rule_country.json L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule_country/shipping_rule_country.json#L12-L19) `<module>`

---

<a id="e-acc-price-tax-101"></a>

### E-ACC-PRICE-TAX-101 · South Africa VAT Account lifecycle

`data-model` · trigger `validate` · applies to South Africa VAT Account · confidence high

South Africa VAT Account is a child row, tracked for changes. Its definition has no submission lifecycle of its own. The declared naming convention is `account`.

**Evidence** [south_africa_vat_account.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/south_africa_vat_account/south_africa_vat_account.py#L8-L21) `<module>`; [south_africa_vat_account.json L1–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/south_africa_vat_account/south_africa_vat_account.json#L1-L35) `<module>`

---

<a id="e-acc-price-tax-102"></a>

### E-ACC-PRICE-TAX-102 · South Africa VAT Account fields from `account`

`data-model` · trigger `validate` · applies to South Africa VAT Account · confidence high

The following field definitions apply to South Africa VAT Account. The Link field `account` uses `Account`. The `account` field is also offered in quick entry.

**Evidence** [south_africa_vat_account.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/south_africa_vat_account/south_africa_vat_account.py#L8-L21) `<module>`; [south_africa_vat_account.json L12–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/south_africa_vat_account/south_africa_vat_account.json#L12-L20) `<module>`

---

<a id="e-acc-price-tax-103"></a>

### E-ACC-PRICE-TAX-103 · Tax Category lifecycle

`data-model` · trigger `validate` · applies to Tax Category · confidence high

Tax Category is an independent document, renameable, tracked for changes. Its definition has no submission lifecycle of its own. The declared name comes from `title`. Quick entry is enabled.

**Evidence** [tax_category.py L8–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.py#L8-L19) `<module>`; [tax_category.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.json#L1-L136) `<module>`; [tax_category.json L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.json#L131-L137) `<module>`

---

<a id="e-acc-price-tax-104"></a>

### E-ACC-PRICE-TAX-104 · Tax Category role grants

`permission` · trigger `called-by:has_permission` · applies to Tax Category · confidence high

The Tax Category definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager, Accounts Manager. The following roles have email, export, print, read, report, share access under this definition — Accounts User. The following roles have select access under this definition — Delivery Manager, Delivery User, Item Manager, Maintenance Manager, Maintenance User, Manufacturing Manager, Purchase Manager, Purchase Master Manager, Purchase User, Sales Manager, Sales Master Manager, Sales User, Stock Manager, Stock User.

**Conditions**

- The access check uses the standard permissions for Tax Category.

**Evidence** [tax_category.py L8–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.py#L8-L19) `<module>`; [tax_category.json L41–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.json#L41-L137) `<module>`

---

<a id="e-acc-price-tax-105"></a>

### E-ACC-PRICE-TAX-105 · Tax Category fields from `title`

`data-model` · trigger `validate` · applies to Tax Category · confidence high

The following field definitions apply to Tax Category. The Data field `title` is required and must be unique. The Check field `disabled` defaults to `0`.

**Evidence** [tax_category.py L8–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.py#L8-L19) `<module>`; [tax_category.json L16–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_category/tax_category.json#L16-L30) `<module>`

---

<a id="e-acc-price-tax-106"></a>

### E-ACC-PRICE-TAX-106 · Tax Rule lifecycle

`data-model` · trigger `validate` · applies to Tax Rule · confidence high

Tax Rule is an independent document, renameable, enabled for import. Its definition has no submission lifecycle of its own. The declared naming convention is `ACC-TAX-RULE-.YYYY.-.#####`. Tax rules appear in global search.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L1-L136) `<module>`; [tax_rule.json L137–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L137-L255) `<module>`

---

<a id="e-acc-price-tax-107"></a>

### E-ACC-PRICE-TAX-107 · Tax Rule role grants

`permission` · trigger `called-by:has_permission` · applies to Tax Rule · confidence high

The Tax Rule definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — Accounts Manager.

**Conditions**

- The access check uses the standard permissions for Tax Rule.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L237–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L237-L255) `<module>`

---

<a id="e-acc-price-tax-108"></a>

### E-ACC-PRICE-TAX-108 · Tax Rule fields from `tax_type`

`data-model` · trigger `validate` · applies to Tax Rule · confidence high

The following field definitions apply to Tax Rule. The Select field `tax_type` offers `Sales`, `Purchase` and defaults to `Sales`. The Check field `use_for_shopping_cart` defaults to `1`. The Link field `sales_tax_template` uses `Sales Taxes and Charges Template` and is displayed when `tax_type` is `Sales`. The Link field `purchase_tax_template` uses `Purchase Taxes and Charges Template` and is displayed when `tax_type` is `Purchase`. The Link field `customer` uses `Customer` and is displayed when `tax_type` is `Sales`.

**Conditions**

- The Link field `sales_tax_template` uses `Sales Taxes and Charges Template` and is displayed when `tax_type` is `Sales`.
- The Link field `purchase_tax_template` uses `Purchase Taxes and Charges Template` and is displayed when `tax_type` is `Purchase`.
- The Link field `customer` uses `Customer` and is displayed when `tax_type` is `Sales`.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L47–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L47-L91) `<module>`

---

<a id="e-acc-price-tax-109"></a>

### E-ACC-PRICE-TAX-109 · Tax Rule fields from `supplier`

`data-model` · trigger `validate` · applies to Tax Rule · confidence high

The following field definitions apply to Tax Rule. The Link field `supplier` uses `Supplier` and is displayed when `tax_type` is `Purchase`. The Link field `item` uses `Item`. The Data field `billing_city` is optional. The Data field `billing_county` is optional. The Data field `billing_state` is optional.

**Conditions**

- The Link field `supplier` uses `Supplier` and is displayed when `tax_type` is `Purchase`.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L92–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L92-L119) `<module>`

---

<a id="e-acc-price-tax-110"></a>

### E-ACC-PRICE-TAX-110 · Tax Rule fields from `billing_zipcode`

`data-model` · trigger `validate` · applies to Tax Rule · confidence high

The following field definitions apply to Tax Rule. The Data field `billing_zipcode` is optional. The Link field `billing_country` uses `Country`. The Link field `tax_category` uses `Tax Category`. The Link field `customer_group` uses `Customer Group`, fetches its value from `customer.customer_group`, and is displayed when `tax_type` is `Sales`. The Link field `supplier_group` uses `Supplier Group`, fetches its value from `supplier.supplier_group`, and is displayed when `tax_type` is `Purchase`.

**Conditions**

- The Link field `customer_group` uses `Customer Group`, fetches its value from `customer.customer_group`, and is displayed when `tax_type` is `Sales`.
- The Link field `supplier_group` uses `Supplier Group`, fetches its value from `supplier.supplier_group`, and is displayed when `tax_type` is `Purchase`.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L120–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L120-L156) `<module>`

---

<a id="e-acc-price-tax-111"></a>

### E-ACC-PRICE-TAX-111 · Tax Rule fields from `item_group`

`data-model` · trigger `validate` · applies to Tax Rule · confidence high

The following field definitions apply to Tax Rule. The Link field `item_group` uses `Item Group`. The Data field `shipping_city` is optional. The Data field `shipping_county` is optional. The Data field `shipping_state` is optional. The Data field `shipping_zipcode` is optional.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L157–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L157-L182) `<module>`

---

<a id="e-acc-price-tax-112"></a>

### E-ACC-PRICE-TAX-112 · Tax Rule fields from `shipping_country`

`data-model` · trigger `validate` · applies to Tax Rule · confidence high

The following field definitions apply to Tax Rule. The Link field `shipping_country` uses `Country`. The Date field `from_date` is optional. The Date field `to_date` is optional. The Int field `priority` defaults to `1`. The Link field `company` uses `Company` and remembers the last selection.

**Evidence** [tax_rule.py L33–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L33-L67) `<module>`; [tax_rule.json L183–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.json#L183-L228) `<module>`

---

<a id="e-acc-price-tax-113"></a>

### E-ACC-PRICE-TAX-113 · Tax Withholding Account lifecycle

`data-model` · trigger `validate` · applies to Tax Withholding Account · confidence high

Tax Withholding Account is a child row, tracked for changes. Its definition has no submission lifecycle of its own.

**Evidence** [tax_withholding_account.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_account/tax_withholding_account.py#L8-L22) `<module>`; [tax_withholding_account.json L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_account/tax_withholding_account.json#L1-L44) `<module>`

---

<a id="e-acc-price-tax-114"></a>

### E-ACC-PRICE-TAX-114 · Tax Withholding Account fields from `company`

`data-model` · trigger `validate` · applies to Tax Withholding Account · confidence high

The following field definitions apply to Tax Withholding Account. The Link field `company` uses `Company`, is required, and ignores user permissions. The Link field `account` uses `Account`, is required, and ignores user permissions.

**Evidence** [tax_withholding_account.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_account/tax_withholding_account.py#L8-L22) `<module>`; [tax_withholding_account.json L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_account/tax_withholding_account.json#L12-L29) `<module>`

---

<a id="e-acc-price-tax-115"></a>

### E-ACC-PRICE-TAX-115 · Tax Withholding Category lifecycle

`data-model` · trigger `validate` · applies to Tax Withholding Category · confidence high

Tax Withholding Category is an independent document, renameable, enabled for import, tracked for changes. Its definition has no submission lifecycle of its own. The user supplies the name at the prompt.

**Evidence** [tax_withholding_category.py L16–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L16-L38) `<module>`; [tax_withholding_category.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L1-L136) `<module>`; [tax_withholding_category.json L137–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L137-L175) `<module>`

---

<a id="e-acc-price-tax-116"></a>

### E-ACC-PRICE-TAX-116 · Tax Withholding Category role grants

`permission` · trigger `called-by:has_permission` · applies to Tax Withholding Category · confidence high

The Tax Withholding Category definition assigns permissions by role. The following roles have create, delete, email, export, print, read, report, share, write access under this definition — System Manager, Accounts Manager, Accounts User. The following roles have select access under this definition — Item Manager, Purchase Manager, Purchase Master Manager, Sales Master Manager, Sales User.

**Conditions**

- The access check uses the standard permissions for Tax Withholding Category.

**Evidence** [tax_withholding_category.py L16–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L16-L38) `<module>`; [tax_withholding_category.json L112–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L112-L175) `<module>`

---

<a id="e-acc-price-tax-117"></a>

### E-ACC-PRICE-TAX-117 · Tax Withholding Category fields from `category_name`

`data-model` · trigger `validate` · applies to Tax Withholding Category · confidence high

The following field definitions apply to Tax Withholding Category. The Data field `category_name` is optional. The Table field `rates` uses `Tax Withholding Rate` and is required. The Table field `accounts` uses `Tax Withholding Account` and is required. The Check field `tax_on_excess_amount` defaults to `0`. The Check field `round_off_tax_amount` defaults to `0`.

**Evidence** [tax_withholding_category.py L16–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L16-L38) `<module>`; [tax_withholding_category.json L27–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L27-L79) `<module>`

---

<a id="e-acc-price-tax-118"></a>

### E-ACC-PRICE-TAX-118 · Tax Withholding Category fields from `tax_deduction_basis`

`data-model` · trigger `validate` · applies to Tax Withholding Category · confidence high

The following field definitions apply to Tax Withholding Category. The Select field `tax_deduction_basis` offers blank, `Gross Total`, `Net Total`, is required, and defaults to `Net Total`. The Check field `disable_cumulative_threshold` defaults to `0`. The Check field `disable_transaction_threshold` defaults to `0`.

**Evidence** [tax_withholding_category.py L16–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L16-L38) `<module>`; [tax_withholding_category.json L80–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L80-L101) `<module>`

---

<a id="e-acc-price-tax-119"></a>

### E-ACC-PRICE-TAX-119 · Tax Withholding Entry lifecycle

`data-model` · trigger `validate` · applies to Tax Withholding Entry · confidence high

Tax Withholding Entry is a child row, renameable. Its definition has no submission lifecycle of its own.

**Evidence** [tax_withholding_entry.py L19–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L19-L52) `<module>`; [tax_withholding_entry.json L1–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L1-L136) `<module>`; [tax_withholding_entry.json L137–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L137-L237) `<module>`

---

<a id="e-acc-price-tax-120"></a>

### E-ACC-PRICE-TAX-120 · Tax Withholding Entry fields from `party_type`

`data-model` · trigger `validate` · applies to Tax Withholding Entry · confidence high

The following field definitions apply to Tax Withholding Entry. The Link field `party_type` uses `DocType` and is read-only. The Dynamic Link field `party` uses `party_type` and is read-only. The Data field `tax_id` is read-only. The Link field `tax_withholding_category` uses `Tax Withholding Category` and is read-only. The Percent field `tax_rate` is optional.

**Evidence** [tax_withholding_entry.py L19–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L19-L52) `<module>`; [tax_withholding_entry.json L43–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.json#L43-L81) `<module>`

---
